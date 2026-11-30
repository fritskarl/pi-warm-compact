#!/usr/bin/env python3
"""Summarize results/<machine>/*.json into a markdown table per machine (prints, and writes results/SUMMARY.md)."""
import glob, json, os, statistics as st
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def med(xs): return round(st.median(xs), 1) if xs else None
def rng(xs): return f"{min(xs):.0f}-{max(xs):.0f}" if xs else "-"
out = []
for d in sorted(glob.glob(f"{ROOT}/results/*/")):
    rs = [json.load(open(f)) for f in sorted(glob.glob(d + "*.json"))]
    rs = [r for r in rs if isinstance(r, dict) and "machine" in r and "mode" in r and not r["label"].startswith("warmup") and r.get("turns", 0) > 20]
    if not rs: continue
    m = rs[0]["machine"]
    out.append(f"\n### {m['chip']}, {m['gpu_cores']}-core GPU, {m['memory_gb']} GB (macOS {m['macos']})\n")
    out.append("| mode | variant | runs | turns (median) | output tokens (median) | active s (median, range) | s/turn | wait at compaction s | first turn after s | cache read first turn | user wait s (interactive) | max prompt latency s | facts | tests |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for model, mode, th in [(mo, md, t) for mo in ("main", "stock", "v4") for t in ("low", "medium", "high") for md in ("autonomous", "interactive")]:
        for v in sorted({r["variant"] for r in rs if r["mode"] == mode and r.get("model", "main") == model and r.get("thinking", "low") == th}, key=lambda x: (x != "base", x)):
            g = [r for r in rs if r["mode"] == mode and r["variant"] == v and r.get("model", "main") == model and r.get("thinking", "low") == th]
            c = [x for r in g for x in r["compactions"]]
            out.append("| " + " | ".join(str(x) for x in [
                mode + ("" if model == "main" else f" ({model} model)") + ("" if th == "low" else f", thinking {th}"), v, len(g), med([r["turns"] for r in g]), med([r["output_tokens"] for r in g if "output_tokens" in r]) or "-", f"{med([r['active_s'] for r in g])} ({rng([r['active_s'] for r in g])})",
                med([r["s_per_turn"] for r in g]), med([x["wait_s"] for x in c if x["wait_s"] is not None]),
                med([x["first_turn_after_s"] for x in c if x["first_turn_after_s"] is not None]),
                med([x["first_turn_cache_read"] for x in c if x.get("first_turn_cache_read") is not None]),
                med([r["user_wait_s"] for r in g if "user_wait_s" in r]) if mode == "interactive" else "-",
                med([r["max_latency_s"] for r in g if "max_latency_s" in r]) if mode == "interactive" else "-",
                ", ".join(sorted({r["facts"] for r in g})), f"{sum(r['tests_ok'] for r in g)}/{len(g)}"]) + " |")
hs = [json.load(open(f)) for f in sorted(glob.glob(f"{ROOT}/results/harness-pause/*.json"))]
if hs:
    out.append("\n## Compaction pause per harness (same model, each harness with its own default compaction settings)\n")
    out.append("| machine | harness | version | compactions | pause per compaction s (last turn before -> first turn after done) | whole task s | turns | facts | tests |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    for r in hs:
        m = r.get("machine") or {}
        out.append(f"| {m.get('chip','?')} {m.get('gpu_cores','?')}c {m.get('memory_gb','?')} GB | {r['harness']} | {str(r['harness_version']).split(' (')[0]} | "
                   f"{len(r['compactions'])} | {', '.join(str(c['pause_s']) for c in r['compactions']) or '-'} | {r['wall_s']} | {r['main_turns']} | {r['facts']} | {'OK' if r['tests_ok'] else 'FAIL'} |")
txt = "\n".join(out); print(txt); open(f"{ROOT}/results/SUMMARY.md", "w").write("# Results\n" + txt + "\n")
