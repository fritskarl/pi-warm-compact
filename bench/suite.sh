#!/bin/zsh
# The full test set: interleaved pairs (base, precompact) so slow drift (thermals, cache) hits both equally.
#   AUTO_PAIRS (3) autonomous pairs, ~12-13 min per run on an M3 Max
#   INTER_PAIRS (2) interactive pairs (20 s think time), ~40 min per run on an M3 Max
#   STOCK_PAIRS (0) autonomous pairs with the stock Inkling model (needs setup with INCLUDE_STOCK=1)
#   EXTRA_VARIANTS: optional space-separated paths of other pi compaction extensions to include in every round
# M3 Max total with defaults: ~4.5 h. Plug in the power adapter; keep the Mac awake (caffeinate is used).
set -euo pipefail
HERE=${0:A:h}
AUTO_PAIRS=${AUTO_PAIRS:-3}; INTER_PAIRS=${INTER_PAIRS:-2}; STOCK_PAIRS=${STOCK_PAIRS:-0}; THINK=${THINK:-20}
"$HERE/server.sh" status | grep -q up || { echo "start the server first: $HERE/server.sh start"; exit 1; }
variants=(base precompact ${=EXTRA_VARIANTS:-})
stamp=$(date +%Y%m%d-%H%M)
# warm-up run so the model is loaded and Splash has converted it (not counted)
python3 "$HERE/run.py" --mode autonomous --variant base --nmod 3 --label "warmup-$stamp" >/dev/null || true
for i in $(seq 1 $AUTO_PAIRS); do for v in $variants; do
  caffeinate -i python3 "$HERE/run.py" --mode autonomous --variant "$v" --label "auto-${v:t:r}-$stamp-$i"
done; done
for i in $(seq 1 $INTER_PAIRS); do for v in $variants; do
  caffeinate -i python3 "$HERE/run.py" --mode interactive --variant "$v" --think "$THINK" --label "inter-${v:t:r}-$stamp-$i"
done; done
for i in $(seq 1 $STOCK_PAIRS); do for v in $variants; do
  caffeinate -i python3 "$HERE/run.py" --mode autonomous --model stock --variant "$v" --label "stock-auto-${v:t:r}-$stamp-$i"
done; done
python3 "$HERE/summarize.py"
