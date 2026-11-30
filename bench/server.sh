#!/bin/zsh
# start | stop | status  -- the benchmark's own oMLX server (127.0.0.1:$BENCH_PORT, default 8010). Never autostarts.
set -uo pipefail
BENCH_HOME=${BENCH_HOME:-$HOME/.pi-precompact-bench}; BENCH_PORT=${BENCH_PORT:-8010}
O=$BENCH_HOME/omlx; PIDF=$O/server.pid
up() { curl -s -m 3 "http://127.0.0.1:$BENCH_PORT/health" | grep -q healthy; }
case ${1:-status} in
  start)
    up && { echo "already running"; exit 0; }
    nohup "$BENCH_HOME/venv/bin/omlx" serve --base-path "$O" --host 127.0.0.1 --port "$BENCH_PORT" >> "$O/logs/serve.out" 2>&1 < /dev/null &
    echo $! > "$PIDF"; disown
    for i in {1..90}; do up && { echo "oMLX up on :$BENCH_PORT"; exit 0; }; sleep 2; done
    echo "oMLX did not come up; see $O/logs/serve.out"; exit 1 ;;
  stop) [[ -f $PIDF ]] && kill "$(cat "$PIDF")" 2>/dev/null; rm -f "$PIDF"; echo stopped ;;
  status) up && echo "up on :$BENCH_PORT" || echo down ;;
esac
