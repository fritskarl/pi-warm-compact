# Results

### Apple M3 Max, 40-core GPU, 128 GB (macOS 27.3)

| mode | variant | runs | active s (median, range) | s/turn | wait at compaction s | first turn after s | cache read first turn | user wait s (interactive) | max prompt latency s | facts | tests |
|---|---|---|---|---|---|---|---|---|---|---|---|
| autonomous | base | 1 | 674 (674-674) | 2.7 | 87.0 | 39.5 | 0 | - | - | 8/8 | 1/1 |
| autonomous | precompact | 1 | 579 (579-579) | 2.4 | 0.0 | 11.5 | 22848 | - | - | 8/8 | 1/1 |
| autonomous (stock model) | base | 2 | 780.0 (740-820) | 2.4 | 95.8 | 38.0 | 0.0 | - | - | 8/8 | 2/2 |
| autonomous (stock model) | precompact | 2 | 538.5 (476-601) | 2.2 | 0.0 | 12.6 | 22832.0 | - | - | 8/8 | 2/2 |

## Compaction pause per harness (same model, each harness with its own default compaction settings)

| machine | harness | version | compactions | pause per compaction s (last turn before -> first turn after done) | whole task s | turns | facts | tests |
|---|---|---|---|---|---|---|---|---|
| Apple M3 Max 40c 128 GB | hermes | Hermes Agent v0.23.4 | 1 | 139.7 | 2085 | 245 | 8/8 | OK |
| Apple M3 Max 40c 128 GB | opencode | 1.19.6 | 2 | 103.4, 102.7 | 1051 | 554 | 8/8 | OK |
| Apple M3 Max 40c 128 GB | pi | 1.7.0 | 1 | 125.9 | 683 | 247 | 8/8 | OK |
| Apple M3 Max 40c 128 GB | pi-precompact | 1.7.0 | 1 | 18.9 | 436 | 228 | 8/8 | OK |
