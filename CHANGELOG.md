# Changelog

## 0.1.1
- Deadline per background request (`PI_PRECOMPACT_TIMEOUT`, default 300 s). Before, a summary or warm-up request the server never finished kept the extension busy for the rest of the session, and every later compaction waited the 150 s cap. pi's own summary call has the same gap (see [pi-context-thrift](https://github.com/ganzuul/pi-context-thrift) FINDINGS §11).

## 0.1.0
- First release: cached background summary, warm-up of the post-compaction request, turn-boundary / idle apply, adaptive trigger, instant `session_before_compact` when pi's own threshold fires first.
