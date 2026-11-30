# Results

### Apple M3 Max, 40-core GPU, 128 GB (macOS 27.3)

| mode | variant | runs | turns (median) | output tokens (median) | active s (median, range) | s/turn | wait at compaction s | first turn after s | cache read first turn | user wait s (interactive) | max prompt latency s | facts | tests |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| autonomous | base | 1 | 247 | - | 674 (674-674) | 2.7 | 87.0 | 39.5 | 0 | - | - | 8/8 | 1/1 |
| autonomous | precompact | 1 | 243 | - | 579 (579-579) | 2.4 | 0.0 | 11.5 | 22848 | - | - | 8/8 | 1/1 |
| autonomous, thinking high | base | 2 | 244.5 | 48685.5 | 682.0 (666-698) | 2.8 | 91.2 | 42.5 | 0.0 | - | - | 8/8 | 2/2 |
| autonomous, thinking high | precompact | 2 | 246.0 | 49261.5 | 613.5 (598-629) | 2.5 | 0.0 | 13.4 | 22672.0 | - | - | 8/8 | 2/2 |
| autonomous (stock model) | base | 2 | 322.5 | - | 780.0 (740-820) | 2.4 | 95.8 | 38.0 | 0.0 | - | - | 8/8 | 2/2 |
| autonomous (stock model) | precompact | 2 | 247.5 | - | 538.5 (476-601) | 2.2 | 0.0 | 12.6 | 22832.0 | - | - | 8/8 | 2/2 |
| autonomous (v4 model) | base | 1 | 166 | 24764 | 479 (479-479) | 2.9 | 88.9 | 38.1 | 0 | - | - | 8/8 | 1/1 |
| autonomous (v4 model) | precompact | 1 | 245 | 49277 | 626 (626-626) | 2.6 | 0.0 | 13.9 | 21344 | - | - | 8/8 | 1/1 |
| autonomous (v4 model), thinking high | base | 2 | 205.5 | 36857.0 | 576.0 (473-679) | 2.8 | 87.7 | 39.5 | 0.0 | - | - | 8/8 | 2/2 |
| autonomous (v4 model), thinking high | precompact | 2 | 245.0 | 49129.5 | 663.0 (599-727) | 2.7 | 0.0 | 16.9 | 18192.0 | - | - | 8/8 | 2/2 |

## Compaction pause per harness (same model, each harness with its own default compaction settings)

| machine | harness | version | compactions | pause per compaction s (last turn before -> first turn after done) | whole task s | turns | facts | tests |
|---|---|---|---|---|---|---|---|---|
| Apple M3 Max 40c 128 GB | hermes | Hermes Agent v0.23.4 | 1 | 139.7 | 2085 | 245 | 8/8 | OK |
| Apple M3 Max 40c 128 GB | opencode | 1.19.6 | 2 | 103.4, 102.7 | 1051 | 554 | 8/8 | OK |
| Apple M3 Max 40c 128 GB | pi | 1.7.0 | 1 | 125.9 | 683 | 247 | 8/8 | OK |
| Apple M3 Max 40c 128 GB | pi-precompact | 1.7.0 | 1 | 18.9 | 436 | 228 | 8/8 | OK |
