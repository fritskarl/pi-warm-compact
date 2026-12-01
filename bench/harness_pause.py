#!/usr/bin/env python3
"""How long do different agent harnesses freeze at compaction on the same local model? (no extension involved
except for the 'pi+precompact' variant)

  harness_pause.py --harness pi|pi-precompact|hermes|opencode [--label L] [--nmod 80]

Runs the autonomous docstrings workload through bench/proxy.py (127.0.0.1:8011 -> the bench oMLX on 8010) and
derives every compaction from the request log (a turn whose prompt is < half the previous one). Each harness runs
with its OWN default compaction settings; only the model, the 128K window and the reasoning level are fixed.
Hermes must be installed (https://github.com/NousResearch/hermes-agent); OpenCode is installed by this script (npm).
"""
import argparse, json, os, platform, re, shutil, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proxy import analyze_requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BENCH_HOME = os.environ.get("BENCH_HOME", os.path.expanduser("~/.pi-precompact-bench"))
V = dict(l.strip().split("=", 1) for l in open(f"{ROOT}/bench/versions.env") if "=" in l and not l.startswith("#"))
MID = V["MODEL_REPO"].split("/", 1)[1]; KEY = V["BENCH_API_KEY"]
PORT = int(os.environ.get("BENCH_PORT", "8010")); PPORT = PORT + 1
OPENCODE_VERSION = "1.19.6"

ap = argparse.ArgumentParser()
ap.add_argument("--harness", choices=["pi", "pi-precompact", "hermes", "opencode"], required=True)
ap.add_argument("--label"); ap.add_argument("--nmod", type=int, default=80)
a = ap.parse_args()
label = a.label or f"harness-{a.harness}-{int(time.time())}"
W = f"{BENCH_HOME}/runs/{label}"; shutil.rmtree(W, ignore_errors=True); shutil.copytree(f"{ROOT}/workloads/docstrings-80", W)
H = f"{BENCH_HOME}/harness"; os.makedirs(H, exist_ok=True)
REQ = f"{W}/requests.jsonl"
prompt = (f"Work through the Python modules in pkg/ in order (m00 to m{a.nmod-1:02d}), strictly ONE module at a time and ONE tool call per message: "
          "first read the module; then add a short one-line docstring to every function that has none, using the edit tool; "
          "then run its tests with: python3 -m unittest tests.test_mNN (NN = module number). Only after its tests pass, move to the next module. "
          "Never read more than one module at once. Remember every comment line that starts with '# NOTE:'. "
          "After the last module, write NOTES.md that quotes every NOTE line exactly, one per line. Then say done.")
env = dict(os.environ); env["PWD"] = W  # some harnesses (OpenCode) take the project dir from $PWD, not the process cwd
base = f"http://127.0.0.1:{PPORT}/v1"

if a.harness.startswith("pi"):
    A = f"{H}/pi-agent"; os.makedirs(A, exist_ok=True)
    m = json.load(open(f"{BENCH_HOME}/agent/models.json")); m["providers"]["bench"]["baseUrl"] = base
    json.dump(m, open(f"{A}/models.json", "w"), indent=1); shutil.copy(f"{BENCH_HOME}/agent/settings.json", f"{A}/settings.json")
    cmd = [f"{BENCH_HOME}/pi/node_modules/.bin/pi", "--agent-dir", A, "--no-session", "--model", f"bench/{MID}", "--thinking", "low",
           "--no-extensions", "--no-skills", "--no-prompt-templates", "--no-context-files", "--no-mcp", "--mode", "json", "-p", prompt]
    if a.harness == "pi-precompact": cmd[1:1] = ["-e", f"{ROOT}/extensions/warm-compact.ts"]
    version = V["PI_VERSION"]
elif a.harness == "hermes":
    HH = f"{H}/hermes-home"; os.makedirs(HH, exist_ok=True)
    open(f"{HH}/config.yaml", "w").write(
        f"model:\n  default: {MID}\n  provider: custom\n  base_url: {base}\n  api_key: {KEY}\n  context_length: 131072\n"
        "agent:\n  max_turns: 1000\n  reasoning_effort: low\nmemory:\n  memory_enabled: false\n  user_profile_enabled: false\n")
    env["HERMES_HOME"] = HH
    cmd = ["hermes", "-z", prompt, "--yolo", "--reasoning", "low"]
    version = subprocess.run(["hermes", "--version"], capture_output=True, text=True).stdout.split("\n")[0]
else:
    O = f"{H}/opencode"
    if not os.path.exists(f"{O}/node_modules/.bin/opencode"):
        os.makedirs(O, exist_ok=True)
        subprocess.run(f"cd '{O}' && npm init -y >/dev/null && npm install -s opencode-ai@{OPENCODE_VERSION} && cd node_modules/opencode-ai && node postinstall.mjs", shell=True, check=True)
    cfg = {"$schema": "https://opencode.ai/config.json", "autoupdate": False, "share": "disabled", "model": f"bench/{MID}",
           "permission": {"edit": "allow", "bash": "allow", "webfetch": "deny"},
           "provider": {"bench": {"npm": "@ai-sdk/openai-compatible", "name": "bench", "options": {"baseURL": base, "apiKey": KEY},
                                  "models": {MID: {"name": "Inkling 2 Mini", "limit": {"context": 131072, "output": 32768}}}}}}
    json.dump(cfg, open(f"{O}/opencode.json", "w"), indent=1)
    for x in ("XDG_CONFIG_HOME", "XDG_DATA_HOME", "XDG_STATE_HOME", "XDG_CACHE_HOME"):
        env[x] = f"{O}/{x.lower()}"; os.makedirs(env[x], exist_ok=True)
    env["OPENCODE_CONFIG"] = f"{O}/opencode.json"
    cmd = [f"{O}/node_modules/.bin/opencode", "run", "--dir", W, "--model", f"bench/{MID}", "--variant", "low", "--format", "json", prompt]
    version = OPENCODE_VERSION

proxy = subprocess.Popen([f"{BENCH_HOME}/venv/bin/python", f"{ROOT}/bench/proxy.py", "--listen", str(PPORT),
                          "--upstream", f"http://127.0.0.1:{PORT}", "--log", REQ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(2)
t0 = time.time()
try:
    with open(f"{W}/harness.out", "w") as out:
        subprocess.run(cmd, cwd=W, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, timeout=4 * 3600)
finally:
    proxy.terminate()
an = analyze_requests(REQ) if os.path.exists(REQ) else {"requests": 0, "main_turns": 0, "compactions": []}
rs = [json.loads(l) for l in open(REQ)] if os.path.exists(REQ) else []
rs = [r for r in rs if "parse_error" not in r]
main = [r for r in rs if r["tools"] and r.get("max_tokens") != 1]
gaps = sorted(b["t1"] - a_["t1"] for a_, b in zip(main, main[1:]))
notes = open(f"{W}/NOTES.md").read() if os.path.exists(f"{W}/NOTES.md") else ""
facts = json.load(open(f"{W}/facts.json"))["facts"]
tests = subprocess.run("python3 -m unittest discover -s tests -t . 2>&1 | tail -1", shell=True, cwd=W, capture_output=True, text=True).stdout.strip()
def sh(c): return subprocess.run(c, shell=True, capture_output=True, text=True).stdout.strip()
gpu = re.search(r"Total Number of Cores:\s*(\d+)", sh("system_profiler SPDisplaysDataType 2>/dev/null"))
machine = {"chip": sh("sysctl -n machdep.cpu.brand_string"), "memory_gb": int(sh("sysctl -n hw.memsize") or 0) // 2**30,
           "gpu_cores": int(gpu.group(1)) if gpu else None, "macos": platform.mac_ver()[0]}
r = {"label": label, "harness": a.harness, "machine": machine, "harness_version": version, "wall_s": round(time.time() - t0),
     "median_turn_gap_s": round(gaps[len(gaps) // 2], 1) if gaps else None, **an,
     "facts": f"{sum(f in notes for f in facts)}/{len(facts)}", "tests_ok": tests == "OK"}
os.makedirs(f"{ROOT}/results/harness-pause", exist_ok=True)
json.dump(r, open(f"{ROOT}/results/harness-pause/{label}.json", "w"), indent=1)
print(json.dumps(r))
