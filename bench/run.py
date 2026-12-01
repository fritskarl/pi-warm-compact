#!/usr/bin/env python3
"""One benchmark run. Writes results/<machine>/<label>.json.

  run.py --mode autonomous|interactive --variant base|precompact|<path to another pi extension> [--label L]
         [--think 20] [--nmod 80] [--workload docstrings-80]

autonomous : one prompt, the agent works through all modules alone (pi -p --mode json).
interactive: a simulated user sends one module per prompt (pi --mode rpc) and waits --think seconds between prompts.
base       : plain pi (its own compaction). precompact (or warm): pi + extensions/warm-compact.ts.
"""
import argparse, json, os, platform, queue, re, shutil, subprocess, sys, threading, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BENCH_HOME = os.environ.get("BENCH_HOME", os.path.expanduser("~/.pi-precompact-bench"))
V = dict(l.strip().split("=", 1) for l in open(f"{ROOT}/bench/versions.env") if "=" in l and not l.startswith("#"))
PI = f"{BENCH_HOME}/pi/node_modules/.bin/pi"

ap = argparse.ArgumentParser()
ap.add_argument("--mode", choices=["autonomous", "interactive"], required=True)
ap.add_argument("--variant", required=True)
ap.add_argument("--label")
ap.add_argument("--think", type=float, default=20)
ap.add_argument("--nmod", type=int, default=80)
ap.add_argument("--workload", default="docstrings-80")
ap.add_argument("--thinking", default="low")
ap.add_argument("--model", choices=["main", "stock", "v4"], default="main")
a = ap.parse_args()
REPO, REV = {"main": (V["MODEL_REPO"], V["MODEL_REVISION"]), "stock": (V["STOCK_MODEL_REPO"], V["STOCK_MODEL_REVISION"]),
             "v4": (V["V4_MODEL_REPO"], V["V4_MODEL_REVISION"])}[a.model]
MODEL = "bench/" + REPO.split("/", 1)[1]
label = a.label or f"{a.mode}-{os.path.basename(a.variant).replace('.ts', '')}-{int(time.time())}"


def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout.strip()


def machine():
    chip = sh("sysctl -n machdep.cpu.brand_string")
    mem = int(sh("sysctl -n hw.memsize") or 0) // 2**30
    gpu = re.search(r"Total Number of Cores:\s*(\d+)", sh("system_profiler SPDisplaysDataType 2>/dev/null"))
    return {"chip": chip, "memory_gb": mem, "gpu_cores": int(gpu.group(1)) if gpu else None,
            "macos": platform.mac_ver()[0], "splash": sh("splash --version 2>/dev/null || splash-m1 --version 2>/dev/null"),
            "omlx": V["OMLX_VERSION"], "pi": V["PI_VERSION"], "model": f'{REPO}@{REV[:7]}'}


M = machine()
tag = re.sub(r"[^a-z0-9]+", "-", f'{M["chip"].replace("Apple ", "")} {M["gpu_cores"] or ""}c {M["memory_gb"]}gb'.lower()).strip("-")
# A model server on another machine (models.json in BENCH_HOME points there): its own results folder and description.
if os.environ.get("BENCH_RESULTS_TAG"):
    tag = os.environ["BENCH_RESULTS_TAG"]; M["server"] = os.environ.get("BENCH_SERVER", "")
OUT = f"{ROOT}/results/{tag}"; os.makedirs(OUT, exist_ok=True)

# fresh copy of the workload
W = f"{BENCH_HOME}/runs/{label}"
shutil.rmtree(W, ignore_errors=True); shutil.copytree(f"{ROOT}/workloads/{a.workload}", W)
LOG = f"{W}/warm-compact.log"
env = {**os.environ, "PI_WARM_COMPACT_DEBUG": LOG}
cmd = [PI, "--agent-dir", f"{BENCH_HOME}/agent", "--no-session", "--model", MODEL, "--thinking", a.thinking,
       "--no-extensions", "--no-skills", "--no-prompt-templates", "--no-context-files", "--no-mcp"]
if a.variant in ("warm", "precompact"):  # "precompact" = the name before the rename; result files keep it
    cmd += ["-e", f"{ROOT}/extensions/warm-compact.ts"]
elif a.variant != "base":
    cmd += ["-e", os.path.abspath(a.variant)]

events = []  # (t, event)
q: "queue.Queue" = queue.Queue()


def reader(p):
    with open(f"{W}/events.jsonl", "w") as raw:
        for line in p.stdout:
            raw.write(line)
            try:
                q.put((time.time(), json.loads(line)))
            except Exception:
                pass
    q.put((time.time(), {"type": "__eof__"}))


def consume(until, timeout=None):
    """Read events until `until(ev)` is true (returns the event) or timeout (returns None)."""
    end = None if timeout is None else time.time() + timeout
    while True:
        try:
            t, ev = q.get(timeout=None if end is None else max(0.01, end - time.time()))
        except queue.Empty:
            return None
        events.append((t, ev))
        if ev.get("type") == "__eof__" or until(ev):
            return ev
        if end is not None and time.time() >= end:
            return None


t0 = time.time(); prompts = []
if a.mode == "autonomous":
    prompt = (f"Work through the Python modules in pkg/ in order (m00 to m{a.nmod-1:02d}), strictly ONE module at a time and ONE tool call per message: "
              "first read the module; then add a short one-line docstring to every function that has none, using the edit tool; "
              "then run its tests with: python3 -m unittest tests.test_mNN (NN = module number). Only after its tests pass, move to the next module. "
              "Never read more than one module at once. Remember every comment line that starts with '# NOTE:'. "
              "After the last module, write NOTES.md that quotes every NOTE line exactly, one per line. Then say done.")
    p = subprocess.Popen(cmd + ["--mode", "json", "-p", prompt], cwd=W, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                         stderr=subprocess.DEVNULL, env=env, text=True)
    threading.Thread(target=reader, args=(p,), daemon=True).start()
    consume(lambda ev: False); p.wait()
else:
    p = subprocess.Popen(cmd + ["--mode", "rpc"], cwd=W, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                         stderr=subprocess.DEVNULL, env=env, text=True)
    threading.Thread(target=reader, args=(p,), daemon=True).start()
    msgs = [f"Next: module pkg/m{i:02d}*.py. Read it (one tool call per message), add a short one-line docstring to every function "
            f"that has none using the edit tool, then run: python3 -m unittest tests.test_m{i:02d} . Remember every '# NOTE:' line. "
            f"Reply 'ok m{i:02d}' when its tests pass." for i in range(a.nmod)]
    msgs.append("Now write NOTES.md that quotes every '# NOTE:' line you have seen exactly, one per line. Then say done.")
    for i, m in enumerate(msgs):
        ts = time.time()
        p.stdin.write(json.dumps({"type": "prompt", "message": m}) + "\n"); p.stdin.flush()
        consume(lambda ev: ev.get("type") == "agent_settled")
        prompts.append({"i": i, "sent": ts, "latency_s": round(time.time() - ts, 1)})
        if i < len(msgs) - 1:
            consume(lambda ev: False, timeout=a.think)  # the user reads and types
    consume(lambda ev: False, timeout=3)
    try:
        p.stdin.close(); p.wait(timeout=30)
    except Exception:
        p.kill()

# ---- metrics
turns = [t for t, ev in events if ev.get("type") == "message_end" and (ev.get("message") or {}).get("role") == "assistant"]
usage = [(t, (ev.get("message") or {}).get("usage") or {}) for t, ev in events
         if ev.get("type") == "message_end" and (ev.get("message") or {}).get("role") == "assistant"]
comps, cs = [], None
for t, ev in events:
    if ev.get("type") == "compaction_start": cs = t
    elif ev.get("type") == "compaction_end":
        nxt = next(((tt, u) for tt, u in usage if tt > t), None)
        comps.append({"by": "pi" if not re.search(r'"(warmCompact|precompact)"', json.dumps(ev)) else "precompact(before_compact)",
                      "wait_s": round(t - cs, 1) if cs else None,
                      "first_turn_after_s": round(nxt[0] - t, 1) if nxt else None,
                      "first_turn_cache_read": nxt[1].get("cacheRead") if nxt else None,
                      "first_turn_input": nxt[1].get("input") if nxt else None}); cs = None
pc = []
if os.path.exists(LOG):
    for line in open(LOG):
        m = re.match(r"\[(.*?)\] (.*?)( \{.*\})?$", line.strip())
        if not m: continue
        name, data = m.group(2), (json.loads(m.group(3)) if m.group(3) else {})
        if name in ("cached segment", "final segment", "warmed", "apply at turn end (draft)", "apply now (idle)",
                    "apply now (idle, settled)", "first turn after compaction", "warm check", "prepared compaction"):
            pc.append({"event": name, **data})
for x in [x for x in pc if x["event"] == "first turn after compaction"]:
    comps.append({"by": "precompact", "wait_s": 0.0, "first_turn_after_s": round(x["ms"] / 1000, 1),
                  "first_turn_cache_read": x.get("cacheRead"), "first_turn_input": x.get("input")})

notes = open(f"{W}/NOTES.md").read() if os.path.exists(f"{W}/NOTES.md") else ""
facts = json.load(open(f"{W}/facts.json"))["facts"]
tests = subprocess.run("python3 -m unittest discover -s tests -t . 2>&1 | tail -1", shell=True, cwd=W, capture_output=True, text=True).stdout.strip()
out_tok = sum(((ev.get("message") or {}).get("usage") or {}).get("output", 0) for _, ev in events
              if ev.get("type") == "message_end" and (ev.get("message") or {}).get("role") == "assistant")
r = {"label": label, "mode": a.mode, "model": a.model, "thinking": a.thinking, "output_tokens": out_tok, "variant": os.path.basename(a.variant), "workload": a.workload, "machine": M,
     "turns": len(turns), "active_s": round(turns[-1] - turns[0]) if turns else 0, "wall_s": round(time.time() - t0),
     "s_per_turn": round((turns[-1] - turns[0]) / max(1, len(turns) - 1), 2) if turns else None,
     "compactions": comps, "facts": f"{sum(f in notes for f in facts)}/{len(facts)}", "tests_ok": tests == "OK",
     "precompact_events": pc}
if prompts:
    lat = sorted(x["latency_s"] for x in prompts)
    r.update({"think_s": a.think, "prompts": len(prompts), "user_wait_s": round(sum(lat)), "median_latency_s": lat[len(lat) // 2],
              "p95_latency_s": lat[int(0.95 * (len(lat) - 1))], "max_latency_s": lat[-1],
              "latencies": [x["latency_s"] for x in prompts]})
json.dump(r, open(f"{OUT}/{label}.json", "w"), indent=1)
print(json.dumps({k: r[k] for k in r if k not in ("precompact_events", "latencies", "machine")}))
