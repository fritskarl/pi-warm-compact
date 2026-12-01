# pi-warm-compact

*Formerly `fritskarl/pi-precompact`; renamed on 2026-12-01 because [patlux/pi-precompact](https://github.com/patlux/pi-precompact) had the name first. That extension runs pi's own compaction early and holds the result; this one writes the summary from the server's prompt cache and pre-warms the next prompt. Old links redirect here. Don't install both: they hook the same compaction event.*

**No more compaction pause for local models in [pi](https://pi.dev).** The summary is written in the background from the server's prompt cache. The post-compaction prompt is pre-warmed, and the compaction is applied at a turn boundary. pi's own compaction stops the agent for about 2 minutes on a local model. With this extension it doesn't stop, and the first turn afterwards is a prompt-cache hit.

**Why this exists.** I'm working towards the fastest *high-quality* agentic coding on local hardware: a model tuned for its harness, a fast engine, and no avoidable waits in the agent loop.
- **Step 1:** the model, [fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e](https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-oQ4e) (Inkling 2 Mini Unbound v3 + Fast + a pi-adapted LoRA, quantized for oMLX).
- **Step 2:** this extension. Compaction was the biggest remaining stall, about 2 minutes per compaction on a 128K local model.

Every number here is measured and reproducible with `bench/`.

## Results

M3 Max (40-core GPU, 128 GB), oMLX 0.8.5 + Splash, 128K context, the `bench/` workload: about 245 agent turns with one compaction. Times are the whole task, from first prompt to done.

**End to end, stock model vs the full setup** (public bench, 2 runs per cell):

| | pi (built-in compaction) | pi + warm-compact |
|---|---:|---:|
| Stock Inkling 2 Mini ([mlx-community oQ4e-mtp](https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp)) | 740 / 820 s | 476 / 601 s |
| Step 1 model (above) | 674 / 683 s | 436 / 579 s |
| Agent stopped at compaction | 87–97 s | 0 s |
| First turn after compaction | 37–40 s (nothing from cache) | 9–19 s (22–24K tokens from cache) |
| Facts kept across compaction / tests passing | 8/8, all | 8/8, all |

From stock Inkling + pi to the full setup, the whole task went from a median of 780 s to 508 s (−35%). **Almost all of that comes from the extension.** On this task both models finish correctly, and the speed difference between the two models is within run-to-run noise (±100 s). In earlier development runs on my own pi setup (4 pairs, step 1 model) the autonomous gain was only −5% (735 → 700 s). So expect anywhere from 5% to 30% for autonomous runs; the samples are small.

**With harness-hub's final pi adapter** ([v3-Fast-pi-final-oQ4e](https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e)), thinking `high`, 2 runs per cell, the step 1 model rerun alongside:

| | pi | pi + warm-compact |
|---|---:|---:|
| Step 1 model | 678 / 700 s | 601 / 631 s |
| Final-adapter model | 682 / 475 s ¹ | 730 / 601 s |
| Agent stopped at compaction | 86–93 s | 0 s |
| First turn after compaction | 37–43 s | 10–17 s |

The extension behaves the same with the new adapter: no pause, and a 2–4× faster first turn after compaction. When both models take the same approach, they are equally fast (about 245 turns, 49K output tokens, 2.4–3.0 s per turn). ¹ In 2 of its 6 runs, including one at thinking `low`, the final-adapter model added the docstrings with about 85 bash commands instead of 80 separate edits: 166 turns, about 24K output tokens, about 480 s, and still 8/8 with all tests passing. That fits harness-hub's claim of fewer output tokens, but with 6 runs it's a hint. Run-to-run noise on this task is about ±10%.

**Interactive** (simulated user, 81 prompts, 20 s think time, step 1 model, 2 runs each):

| | pi | pi + warm-compact |
|---|---:|---:|
| Slowest reply | **102–153 s** | **18 s** |
| Total time spent waiting on the agent | 604–611 s | 485–521 s (−15–20%) |

In autonomous runs on a single GPU, the background summary and warm-up compete with the working agent, so the whole run gains less than the pause it removes. In interactive use the GPU is idle while you read and type, so that work is effectively free.

**It's not just pi.** Same model and server, each harness with its own default compaction settings, measured by a logging proxy from the last turn before compaction until the first turn after it is done (`bench/harness_pause.py`):

| Harness | Compactions | Pause per compaction |
|---|---:|---:|
| pi 1.7.0 | 1 | 126 s |
| Hermes Agent 0.23.4 | 1 | 140 s |
| OpenCode 1.19.6 | 2 | 103 s, 103 s |
| **pi 1.7.0 + warm-compact** | 1 | **19 s** (the first turn itself; the agent never stops) |

Whole-task times differ a lot between harnesses (pi 683 s, OpenCode 1051 s, Hermes 2085 s) for reasons that have nothing to do with compaction (prompt size, tool format, number of turns), so I don't compare those. This extension is pi-only; the same approach should work for any harness that compacts.

**On a 16 GB RTX 5060 Ti.** pi on the Mac, the model server on a Linux PC with an RTX 5060 Ti 16 GB (PCIe 3.0 x8), 128K context, thinking `high`, the final-adapter model as a 10.3 GiB GGUF ² (all runs below use that file except the first llama.cpp column). Two servers: [PolyStrata](https://github.com/simplexai-labs/PolyStrata) (6864a41, its own engine for llama.cpp GGUFs, fp8 K/V, DFlash 2 drafter, `--conversation-cache-mib auto`, `--prompt-cache 64`) and llama.cpp b12898 (q8_0 K/V, `-ub 512`, `--cache-ram 32768`, DFlash 2 drafter). Seconds per turn is the number to compare: the model takes 170 to 340 turns for the same task, so whole-task times vary a lot.

| | PolyStrata, pi | PolyStrata, pi + warm-compact | llama.cpp, pi ¹ | llama.cpp, pi + warm-compact |
|---|---:|---:|---:|---:|
| Runs | 2 | 3 | 1 | 3 |
| Seconds per turn | 2.37 / 2.85 | **2.48 / 2.26 / 2.40** | 5.3 | 3.40 / 3.45 / 3.32 |
| Agent stopped at compaction | 48 / 51 s | **0 s** | 93 s | 0 s |
| First turn after compaction | 20 s | 12–17 s (16.8K from cache) | 35 s | 7–11 s (16.4K from cache) |
| Summary from cache | – | 28 s (89.3K of 89.6K cached) | – | 40 s (103.1K of 103.4K cached) |
| Facts kept / tests passing | 8/8, all | 8/8, all | 8/8, all | 8/8, all |

¹ IQ3_M (12.0 GiB) without a drafter; it took the bash shortcut (166 turns), so only its per-turn time compares. ² The same checkpoint with a per-layer quantization map ([GGUF](https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF), KL 0.027 against its source). PolyStrata holds all of its experts in VRAM at 128K (14.5 GB in use), prefills 1,380 t/s at 117K tokens (llama.cpp: ~620) and takes 30% less time per turn than llama.cpp on the same card and file. With warm-compact the RTX is as fast as the M3 Max (2.45–2.98 s per turn above). PolyStrata parks a conversation in host RAM when another request comes in and brings it back in under 0.4 s, which is exactly what warm-compact needs; but its default of 6 checkpoints per conversation drops the ones bunched at the end of the prompt, so the agent's turn after the summary request re-read 24K tokens. `--prompt-cache 64` (about 150 MB of RAM per checkpoint) keeps them.

## Why pi's compaction is slow on local models

When pi compacts, the agent stops while the model reads the whole history (~110K tokens) and writes a summary. That already takes over a minute on a Mac. Then the next request starts with a brand-new prompt (system prompt + summary + recent messages). That prompt isn't in the server's cache, so the first turn re-reads ~30–40K tokens from scratch.

Cloud APIs hide most of this. Local servers don't. Prefix caches of hybrid models (recurrent + attention layers, like Qwen3.5/3.6-style GDN models) are also strict: a cache hit only happens for an **exact earlier prompt plus appended text**. Cut a cached prompt short or change anything in the middle, and the hit drops to ~0.

## How it works

1. **Capture.** The extension keeps pi's last request body (`before_provider_request`) and headers.
2. **Summarize from cache, in the background.** At an adaptive point before pi's threshold (window − reserveTokens), it re-sends that exact request plus one extra user message: *"summarize everything up to «…»"*. The whole prefix is already cached, so the server only has to **write** the summary (~30–50 s). The agent keeps working.
3. **Warm up.** It builds pi's exact post-compaction request (system prompt + summary message + kept tail) and sends it once with `max_tokens: 1`, so the server caches it.
4. **Apply.** Near pi's threshold it hands pi a compaction entry at a turn boundary (`turn_end`, which doesn't abort the running turn), or right away if pi is idle. If pi's own threshold fires first, `session_before_compact` returns the prepared summary instantly. pi's next request extends the warmed prompt, so it's a near-full cache hit.
5. **Fall back.** Anything unexpected (branch switch, cut point not found, server error) → the extension returns nothing and pi compacts the normal way.

The idea of asynchronous, append-only compaction comes from Microsoft's *CompactionBench / APEC* (Nov 2026). On oMLX I found the append-only cache gain itself is nil after a compaction (the new prompt is a different prefix). The gains here come from moving the work off the critical path and pre-warming the exact next prompt.

## Install

```bash
pi install git:github.com/fritskarl/pi-warm-compact
```

It works with any OpenAI-compatible local server whose prefix cache can hold several branches of the same prefix at once (the summary request and the agent's next turn both extend the same prompt). oMLX/Splash, llama.cpp (with its context checkpoints and `--cache-ram` prompt cache) and PolyStrata (with `--prompt-cache 64`; its default of 6 checkpoints is too few) can do this. On a 16 GB NVIDIA card I recommend PolyStrata. Engines that keep a single cache per conversation and reset it on any change would lose the agent's cache to the summary request, so this extension would make them slower: Strata 0.2.23's Inkling engine is one today (see [Strata #7336](https://github.com/Niko1221/Strata/issues/7336) and [#7620](https://github.com/Niko1221/Strata/issues/7620)). Tested with oMLX 0.8.5 + the Splash engine, llama.cpp b12898 and PolyStrata 6864a41. It only acts on `openai-completions` providers and does nothing for cloud providers.

| Env var | Default | Meaning |
|---|---|---|
| `PI_NO_WARM_COMPACT=1` | off | disable (or `/warm-compact off` inside pi) |
| `PI_WARM_COMPACT_KEEP_TAIL` | 12000 | tokens kept verbatim after the summary |
| `PI_WARM_COMPACT_MAX_OUT` | 2000 | max summary tokens |
| `PI_WARM_COMPACT_LEAD` | 1.0 | how early to start (× measured preparation time) |
| `PI_WARM_COMPACT_TIMEOUT` | 300 | seconds before a background summary or warm-up request is given up; pi then compacts as usual |
| `PI_WARM_COMPACT_MIN_WINDOW` | 48000 | below this context window the extension stays off |
| `PI_WARM_COMPACT_MAX_AFTER` | 0.85 | apply a prepared compaction only if the warmed prompt is at most this fraction of pi's threshold |
| `PI_WARM_COMPACT_MAX_FAILURES` | 2 | pause background work after this many failures in a row (`/warm-compact on` resumes) |
| `PI_WARM_COMPACT_DEBUG` | – | log file with timings and cache hits |

The old `PI_PRECOMPACT_*` / `PI_NO_PRECOMPACT` names still work. Inside pi, `/warm-compact status` shows what it is doing; `on`, `off` and `reset` do what they say.

## Reproduce / benchmark your Mac

The `bench/` folder sets up the exact environment in one folder (`~/.pi-precompact-bench`). It doesn't touch your own oMLX, pi or models.

```bash
git clone https://github.com/fritskarl/pi-warm-compact && cd pi-warm-compact
bench/setup.sh          # oMLX 0.8.5.dev1, Splash, pi 1.7.0, model + drafter at pinned revisions (~20 GB)
bench/server.sh start   # oMLX on 127.0.0.1:8010 (never autostarts; bench/server.sh stop)
bench/suite.sh          # 3 autonomous + 2 interactive pairs, ~4.5 h on an M3 Max
```

Optional: `INCLUDE_STOCK=1 bench/setup.sh` plus `STOCK_PAIRS=2 bench/suite.sh` adds the stock model, `INCLUDE_V4=1 bench/setup.sh` plus `bench/run.py --model v4 --thinking high` runs the final-adapter model, and `bench/harness_pause.py --harness pi|pi-precompact|hermes|opencode` measures the pause per harness (`pi-precompact` is pi with this extension; the flag kept its old name).

Results land in `results/<chip>-<gpu cores>-<memory>/` and `results/SUMMARY.md`. **Please open a PR with your results folder**, especially from M4/M5 Pro/Max/Ultra machines. Requirements: Apple Silicon, macOS 15+, ≥48 GB memory recommended, Homebrew, Node 22.19+. M1/M2 need `splash-m1`.

Pinned versions are in `bench/versions.env`. The workload (`workloads/docstrings-80`) is 80 small Python modules. The agent adds docstrings and runs the tests module by module. Eight `# NOTE:` facts are spread across the modules, so every run crosses pi's threshold once and the bench can check that facts survive the compaction. You can also compare other compaction extensions: `EXTRA_VARIANTS="/path/to/other-extension.ts" bench/suite.sh`.

## Limitations

- Measured on one machine (M3 Max) and three models so far. That's why the benchmark exists.
- Only measured with a 128K context window. Below 48K the extension stays off. Small windows are a problem for pi itself: with its defaults (keep 20K recent tokens, reserve 16K), compaction frees too little on a 24–32K window, and near the edge pi lowers `max_tokens` to as little as 1, so the model stops after one token (found by [pi-context-thrift](https://github.com/ganzuul/pi-context-thrift), FINDINGS §10). For small windows, lower pi's `keepRecentTokens` / `reserveTokens` or use a larger window.
- Interactive numbers come from a simulated user (fixed 20 s think time), not real people.
- Autonomous gains varied from 5% to 30% between runs; the samples are small (2–4 runs per setup). The reliable win is the removed pause.
- The step 1 model's own benefit (behaviour in pi) isn't measured by this benchmark; on this task it was about as fast as stock Inkling.
- It depends on pi internals (summary rendering, `turn_end` entries) as of pi 1.7.0.

## Related work

I came up with the summary-from-the-cache idea independently while working on the compaction pause (late November 2026). Others got there earlier, with different goals:

- **[pi-cached-compaction](https://github.com/nicobailon/pi-cached-compaction)** (Nico Bailon, October 2026) sends pi's conversation byte for byte plus one summary instruction, so a cloud provider reads it at the cache price. Its goal is cost, and it runs at compaction time, so the agent still waits for the summary. **[pi-cache-keeper](https://github.com/ngvoicu/pi-cache-keeper)** is a fork that adds an earlier threshold, compacting just before a cloud cache expires, keeping the cache warm during breaks and a fallback model.
- **[patlux/pi-precompact](https://github.com/patlux/pi-precompact)** runs pi's own compaction early, in the background, and hands the result to pi at its threshold. It works with any provider, but doesn't reuse the prompt cache or warm the next prompt.
- **Microsoft's CompactionBench / APEC** (asynchronous, append-only compaction), see *How it works* above.

What this extension adds for local models: the summary is written **in the background** from the cache while the agent keeps working, the exact post-compaction prompt is **pre-warmed** so the first turn after compaction is a cache hit, and the compaction is applied at a turn boundary without interrupting the running turn. Together that removes the pause, not just its cost.

A side effect all cache-based summaries share: the summarizer sees the full tool output already in the conversation, not pi's 2,000-character cut of it.

## License

MIT
