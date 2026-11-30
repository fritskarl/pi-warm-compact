#!/bin/zsh
# Sets up the exact benchmark environment in ONE folder (default ~/.pi-precompact-bench), without touching your own
# oMLX, pi or model folders:
#   - oMLX 0.8.5.dev1 (Python wheel in a venv, no app), server on 127.0.0.1:8010
#   - Splash (Homebrew, incoai/tap/splash): the engine oMLX uses for this model (M3 or later; M1/M2 use splash-m1)
#   - the model fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e + drafter incoai/Inkling-2-Mini-DFlash2, pinned revisions
#   - pi 1.7.0 (npm, local prefix) with its own agent dir (models.json, settings.json)
# Re-running is safe; finished steps are skipped.
# Env: BENCH_HOME (folder), BENCH_PORT (8010), MODELS_DIR (reuse an existing models folder that already holds
#      fritskarl/... and incoai/... at the pinned revisions, to skip the ~20 GB download; also set REUSE_MODELS=1).
set -euo pipefail
HERE=${0:A:h}
source "$HERE/versions.env"
BENCH_HOME=${BENCH_HOME:-$HOME/.pi-precompact-bench}
BENCH_PORT=${BENCH_PORT:-8010}
MODELS_DIR=${MODELS_DIR:-$BENCH_HOME/models}
say() { print -P "%B==> $*%b"; }

# --- checks
[[ $(uname -m) == arm64 ]] || { echo "Apple Silicon Mac required"; exit 1; }
macos=$(sw_vers -productVersion); [[ ${macos%%.*} -ge 15 ]] || { echo "macOS 15 or later required (have $macos)"; exit 1; }
mem_gb=$(( $(sysctl -n hw.memsize) / 1024 / 1024 / 1024 ))
(( mem_gb >= 48 )) || echo "WARNING: ${mem_gb} GB memory. The model + 128K context needs ~40 GB; results below 48 GB are likely memory-bound."
command -v brew >/dev/null || { echo "Homebrew required: https://brew.sh"; exit 1; }
command -v node >/dev/null && node -e 'process.exit(+process.versions.node.split(".")[0] >= 22 ? 0 : 1)' || { echo "Node.js 22.19+ required (brew install node)"; exit 1; }
PY=$(command -v python3.12 || true)
if [[ -z $PY ]]; then say "Installing Python 3.12 (brew)"; brew install python@3.12; PY=$(brew --prefix python@3.12)/bin/python3.12; fi
mkdir -p "$BENCH_HOME" "$MODELS_DIR"

# --- Splash
chip=$(sysctl -n machdep.cpu.brand_string)
if [[ $chip == *"M1"* || $chip == *"M2"* ]]; then
  command -v splash-m1 >/dev/null || { echo "M1/M2: install splash-m1 from https://github.com/paperniuk/splash/releases, then re-run"; exit 1; }
else
  command -v splash >/dev/null || { say "Installing Splash (brew incoai/tap/splash)"; brew install incoai/tap/splash; }
fi
echo "Splash: $(splash --version 2>/dev/null || splash-m1 --version 2>/dev/null) (results were measured with $SPLASH_VERSION)"

# --- oMLX in a venv
if [[ ! -x $BENCH_HOME/venv/bin/omlx ]]; then
  say "Installing oMLX $OMLX_VERSION"
  $PY -m venv "$BENCH_HOME/venv"
  "$BENCH_HOME/venv/bin/pip" install -q --upgrade pip
  "$BENCH_HOME/venv/bin/pip" install -q "$OMLX_WHEEL_URL" "huggingface_hub>=0.30" "aiohttp==3.12.15"
fi

# --- models (pinned revisions)
dl() { # repo revision
  local dest="$MODELS_DIR/$1"
  if [[ -n ${REUSE_MODELS:-} && -f $dest/config.json ]]; then echo "reusing $dest (REUSE_MODELS set; make sure it is revision ${2:0:7})"; return; fi
  if [[ -f $dest/.bench-revision && $(cat "$dest/.bench-revision") == "$2" ]]; then echo "ok  $1@${2:0:7}"; return; fi
  say "Downloading $1@${2:0:7}"
  "$BENCH_HOME/venv/bin/hf" download "$1" --revision "$2" --local-dir "$dest"
  echo "$2" > "$dest/.bench-revision"
}
dl "$MODEL_REPO" "$MODEL_REVISION"
dl "$DRAFT_REPO" "$DRAFT_REVISION"
[[ -n ${INCLUDE_STOCK:-} ]] && dl "$STOCK_MODEL_REPO" "$STOCK_MODEL_REVISION"
[[ -n ${INCLUDE_V4:-} ]] && dl "$V4_MODEL_REPO" "$V4_MODEL_REVISION"

# --- oMLX config (its own base path)
O=$BENCH_HOME/omlx; mkdir -p "$O/cache" "$O/logs"
MODEL_ID=${MODEL_REPO#*/}; STOCK_ID=${STOCK_MODEL_REPO#*/}; V4_ID=${V4_MODEL_REPO#*/}
cat > "$O/settings.json" <<EOF
{
 "version": "1.0",
 "server": {"host": "127.0.0.1", "port": $BENCH_PORT, "log_level": "info", "auto_start_on_launch": false},
 "model": {"model_dirs": ["$MODELS_DIR"], "model_dir": "$MODELS_DIR", "model_fallback": false, "hide_helper_models": true},
 "scheduler": {"max_concurrent_requests": 8, "chunked_prefill": true},
 "cache": {"enabled": true, "ssd_cache_dir": "$O/cache", "ssd_cache_max_size": "32GB", "hot_cache_max_size": "20GB"},
 "auth": {"api_key": "$BENCH_API_KEY", "allow_unauthenticated_inference": false},
 "sampling": {"max_context_window": 131072, "temperature": 0.6, "top_p": 1.0, "top_k": 0}
}
EOF
cat > "$O/model_settings.json" <<EOF
{"version": 3, "models": {"$MODEL_ID": {
  "max_context_window": 131072, "temperature": 0.6, "top_p": 1.0, "top_k": 0,
  "external_engine": "splash", "mtp_enabled": false, "specprefill_enabled": false, "turboquant_kv_enabled": false,
  "is_default": true},
  "$STOCK_ID": {
  "max_context_window": 131072, "temperature": 0.6, "top_p": 1.0, "top_k": 0,
  "external_engine": "splash", "mtp_enabled": false, "specprefill_enabled": false, "turboquant_kv_enabled": false},
  "$V4_ID": {
  "max_context_window": 131072, "temperature": 0.6, "top_p": 1.0, "top_k": 0,
  "external_engine": "splash", "mtp_enabled": false, "specprefill_enabled": false, "turboquant_kv_enabled": false}}}
EOF

# --- pi (pinned) with its own agent dir
if [[ ! -x $BENCH_HOME/pi/node_modules/.bin/pi ]]; then
  say "Installing pi $PI_VERSION"
  mkdir -p "$BENCH_HOME/pi"; (cd "$BENCH_HOME/pi" && npm init -y >/dev/null && npm install -s "@earendil-works/pi-coding-agent@$PI_VERSION")
fi
A=$BENCH_HOME/agent; mkdir -p "$A"
cat > "$A/models.json" <<EOF
{"providers": {"bench": {
  "api": "openai-completions", "baseUrl": "http://127.0.0.1:$BENCH_PORT/v1", "apiKey": "$BENCH_API_KEY", "authHeader": true,
  "models": [{"id": "$MODEL_ID", "name": "Inkling 2 Mini (bench)", "reasoning": true, "input": ["text"],
    "contextWindow": 131072, "maxTokens": 32768, "cost": {"input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0},
    "thinkingLevelMap": {"off": "none", "minimal": "minimal", "low": "low", "medium": "medium", "high": "high", "xhigh": "xhigh", "max": "max"}},
   {"id": "$STOCK_ID", "name": "Inkling 2 Mini stock (bench)", "reasoning": true, "input": ["text"],
    "contextWindow": 131072, "maxTokens": 32768, "cost": {"input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0},
    "thinkingLevelMap": {"off": "none", "minimal": "minimal", "low": "low", "medium": "medium", "high": "high", "xhigh": "xhigh", "max": "max"}},
   {"id": "$V4_ID", "name": "Inkling 2 Mini pi-final (bench)", "reasoning": true, "input": ["text"],
    "contextWindow": 131072, "maxTokens": 32768, "cost": {"input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0},
    "thinkingLevelMap": {"off": "none", "minimal": "minimal", "low": "low", "medium": "medium", "high": "high", "xhigh": "xhigh", "max": "max"}}]}}}
EOF
cat > "$A/settings.json" <<EOF
{"defaultProvider": "bench", "defaultModel": "$MODEL_ID", "enabledModels": ["bench/$MODEL_ID", "bench/$STOCK_ID", "bench/$V4_ID"], "defaultThinkingLevel": "low",
 "retry": {"enabled": true, "maxRetries": 30, "baseDelayMs": 3000, "maxAgentDelayMs": 120000}}
EOF

say "Setup done. Next:  $HERE/server.sh start   then   $HERE/suite.sh"
