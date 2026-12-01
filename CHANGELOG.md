# Changelog

## 0.2.1
- Reads `settings.json` from pi's own agent directory (honours `--agent-dir`) instead of always `~/.pi/agent`.
- README: RTX 5060 Ti results with PolyStrata (3 runs) next to llama.cpp (3 runs); PolyStrata listed as a supported server, with `--prompt-cache 64`.

## 0.2.0 — Renamed to pi-warm-compact
- **New name.** `fritskarl/pi-precompact` is now `fritskarl/pi-warm-compact` (GitHub redirects the old URL). [patlux/pi-precompact](https://github.com/patlux/pi-precompact) had the name first. File `extensions/warm-compact.ts`, status key `warm-compact`, env vars `PI_WARM_COMPACT_*` / `PI_NO_WARM_COMPACT`; the old `PI_PRECOMPACT_*` names still work.
- Ideas borrowed from patlux/pi-precompact:
  - A prepared compaction is only applied if the branch up to the cut point is unchanged (hash of the entries), not just if the cut entry still exists.
  - Prepared work is dropped on a model or thinking-level change, on session switch / fork / tree navigation, and when a compaction fails.
  - Background work pauses after 2 failures in a row (`PI_WARM_COMPACT_MAX_FAILURES`).
  - One total deadline per background job (2 × `PI_WARM_COMPACT_TIMEOUT`); `session_before_compact` waits at most for what is left of it.
  - A prepared compaction is skipped if the warmed prompt is over 85% of pi's threshold (`PI_WARM_COMPACT_MAX_AFTER`), so pi doesn't compact again right after.
  - Discarded prepared work is logged with the reason.
  - `/warm-compact status|on|off|reset`, and a warning on pi versions other than 1.7.x.

## 0.1.1
- Deadline per background request (`PI_PRECOMPACT_TIMEOUT`, default 300 s). Before, a summary or warm-up request the server never finished kept the extension busy for the rest of the session, and every later compaction waited the 150 s cap. pi's own summary call has the same gap (see [pi-context-thrift](https://github.com/ganzuul/pi-context-thrift) FINDINGS §11).

## 0.1.0
- First release: cached background summary, warm-up of the post-compaction request, turn-boundary / idle apply, adaptive trigger, instant `session_before_compact` when pi's own threshold fires first.
