#!/usr/bin/env python3
"""Logging proxy between any agent harness and the model server. Harness-agnostic way to measure compaction pauses.

  proxy.py --listen 8011 --upstream http://127.0.0.1:8010 --log requests.jsonl

Per /v1/chat/completions request it logs: start/end time, number of messages, whether tools were sent, prompt tokens,
cached prompt tokens, completion tokens. Streaming responses are passed through unchanged (usage is read from the last
SSE chunk; stream_options.include_usage is added if the client did not ask for it, and that chunk is then not
forwarded). analyze_requests() finds compactions: the request where the message count drops sharply.
"""
import argparse, asyncio, json, time
from aiohttp import web, ClientSession, ClientTimeout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--listen", type=int, default=8011)
    ap.add_argument("--upstream", default="http://127.0.0.1:8010")
    ap.add_argument("--log", required=True)
    a = ap.parse_args()
    logf = open(a.log, "a", buffering=1)
    session: dict = {}

    async def on_start(app):
        session["s"] = ClientSession(timeout=ClientTimeout(total=None, sock_read=3600))

    async def on_stop(app):
        await session["s"].close()

    async def handle(req: web.Request):
        body = await req.read()
        url = a.upstream.rstrip("/") + req.rel_url.path_qs
        headers = {k: v for k, v in req.headers.items() if k.lower() not in ("host", "content-length")}
        rec = None; injected = False
        if req.method == "POST" and req.path.endswith("/chat/completions"):
            try:
                j = json.loads(body)
                msgs = j.get("messages") or []
                rec = {"t0": time.time(), "n_msgs": len(msgs), "tools": bool(j.get("tools")),
                       "stream": bool(j.get("stream")), "max_tokens": j.get("max_completion_tokens") or j.get("max_tokens"),
                       "chars": sum(len(json.dumps(m.get("content"))) for m in msgs),
                       "last_user": next((str(m.get("content"))[:160] for m in reversed(msgs) if m.get("role") == "user"), "")}
                if j.get("stream") and not (j.get("stream_options") or {}).get("include_usage"):
                    j["stream_options"] = {**(j.get("stream_options") or {}), "include_usage": True}; injected = True
                    body = json.dumps(j).encode()
            except Exception as e:
                rec = None
                logf.write(json.dumps({"t0": time.time(), "parse_error": repr(e)[:200]}) + "\n")
        up_status = None; usage = None; first = None; buf = b""; gone = False
        resp = None

        async def send(data):  # keep reading upstream even if the client hung up, so usage is still logged
            nonlocal gone
            if gone: return
            try: await resp.write(data)
            except Exception: gone = True

        try:
            async with session["s"].request(req.method, url, data=body, headers=headers) as up:
                up_status = up.status
                resp = web.StreamResponse(status=up.status, headers={k: v for k, v in up.headers.items()
                                                                   if k.lower() not in ("content-length", "transfer-encoding", "content-encoding")})
                await resp.prepare(req)
                async for chunk in up.content.iter_any():
                    if first is None: first = time.time()
                    if rec is not None and rec["stream"]:
                        buf += chunk
                        out = b""
                        while b"\n\n" in buf:
                            ev, buf = buf.split(b"\n\n", 1)
                            line = ev.decode(errors="ignore").strip()
                            if line.startswith("data:") and "usage" in line:
                                try:
                                    d = json.loads(line[5:])
                                    if d.get("usage"): usage = d["usage"]
                                    if injected and not d.get("choices"): continue  # our injected usage-only chunk
                                except Exception:
                                    pass
                            out += ev + b"\n\n"
                        if out: await send(out)
                    else:
                        await send(chunk)
                        if rec is not None: buf += chunk
                if buf and rec is not None and rec["stream"]:
                    await send(buf)
                if rec is not None and not rec["stream"]:
                    try: usage = json.loads(buf).get("usage")
                    except Exception: pass
                if not gone:
                    try: await resp.write_eof()
                    except Exception: gone = True
        finally:
            if rec is not None:
                u = usage or {}
                rec.update({"t1": time.time(), "ttft_s": round((first or time.time()) - rec["t0"], 2), "status": up_status,
                            "client_gone": gone, "prompt_tokens": u.get("prompt_tokens"),
                            "cached_tokens": (u.get("prompt_tokens_details") or {}).get("cached_tokens"),
                            "completion_tokens": u.get("completion_tokens")})
                rec["dur_s"] = round(rec["t1"] - rec["t0"], 2)
                logf.write(json.dumps(rec) + "\n")
        return resp

    app = web.Application(client_max_size=1024**3)
    app.on_startup.append(on_start); app.on_cleanup.append(on_stop)
    app.router.add_route("*", "/{tail:.*}", handle)
    web.run_app(app, host="127.0.0.1", port=a.listen, print=None)


def analyze_requests(path, drop=0.5):
    """Compactions = a main request whose prompt is < drop × the previous main request's prompt. Returns list of
    {summary_s: time spent in side requests between the last pre-compaction and first post-compaction request,
     first_after_s, first_after_prompt, first_after_cached, gap_s: wall time from end of last pre request to end of
     first post request}."""
    rs = [r for r in (json.loads(l) for l in open(path)) if "parse_error" not in r]
    def is_main(r):  # agent turns send tools; summary / warm-up / side requests do not (or are marked)
        return r["tools"] and r.get("max_tokens") != 1 and "Context maintenance request" not in r.get("last_user", "")
    main = [r for r in rs if is_main(r)]
    out = []
    for prev, cur in zip(main, main[1:]):
        if prev.get("prompt_tokens") and cur.get("prompt_tokens") and cur["prompt_tokens"] < drop * prev["prompt_tokens"]:
            side = [r for r in rs if not is_main(r) and prev["t1"] <= r["t0"] and r["t1"] <= cur["t0"]]
            out.append({"at_prompt_tokens": prev["prompt_tokens"], "side_requests": len(side),
                        "summary_s": round(sum(r["dur_s"] for r in side), 1),
                        "gap_before_first_after_s": round(cur["t0"] - prev["t1"], 1),
                        "first_after_s": cur["dur_s"], "first_after_prompt": cur["prompt_tokens"],
                        "first_after_cached": cur["cached_tokens"],
                        "pause_s": round(cur["t1"] - prev["t1"], 1)})
    return {"requests": len(rs), "main_turns": len(main), "compactions": out}


if __name__ == "__main__":
    main()
