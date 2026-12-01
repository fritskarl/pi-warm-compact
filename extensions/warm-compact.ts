// pi-warm-compact (formerly fritskarl/pi-precompact): background compaction for pi with a local model server
// (oMLX / Splash, llama.cpp). The compaction pause disappears and the first turn after compaction is a prompt-cache hit.
//
// How it works
//  1. pi's last request body is captured (before_provider_request). Once the context passes an adaptive point before
//     pi's own threshold (window - reserveTokens), the extension re-sends that exact request plus one extra user
//     message: "summarize everything up to «...»". The server already has the whole prefix cached, so it only has to
//     WRITE the summary. The main agent keeps working meanwhile.
//  2. It builds pi's exact post-compaction request (system prompt + summary message + kept tail) and sends it once with
//     max_tokens 1, so the server caches it ("warm-up").
//  3. Near pi's threshold it applies the compaction itself at a turn boundary (a turn_end compaction entry, which does
//     not abort the running turn), or when pi is idle (interactive). If pi's own threshold fires first,
//     session_before_compact returns the prepared summary instantly. pi's next request extends the warmed prompt, so
//     it is a near-full cache hit.
//  Anything unexpected (branch switched, alignment not found, server error): return nothing, pi compacts normally.
//
// Inspired by Microsoft's CompactionBench / APEC (asynchronous, append-only compaction). Prefix caches of hybrid
// models (recurrent + attention layers) only reuse an EXACT earlier prompt + appended text, so this extension never
// truncates or edits a cached prompt; it only appends to it.
//
// Knobs (env): PI_NO_WARM_COMPACT=1 (off), PI_WARM_COMPACT_DEBUG=<log file>, PI_WARM_COMPACT_KEEP_TAIL (12000 tokens
// kept verbatim), PI_WARM_COMPACT_MAX_OUT (2000 summary tokens), PI_WARM_COMPACT_LEAD (1.0),
// PI_WARM_COMPACT_PREP_SECONDS (90, first guess of how long summary + warm-up take), PI_WARM_COMPACT_BACKENDS
// ("provider/model,..." for the cold fallback; default: the current model). The old PI_PRECOMPACT_* / PI_NO_PRECOMPACT
// names still work. In pi: /warm-compact status|on|off|reset.
import { readFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { homedir } from "node:os";
import { createHash } from "node:crypto";
import { createRequire } from "node:module";
import { convertToLlm, estimateTokens, serializeConversation } from "@earendil-works/pi-coding-agent";
import * as piApi from "@earendil-works/pi-coding-agent";
// pi's agent directory (honours --agent-dir); ~/.pi/agent on pi versions that don't export it.
const agentDir = (): string => { try { return (piApi as any).getAgentDir?.() || join(homedir(), ".pi/agent"); } catch { return join(homedir(), ".pi/agent"); } };

const env = (k: string) => process.env[`PI_WARM_COMPACT_${k}`] ?? process.env[`PI_PRECOMPACT_${k}`];
const STATUS = "warm-compact";
// Turned off for this pi process by /warm-compact off, or paused after repeated failures.
let disabled = false;
const off = () => disabled || process.env.PI_NO_WARM_COMPACT === "1" || process.env.PI_NO_PRECOMPACT === "1";
// pi versions whose internals (summary rendering, turn_end compaction entries) this was tested against.
const TESTED_PI = /^1\.7\./;
function piVersion(): string | undefined {
	if (typeof (piApi as any).VERSION === "string") return (piApi as any).VERSION;
	try {
		const req = createRequire(import.meta.url);
		let dir = dirname(req.resolve("@earendil-works/pi-coding-agent"));
		for (let i = 0; i < 5; i++, dir = dirname(dir)) {
			try {
				const pkg = JSON.parse(readFileSync(join(dir, "package.json"), "utf8"));
				if (pkg?.name === "@earendil-works/pi-coding-agent") return String(pkg.version);
			} catch {}
		}
	} catch {}
	return undefined;
}
// A prepared compaction is only applied when the warmed post-compaction prompt is at most this fraction of pi's
// threshold, so pi does not hit its threshold again right after (it would compact twice).
const MAX_AFTER_FRACTION = Number(env("MAX_AFTER") ?? 0.85);
// Pause background work after this many failures in a row (until the next successful compaction or /warm-compact on).
const MAX_FAILURES = Number(env("MAX_FAILURES") ?? 2);

// START / PREP are fractions of pi's own compaction threshold (window - reserveTokens), so we compact about as
// often as pi would, just earlier and without the pause.
const START_FRACTION = Number(env("START") ?? 0.5);
const KEEP_TAIL_TOKENS = Number(env("KEEP_TAIL") ?? 12_000);
const MAX_SUMMARY_FRACTION = Number(env("MAX_SUMMARY") ?? 0.3);
// When the (append-only) summary would exceed this fraction of pi's threshold, the final segment instead writes one
// condensed summary of the whole session (also from the prompt cache) that replaces the earlier summary.
const MERGE_FRACTION = Number(env("MERGE") ?? 0.12);
// Right before warming, summarize what accumulated since the last segment if it is at least this big, so the kept
// tail is back to ~KEEP_TAIL (smaller warm-up, smaller context after compaction).
const FINAL_MIN_SEGMENT = Number(env("FINAL_MIN") ?? 2_000);
const MIN_WINDOW = Number(env("MIN_WINDOW") ?? 48_000);
// Deadline per background request (summary or warm-up). pi's own summary call has no timeout; without one, a request
// the server never finishes would keep `running` set for the rest of the session (no more background work) and make
// every later compaction wait. A cached summary takes ~35 s on an M3 Max. One background job (summary + warm-up) also
// has a total deadline of twice this; session_before_compact waits at most for what is left of it (and never > 150 s).
const REQUEST_TIMEOUT_MS = Number(env("TIMEOUT") ?? 300) * 1000;
const deadline = (signal?: AbortSignal) =>
	signal ? AbortSignal.any([signal, AbortSignal.timeout(REQUEST_TIMEOUT_MS)]) : AbortSignal.timeout(REQUEST_TIMEOUT_MS);
// Chunk size of the cold fallback (summarizing without the prefix cache).
const CHUNK_TOKENS: Record<string, number> = {};
const DEFAULT_CHUNK = Number(env("CHUNK") ?? 24_000);
// Cached segments: re-send pi's exact last request (fully in the server's prefix cache) + one "summarize up to X"
// message, so the server only has to WRITE the summary instead of re-reading the history. Only for the main model's own
// server (oMLX/Splash). Measured: 10.6K of 10.6K prompt tokens from cache, 1.5 s instead of 14 s.
const CACHED = env("CACHED") !== "0";
const CACHED_MIN_SEGMENT = Number(env("MIN_SEGMENT") ?? 12_000);
// Apply a ready summary early, at an idle moment (interactive only), once usage passes this fraction. 0 = off.
const APPLY_FRACTION = Number(env("APPLY") ?? 0);
// Prepared route: once usage passes PREP_FRACTION, freeze a cut point, build the final summary, WARM the exact
// post-compaction request in the server cache, then compact ourselves at the next turn boundary. The compaction is
// then instant and pi's first request afterwards is a full cache hit. 0 = off.
const PREP_FRACTION = Number(env("PREP") ?? 0.7);
// Apply a prepared summary only once usage is within this fraction of pi's threshold.
const APPLY_MARGIN = Number(env("APPLY_MARGIN") ?? 0.05);
// pi's rendering of a compaction summary in the LLM context (core/messages.js, pi 1.7.0).
const SUMMARY_PREFIX = "The conversation history before this point was compacted into the following summary:\n\n<summary>\n";
const SUMMARY_SUFFIX = "\n</summary>";
import { appendFileSync } from "node:fs";
const DEBUG_FILE = env("DEBUG"); // e.g. /tmp/warm-compact.log
function dbg(...a: any[]) {
	if (!DEBUG_FILE) return;
	try { appendFileSync(DEBUG_FILE, `[${new Date().toISOString()}] ${a.map((x) => (typeof x === "string" ? x : JSON.stringify(x))).join(" ")}\n`); } catch {}
}

type Msg = any;
type Backend = { provider: string; model: any; chunk: number };

const SEGMENT_PROMPT = `You are summarizing ONE SEGMENT of a long coding-agent session so it can be dropped from the context.
The text in <earlier-summary> is ONLY background: do NOT repeat or rewrite it.
Summarize ONLY what happens in <segment>, concisely, as markdown with these headings (omit empty ones):
### Goal and requests  (new user requests or changed goals in this segment)
### Done  (what was done: files created/changed with paths, commands run and their results, decisions and why)
### Findings  (facts learned: errors, causes, APIs, constraints, values that matter later)
### Open  (unfinished work, failing checks, next steps that were planned)
Keep exact file paths, function names, error messages and numbers, and copy VERBATIM every fact the user asked to remember.
Be brief: terse bullets, at most ~350 words in total. No preamble, no closing remarks.`;

function entryToMessage(e: any): Msg | null {
	if (!e) return null;
	if (e.type === "message" && e.message && e.message.role !== "system") return e.message;
	if (e.type === "custom_message" && e.content != null) {
		const text = typeof e.content === "string" ? e.content : JSON.stringify(e.content);
		return { role: "user", content: [{ type: "text", text }], timestamp: Date.parse(e.timestamp) || Date.now() };
	}
	return null;
}

const msgTokens = (m: Msg) => {
	try {
		return estimateTokens(m);
	} catch {
		return 0;
	}
};
const textTokens = (s: string | undefined) => Math.ceil((s ?? "").length / 3.5);
function msgText(m: Msg): string {
	const parts: string[] = [];
	const c = m?.content;
	if (typeof c === "string") parts.push(c);
	else if (Array.isArray(c)) for (const x of c) if (x?.type === "text" && typeof x.text === "string") parts.push(x.text);
	return parts.join(" ").replace(/\s+/g, " ").trim();
}
function payloadText(payload: any): string {
	const parts: string[] = [];
	for (const m of payload?.messages ?? []) {
		const c = m?.content;
		if (typeof c === "string") parts.push(c);
		else if (Array.isArray(c)) for (const x of c) if (typeof x?.text === "string") parts.push(x.text);
	}
	return parts.join(" ").replace(/\s+/g, " ");
}
const snippet = (s: string, n: number) => (s.length > n ? s.slice(0, n) : s);
// pi's auto-compaction threshold for the current model: contextWindow - reserveTokens (global + project settings,
// per-model overrides win). Falls back to pi's default reserve of 16384.
function piThreshold(ctx: any): number {
	const w = ctx?.model?.contextWindow ?? 0;
	const key = `${ctx?.model?.provider}/${ctx?.model?.id}`;
	let reserve = 16384;
	for (const f of [join(agentDir(), "settings.json"), join(process.cwd(), ".pi/settings.json")]) {
		try {
			const c = JSON.parse(readFileSync(f, "utf8"))?.compaction ?? {};
			if (typeof c.reserveTokens === "number") reserve = c.reserveTokens;
			const o = c.modelOverrides?.[key];
			if (typeof o?.reserveTokens === "number") reserve = o.reserveTokens;
		} catch {}
	}
	return Math.max(0, w - reserve);
}
const sameMessage = (a: Msg, b: Msg) => !!a && !!b && a.role === b.role && a.timestamp === b.timestamp;

export default function (pi: any) {
	let prepared: any = null; // { summary, cutEntryId, baseCompactionId, readFiles, modifiedFiles, warm, segments }
	let applyAtTurnEnd = false;
	let gen = 0; // bumped on every reset: stale background work must not write state
	let preparing = false;
	let expectWarm: any[] | null = null;
	let postCompactT0 = 0;
	let state = {
		baseCompactionId: "",
		baseSummary: undefined as string | undefined,
		firstEntryId: "",
		coveredEntryIds: [] as string[],
		lastCovered: null as Msg | null,
		segments: [] as string[],
		mergedBase: undefined as string | undefined,
	};
	let running: Promise<void> | null = null;
	let lastPayload: { provider: string; payload: any } | null = null;
	let lastHeaders: Record<string, string> = {};
	let abort: AbortController | null = null;
	let failures = 0; // background failures in a row; at MAX_FAILURES background work pauses
	let jobEnd = 0; // total deadline (ms) of the running background job

	const reset = (why = "") => {
		if (prepared) dbg("discarded prepared compaction", { why, cut: prepared.cutEntryId, segments: prepared.segments, warmTokens: prepared.warmTokens });
		gen++;
		preparing = false;
		abort?.abort();
		abort = null;
		running = null;
		prepared = null;
		applyAtTurnEnd = false;
		state = { baseCompactionId: "", baseSummary: undefined, firstEntryId: "", coveredEntryIds: [], lastCovered: null, segments: [], mergedBase: undefined };
	};

	// Hash of the branch up to and including `cutId`: if anything before the cut changed (tree navigation, fork, an
	// edited or removed entry), a prepared summary no longer describes the context and must not be applied.
	function branchKey(ctx: any, cutId: string): string | null {
		const branch: any[] = ctx.sessionManager?.getBranch?.() ?? [];
		const k = branch.findIndex((x) => x?.id === cutId);
		if (k < 0) return null;
		const h = createHash("sha256");
		for (let i = 0; i <= k; i++) h.update(`${branch[i]?.id ?? ""}|${branch[i]?.type ?? ""}\n`);
		return h.digest("hex");
	}

	// Whether prepared compaction `p` still matches the current session and is small enough to be worth applying.
	function canApply(ctx: any, p: any): boolean {
		if (p.baseCompactionId !== state.baseCompactionId) return false;
		const key = branchKey(ctx, p.cutEntryId);
		if (!key || key !== p.branchKey) { reset("branch changed"); return false; }
		if (p.warmTokens && p.warmTokens > MAX_AFTER_FRACTION * piThreshold(ctx)) { reset("summary + kept tail too big"); return false; }
		return true;
	}

	function failed(what: string, e?: any) {
		failures++;
		dbg("failure", { what, failures, error: e ? String(e?.message ?? e) : undefined });
		if (failures >= MAX_FAILURES) dbg("paused after repeated failures", { failures });
	}

	async function pickBackend(ctx: any): Promise<Backend | null> {
		const wanted = (env("BACKENDS") ?? `${ctx?.model?.provider ?? ""}/${ctx?.model?.id ?? ""}`)
			.split(",")
			.map((s: string) => s.trim())
			.filter(Boolean);
		for (const w of wanted) {
			const [provider, ...rest] = w.split("/");
			const id = rest.join("/");
			if (!provider || !id) continue;
			const model = ctx.modelRegistry?.find?.(provider, id);
			if (model) return { provider, model, chunk: CHUNK_TOKENS[provider] ?? DEFAULT_CHUNK };
		}
		return null;
	}

	// One segment summary of `messages`, with the earlier summary text as background only.
	async function summarizeSegment(ctx: any, b: Backend, messages: Msg[], earlier: string, signal?: AbortSignal): Promise<string> {
		const conversation = serializeConversation(convertToLlm(messages));
		const text =
			(earlier ? `<earlier-summary>\n${earlier.slice(-6000)}\n</earlier-summary>\n\n` : "") +
			`<segment>\n${conversation}\n</segment>\n\n${SEGMENT_PROMPT}`;
		const res = await ctx.modelRegistry.complete(
			b.model,
			{ messages: [{ role: "user", content: [{ type: "text", text }], timestamp: Date.now() }] },
			{ maxTokens: 4096, signal: deadline(signal), cacheRetention: "none" },
		);
		const out = (res?.content ?? [])
			.filter((c: any) => c?.type === "text")
			.map((c: any) => c.text)
			.join("\n")
			.trim();
		if (!out) throw new Error("empty segment summary");
		return out;
	}

	// Summarize `todo` (contiguous, oldest first) via the cached last request. Returns how many of `todo` it covered.
	async function cachedSegment(ctx: any, todo: { id: string; msg: Msg }[], after: Msg | undefined, signal: AbortSignal, merge = false): Promise<{ text: string; covered: number } | null> {
		if (!CACHED || !lastPayload || lastPayload.provider !== ctx.model?.provider) return null;
		const hay = payloadText(lastPayload.payload);
		// End marker: the newest message in todo that has text and is present in the cached request.
		let end = -1;
		let endSnip = "";
		for (let i = todo.length - 1; i >= 0; i--) {
			const next = i + 1 < todo.length ? todo[i + 1].msg : after;
			if (!next || next.role === "toolResult") continue; // the kept part must start at a user/assistant message
			const s = snippet(msgText(todo[i].msg), 120);
			if (s.length >= 24 && hay.includes(s)) { end = i; endSnip = s; break; }
		}
		if (end < 0) { dbg("cached: no end marker in payload"); return null; }
		const prevSnip = state.lastCovered ? snippet(msgText(state.lastCovered), 120) : "";
		const from = prevSnip
			? `starting right AFTER the message that begins with:\n«${prevSnip}»`
			: "starting at the beginning of the conversation (after any earlier compaction summary)";
		const ask = merge
			? `[Context maintenance request from the harness, not from the user. Do NOT call tools and do NOT continue the task.]\n` +
				`Everything up to and including the message that begins with:\n«${endSnip}»\nwill be removed from your context, ` +
				`INCLUDING the earlier compaction summary at the top. Write ONE condensed summary that replaces all of it: the earlier ` +
				`summary plus everything after it up to that message. Keep every exact file path, function name, error, number and every ` +
				`fact the user asked to remember; drop details that no longer matter. At most ~1200 words.\n\n` +
				`Write it as markdown with these headings (omit empty ones):\n${SEGMENT_PROMPT.split("(omit empty ones):\n")[1]}`
			: `[Context maintenance request from the harness, not from the user. Do NOT call tools and do NOT continue the task.]\n` +
			`Part of this conversation will be removed from your context. Summarize ONLY this part: ${from}\n` +
			`up to and including the message that begins with:\n«${endSnip}»\n` +
			`Do not summarize anything before or after that part.\n\nWrite it concisely as markdown with these headings (omit empty ones):\n${SEGMENT_PROMPT.split("(omit empty ones):\n")[1]}`;
		const { stream: _s, stream_options: _so, ...base } = lastPayload.payload;
		const body = { ...base, messages: [...(lastPayload.payload.messages ?? []), { role: "user", content: ask }], max_completion_tokens: Number(env("MAX_OUT") ?? 2000), stream: false }; // keep pi's reasoning_effort: the template puts it right after the system prompt, changing it = cache miss
		// Optional greedy summary (sampling params are not part of the prompt, so the prefix cache still hits). Greedy
		// decoding raises speculative-draft acceptance (DFlash2), which makes the summary faster.
		if (env("SUMMARY_TEMP") !== undefined) (body as any).temperature = Number(env("SUMMARY_TEMP"));
		// Same headers pi used for its own request (auth included); drop transport-specific ones.
		const headers: Record<string, string> = { "Content-Type": "application/json" };
		for (const [k, v] of Object.entries(lastHeaders)) if (v != null && !/^(content-length|host|accept-encoding|connection)$/i.test(k)) headers[k] = String(v);
		if (!Object.keys(headers).some((k) => k.toLowerCase() === "authorization")) {
			const auth = (await ctx.modelRegistry?.getProviderAuth?.(ctx.model.provider)) ?? {};
			if (auth.apiKey) headers.Authorization = `Bearer ${auth.apiKey}`;
		}
		const t0 = Date.now();
		const r = await fetch(`${String(ctx.model.baseUrl).replace(/\/$/, "")}/chat/completions`, { method: "POST", headers, body: JSON.stringify(body), signal: deadline(signal) });
		if (!r.ok) throw new Error(`cached segment HTTP ${r.status}`);
		const d: any = await r.json();
		const msg = d?.choices?.[0]?.message ?? {};
		const text = String(msg.content ?? "").replace(/<think>[\s\S]*?<\/think>/g, "").trim();
		dbg("cached segment", { ms: Date.now() - t0, prompt: d?.usage?.prompt_tokens, cached: d?.usage?.prompt_tokens_details?.cached_tokens, out: d?.usage?.completion_tokens, toolCalls: !!msg.tool_calls?.length, chars: text.length });
		if (msg.tool_calls?.length || text.length < 40) return null;
		return { text, covered: end + 1 };
	}

	async function requestHeaders(ctx: any) {
		const headers: Record<string, string> = { "Content-Type": "application/json" };
		for (const [k, v] of Object.entries(lastHeaders)) if (v != null && !/^(content-length|host|accept-encoding|connection)$/i.test(k)) headers[k] = String(v);
		if (!Object.keys(headers).some((k) => k.toLowerCase() === "authorization")) {
			const auth = (await ctx.modelRegistry?.getProviderAuth?.(ctx.model.provider)) ?? {};
			if (auth.apiKey) headers.Authorization = `Bearer ${auth.apiKey}`;
		}
		return headers;
	}

	function buildSummary(previousSummary: string | undefined, segments: string[], readFiles: string[], modifiedFiles: string[]) {
		const body = segments.map((s, i) => `## Session segment ${i + 1}\n\n${s}`).join("\n\n");
		let summary = previousSummary ? `${previousSummary}\n\n---\n\n${body}` : body;
		const sections: string[] = [];
		if (readFiles.length) sections.push(`<read-files>\n${readFiles.join("\n")}\n</read-files>`);
		if (modifiedFiles.length) sections.push(`<modified-files>\n${modifiedFiles.join("\n")}\n</modified-files>`);
		if (sections.length) summary += `\n\n${sections.join("\n\n")}`;
		return summary;
	}

	// read/modified files from tool calls in `msgs`, merged with the previous compaction's lists (like pi does).
	function fileLists(ctx: any, msgs: Msg[]) {
		const read = new Set<string>();
		const modified = new Set<string>();
		const branch: any[] = ctx.sessionManager?.getBranch?.() ?? [];
		for (let i = branch.length - 1; i >= 0; i--) if (branch[i]?.type === "compaction") {
			for (const f of branch[i].details?.readFiles ?? []) read.add(f);
			for (const f of branch[i].details?.modifiedFiles ?? []) modified.add(f);
			break;
		}
		for (const m of msgs) {
			if (m?.role !== "assistant" || !Array.isArray(m.content)) continue;
			for (const c of m.content) {
				if (c?.type !== "toolCall") continue;
				const path = c.arguments?.path ?? c.arguments?.file_path;
				if (typeof path !== "string") continue;
				if (c.name === "read") read.add(path);
				else if (c.name === "write" || c.name === "edit") modified.add(path);
			}
		}
		return { readFiles: [...read].filter((f) => !modified.has(f)).sort(), modifiedFiles: [...modified].sort() };
	}

	// Index in the provider payload where session message `m` starts.
	function payloadIndex(payload: any, m: Msg): number {
		const pm: any[] = payload?.messages ?? [];
		if (m?.role === "assistant") {
			const ids = (m.content ?? []).filter((c: any) => c?.type === "toolCall").map((c: any) => c.id);
			if (ids.length) return pm.findIndex((x) => x.role === "assistant" && (x.tool_calls ?? []).some((tc: any) => tc.id === ids[0]));
		}
		const text = msgText(m);
		if (!text) return -1;
		return pm.findIndex((x) => x.role === (m.role === "assistant" ? "assistant" : "user") && msgText(x) === text);
	}

	async function postJson(ctx: any, body: any, signal?: AbortSignal) {
		const r = await fetch(`${String(ctx.model.baseUrl).replace(/\/$/, "")}/chat/completions`, { method: "POST", headers: await requestHeaders(ctx), body: JSON.stringify(body), signal: deadline(signal) });
		if (!r.ok) throw new Error(`HTTP ${r.status}`);
		return (await r.json()) as any;
	}

	// Freeze the cut at the first uncovered item, build the final summary and warm the post-compaction request.
	async function prepare(ctx: any, items: { id: string; msg: Msg }[], signal: AbortSignal) {
		const myGen = gen;
		const prepT0 = Date.now();
		calibrate(ctx, items);
		// Final segment: cover what accumulated since the last segment, so the kept tail is ~KEEP_TAIL again. If the
		// summary would get too big, this call writes one condensed summary that replaces the earlier one.
		{
			const c0 = state.coveredEntryIds.length;
			const tc = tailCut(items);
			const todo = items.slice(c0, tc);
			const todoTokens = todo.reduce((s, x) => s + msgTokens(x.msg), 0);
			const merge = summaryTokens() + 600 > MERGE_FRACTION * piThreshold(ctx);
			if (todo.length && (todoTokens >= FINAL_MIN_SEGMENT || merge)) {
				const seg = await cachedSegment(ctx, todo, items[tc], signal, merge).catch((e) => { if (!signal.aborted) failed("final segment", e); return null; });
				if (signal.aborted || gen !== myGen) return;
				if (seg) {
					if (merge) { state.mergedBase = seg.text; state.segments = []; }
					else state.segments.push(seg.text);
					for (const c of todo.slice(0, seg.covered)) state.coveredEntryIds.push(c.id);
					state.lastCovered = todo[seg.covered - 1].msg;
					dbg("final segment", { merge, tokenScale: Number(tokenScale.toFixed(2)), chars: seg.text.length, covered: seg.covered, summaryTokens: summaryTokens() });
				}
			}
		}
		const covered = state.coveredEntryIds.length;
		const cut = items[covered];
		if (!cut || cut.msg.role === "toolResult" || !lastPayload) return;
		const k = payloadIndex(lastPayload.payload, cut.msg);
		if (k < 1) { dbg("prepare: cut not in last request yet, retry next turn", { role: cut.msg.role }); return; }
		preparing = true;
		const { readFiles, modifiedFiles } = fileLists(ctx, items.slice(0, covered).map((x) => x.msg));
		const summary = state.mergedBase !== undefined
			? buildSummary(undefined, [state.mergedBase, ...state.segments], readFiles, modifiedFiles)
			: buildSummary(state.baseSummary, state.segments, readFiles, modifiedFiles);
		const pm = lastPayload.payload.messages;
		const warm = [pm[0], { role: "user", content: [{ type: "text", text: SUMMARY_PREFIX + summary + SUMMARY_SUFFIX }] }, ...pm.slice(k)];
		const { stream: _s, stream_options: _so, ...base } = lastPayload.payload;
		const t0 = Date.now();
		const d = await postJson(ctx, { ...base, messages: warm, max_completion_tokens: 1, stream: false }, signal);
		preparing = false;
		if (signal.aborted || gen !== myGen) return;
		dbg("warmed", { ms: Date.now() - t0, prompt: d?.usage?.prompt_tokens, cached: d?.usage?.prompt_tokens_details?.cached_tokens, keptFromPayload: pm.length - k });
		prepDurS = 0.5 * prepDurS + 0.5 * ((Date.now() - prepT0) / 1000);
		const key = branchKey(ctx, cut.id);
		if (!key) return;
		// The server's own count of the warmed prompt = the context right after this compaction (before new messages).
		const warmTokens = Number(d?.usage?.prompt_tokens ?? 0);
		prepared = { summary, cutEntryId: cut.id, baseCompactionId: state.baseCompactionId, readFiles, modifiedFiles, warm, segments: state.segments.length, branchKey: key, warmTokens };
		failures = 0;
		try { ctx.ui?.setStatus?.(STATUS, "warm-compact: summary ready + warmed, compacting at next turn boundary"); } catch {}
		// Idle (interactive, user is reading/typing) and close to pi's threshold: compact now, so the next prompt starts on
		// the warm, compacted context. Otherwise hold it for a turn boundary near the threshold.
		applyAtTurnEnd = true;
		if (ctx.isIdle?.() && nearThreshold(ctx)) { dbg("apply now (idle)"); ctx.compact?.({}); }
	}

	function chunkify(items: { id: string; msg: Msg }[], limit: number) {
		const out: { id: string; msg: Msg }[][] = [];
		let cur: { id: string; msg: Msg }[] = [];
		let n = 0;
		for (const it of items) {
			const t = msgTokens(it.msg);
			if (cur.length && n + t > limit) {
				out.push(cur);
				cur = [];
				n = 0;
			}
			cur.push(it);
			n += t;
		}
		if (cur.length) out.push(cur);
		return out;
	}

	// The region pi will summarize next: from the latest compaction's kept boundary (or the start) onward.
	function region(ctx: any) {
		const branch: any[] = ctx.sessionManager?.getBranch?.() ?? [];
		let lastComp = -1;
		for (let i = branch.length - 1; i >= 0; i--) if (branch[i]?.type === "compaction") { lastComp = i; break; }
		let start = 0;
		let baseCompactionId = "";
		let baseSummary: string | undefined;
		if (lastComp >= 0) {
			const c = branch[lastComp];
			baseCompactionId = c.id;
			baseSummary = c.summary;
			const k = branch.findIndex((e) => e?.id === c.firstKeptEntryId);
			start = k >= 0 ? k : lastComp + 1;
		}
		const items: { id: string; msg: Msg }[] = [];
		for (let i = start; i < branch.length; i++) {
			if (branch[i]?.type === "compaction") continue;
			const m = entryToMessage(branch[i]);
			if (m) items.push({ id: branch[i].id, msg: m });
		}
		return { items, baseCompactionId, baseSummary };
	}

	const summaryTokens = () => textTokens(state.mergedBase ?? state.baseSummary) + state.segments.reduce((s, x) => s + textTokens(x), 0);
	const summaryTooBig = (windowSize: number) => summaryTokens() > MAX_SUMMARY_FRACTION * windowSize;
	// first index of the kept tail: the newest KEEP_TAIL_TOKENS stay verbatim
	// Adaptive PREP: start preparing just early enough that summary + warm-up finish right before pi's threshold.
	// growth = recent context growth (tokens/s); prepDurS = measured duration of the last preparation.
	const samples: { t: number; tokens: number }[] = [];
	let prepDurS = Number(env("PREP_SECONDS") ?? 90);
	const ADAPTIVE = env("ADAPTIVE") !== "0";
	function prepPoint(thr: number, tokens: number) {
		const now = Date.now() / 1000;
		samples.push({ t: now, tokens });
		while (samples.length > 2 && now - samples[0].t > 120) samples.shift();
		if (!ADAPTIVE || samples.length < 3) return PREP_FRACTION * thr;
		const a = samples[0], b = samples[samples.length - 1];
		const rate = b.t > a.t && b.tokens > a.tokens ? (b.tokens - a.tokens) / (b.t - a.t) : 0;
		const lead = rate * prepDurS * Number(env("LEAD") ?? 1.0); // tokens arriving while we prepare
		return Math.min(0.9 * thr, Math.max(0.5 * thr, thr - lead));
	}
	let tokenScale = 1; // real tokens / pi's estimate, calibrated from the server's usage
	function calibrate(ctx: any, items: { id: string; msg: Msg }[]) {
		const real = ctx.getContextUsage?.()?.tokens ?? 0;
		const est = items.reduce((s, x) => s + msgTokens(x.msg), 0) + textTokens(state.baseSummary) + 2500;
		if (real > 4000 && est > 4000) tokenScale = Math.min(3, Math.max(0.8, real / est));
	}
	function tailCut(items: { id: string; msg: Msg }[]) {
		let tail = 0;
		for (let i = items.length - 1; i >= 0; i--) {
			tail += msgTokens(items[i].msg) * tokenScale;
			if (tail >= KEEP_TAIL_TOKENS) return i;
		}
		return 0;
	}

	async function advance(ctx: any) {
		const myGen = gen;
		const stale = () => gen !== myGen;
		const usage = ctx.getContextUsage?.();
		const windowSize = ctx.model?.contextWindow ?? 0;
		const thr = piThreshold(ctx);
		dbg("advance", { tokens: usage?.tokens, windowSize, threshold: thr, start: START_FRACTION * thr, prep: PREP_FRACTION * thr });
		const single = CACHED && env("PROGRESSIVE") !== "1" && lastPayload?.provider === ctx.model?.provider;
		const prepAt = usage?.tokens ? prepPoint(thr, usage.tokens) : PREP_FRACTION * thr;
		if (!usage?.tokens || windowSize < MIN_WINDOW || usage.tokens < (single ? prepAt : START_FRACTION * thr)) return;

		const { items, baseCompactionId, baseSummary } = region(ctx);
		if (!items.length) return;
		if (state.baseCompactionId !== baseCompactionId || (state.firstEntryId && state.firstEntryId !== items[0].id)) reset();
		state.baseCompactionId = baseCompactionId;
		state.baseSummary = baseSummary;
		state.firstEntryId = items[0].id;

		let tail = 0;
		let cut = 0;
		for (let i = items.length - 1; i >= 0; i--) {
			tail += msgTokens(items[i].msg);
			if (tail >= KEEP_TAIL_TOKENS) { cut = i; break; }
		}
		const covered = state.coveredEntryIds.length;
		for (let i = 0; i < covered; i++) if (items[i]?.id !== state.coveredEntryIds[i]) { reset(); return; }
		const todo = items.slice(covered, cut);
		dbg("region", { items: items.length, covered, cut, todo: todo.length, prepared: !!prepared });
		if (prepared) return; // frozen: waiting for the compaction to be applied
		if (!todo.length) {
			if (PREP_FRACTION > 0 && usage.tokens >= PREP_FRACTION * thr && (state.segments.length || state.mergedBase !== undefined) && lastPayload) {
				abort = new AbortController();
				await prepare(ctx, items, abort.signal);
			}
			return;
		}

		const b = await pickBackend(ctx);
		dbg("backend", b ? b.provider : null);
		if (!b) return;
		abort = new AbortController();
		const signal = abort.signal;
		if (CACHED && b.provider === ctx.model?.provider && lastPayload && env("PROGRESSIVE") !== "1") {
			// With the prompt cache, a summary call costs what it WRITES, not what it covers: skip progressive
			// segments and write one summary at PREP (prepare's final segment covers everything up to the tail).
			if (usage.tokens >= prepAt && !prepared) { dbg("prep trigger", { tokens: usage.tokens, prepAt: Math.round(prepAt), thr, prepDurS: Math.round(prepDurS) }); await prepare(ctx, items, signal); }
			return;
		}
		if (CACHED && b.provider === ctx.model?.provider && lastPayload) {
			const todoTokens = todo.reduce((s, x) => s + msgTokens(x.msg), 0);
			if (todoTokens < CACHED_MIN_SEGMENT) {
				// too small to be worth a call; past PREP with coverage: prepare with what we have
				if (PREP_FRACTION > 0 && usage.tokens >= PREP_FRACTION * thr && !prepared && state.segments.length) await prepare(ctx, items, signal);
				return;
			}
			try {
				const seg = await cachedSegment(ctx, todo, items[cut], signal);
				if (signal.aborted || stale()) return;
				if (seg) {
					state.segments.push(seg.text);
					for (const c of todo.slice(0, seg.covered)) state.coveredEntryIds.push(c.id);
					state.lastCovered = todo[seg.covered - 1].msg;
					dbg("segment done", { n: state.segments.length, chars: seg.text.length, via: "cache" });
					try { ctx.ui?.setStatus?.(STATUS, `warm-compact: ${state.segments.length} segment(s) ready (cached)`); } catch {}
					if (PREP_FRACTION > 0 && usage.tokens >= PREP_FRACTION * thr && !prepared) await prepare(ctx, items, signal);
					return;
				}
			} catch (e) {
				if (signal.aborted) return;
				dbg("cached segment failed", e instanceof Error ? e.message : String(e));
			}
		}
		for (const chunk of chunkify(todo, b.chunk)) {
			if (signal.aborted) return;
			const earlier = [state.baseSummary ?? "", ...state.segments].join("\n\n");
			const seg = await summarizeSegment(ctx, b, chunk.map((c) => c.msg), earlier, signal);
			if (signal.aborted || stale()) return;
			state.segments.push(seg);
			dbg("segment done", { n: state.segments.length, chars: seg.length });
			for (const c of chunk) state.coveredEntryIds.push(c.id);
			state.lastCovered = chunk[chunk.length - 1].msg;
			try { ctx.ui?.setStatus?.(STATUS, `warm-compact: ${state.segments.length} segment(s) ready (${b.provider})`); } catch {}
		}
	}

	const kick = (ctx: any) => {
		if (off() || running || failures >= MAX_FAILURES) return;
		const myGen = gen;
		jobEnd = Date.now() + 2 * REQUEST_TIMEOUT_MS;
		const timer = setTimeout(() => { if (gen === myGen) abort?.abort(); }, 2 * REQUEST_TIMEOUT_MS);
		running = advance(ctx)
			.catch((e) => {
				dbg("advance error", e instanceof Error ? e.stack ?? e.message : String(e));
				if (gen === myGen) failed("background job", e);
			})
			.finally(() => { clearTimeout(timer); running = null; preparing = false; });
	};

	function nearThreshold(ctx: any) {
		const u = ctx.getContextUsage?.()?.tokens ?? 0;
		return u >= piThreshold(ctx) * (1 - APPLY_MARGIN);
	}
	let versionChecked = false;
	pi.on("session_start", async (_e: any, ctx: any) => {
		reset("session start");
		failures = 0;
		if (versionChecked) return;
		versionChecked = true;
		const v = piVersion();
		if (v && !TESTED_PI.test(v)) {
			dbg("untested pi version", v);
			try { ctx.ui?.notify?.(`warm-compact was tested with pi 1.7.x, this is pi ${v}. If compaction misbehaves: /warm-compact off`, "warning"); } catch {}
		}
	});
	pi.on("session_shutdown", async () => { reset("shutdown"); lastPayload = null; expectWarm = null; });
	// Anything that changes the cached request or the branch invalidates prepared work. A different model or thinking
	// level also changes the prompt (reasoning_effort sits near the top of the template), so the captured request is
	// no longer the server's cached prefix.
	pi.on("model_select", async () => { reset("model changed"); lastPayload = null; });
	pi.on("thinking_level_select", async () => { reset("thinking level changed"); lastPayload = null; });
	for (const ev of ["session_before_switch", "session_before_fork", "session_before_tree"]) pi.on(ev, async () => { reset(ev); });
	pi.on("session_compact_failed", async () => { reset("compaction failed"); expectWarm = null; });

	pi.registerCommand?.("warm-compact", {
		description: "warm-compact: status | on | off | reset",
		getArgumentCompletions: (prefix: string) =>
			["status", "on", "off", "reset"].filter((x) => x.startsWith(prefix.trim())).map((x) => ({ value: x, label: x })),
		handler: async (args: string, ctx: any) => {
			const cmd = args.trim() || "status";
			if (cmd === "off") { disabled = true; reset("turned off"); }
			else if (cmd === "on") { disabled = false; failures = 0; }
			else if (cmd === "reset") { reset("reset by user"); failures = 0; }
			const thr = piThreshold(ctx);
			const used = ctx.getContextUsage?.()?.tokens ?? 0;
			const st = off() ? "off" : failures >= MAX_FAILURES ? `paused after ${failures} failures (/warm-compact on)` : running ? "working in the background" : prepared ? "summary ready + warmed" : "idle";
			try {
				ctx.ui?.notify?.(`warm-compact: ${st}. Context ${used} of pi's threshold ${thr} tokens` +
					(prepared ? `, prepared compaction keeps ${prepared.warmTokens || "?"} tokens` : "") + ".", "info");
			} catch {}
		},
	});
	pi.on("turn_end", async (e: any, ctx: any) => {
		// Apply a prepared compaction as a turn_end draft entry: pi appends it at this boundary WITHOUT aborting the
		// run (ctx.compact() would abort it). No session_before_compact / compaction_end fires for drafts.
		// Hold the prepared summary until we are close to pi's own threshold, so we compact exactly as often as pi
		// would (applying earlier = extra compactions). If pi's threshold fires first, session_before_compact uses
		// the prepared summary instantly. The warm-up stays valid: later requests only append to it.
		if (applyAtTurnEnd && prepared && nearThreshold(ctx) && canApply(ctx, prepared)) {
			const p = prepared;
			applyAtTurnEnd = false;
			dbg("apply at turn end (draft)", { cut: p.cutEntryId, segments: p.segments });
			prepared = null;
			reset("applied");
			expectWarm = p.warm;
			try { ctx.ui?.setStatus?.(STATUS, undefined); } catch {}
			return {
				entries: [...(e?.entries ?? []), {
					type: "compaction",
					summary: p.summary,
					firstKeptEntryId: p.cutEntryId,
					details: { readFiles: p.readFiles, modifiedFiles: p.modifiedFiles, warmCompact: { mode: "prepared", aheadSegments: p.segments, lateMessages: 0 } },
				}],
			};
		}
		kick(ctx);
	});
	pi.on("message_end", async (e: any) => {
		if (postCompactT0 && e?.message?.role === "assistant") {
			const u = e.message.usage ?? {};
			dbg("first turn after compaction", { ms: Date.now() - postCompactT0, input: u.input, cacheRead: u.cacheRead, output: u.output });
			postCompactT0 = 0;
		}
	});
	pi.on("agent_settled", async (_e: any, ctx: any) => {
		kick(ctx);
		try {
			if (prepared && applyAtTurnEnd && ctx.isIdle?.() && nearThreshold(ctx)) { dbg("apply now (idle, settled)"); applyAtTurnEnd = false; ctx.compact?.({}); return; }
		} catch {}
		// Point 3: interactive and idle, summary ready, context past APPLY_FRACTION: compact now, not mid-task later.
		try {
			const usage = ctx.getContextUsage?.();
			const w = ctx.model?.contextWindow ?? 0;
			if (APPLY_FRACTION > 0 && ctx.hasUI && ctx.isIdle?.() && state.segments.length && usage?.tokens >= APPLY_FRACTION * w) {
				dbg("early apply", { tokens: usage.tokens });
				ctx.compact?.({});
			}
		} catch {}
	});
	pi.on("before_provider_headers", (e: any, ctx: any) => {
		if (ctx?.model?.api === "openai-completions" && e?.headers) lastHeaders = { ...e.headers };
	});
	pi.on("before_provider_request", (e: any, ctx: any) => {
		if (ctx?.model?.api === "openai-completions" && Array.isArray(e?.payload?.messages)) {
			lastPayload = { provider: ctx.model.provider, payload: e.payload };
			if (expectWarm) {
				const pm = e.payload.messages;
				let same = 0;
				while (same < expectWarm.length && same < pm.length && JSON.stringify(pm[same]) === JSON.stringify(expectWarm[same])) same++;
				dbg("warm check", { warmMsgs: expectWarm.length, matching: same, full: same === expectWarm.length,
					diffWarm: same < expectWarm.length ? JSON.stringify(expectWarm[same]).slice(0, 300) : undefined,
					diffReal: same < expectWarm.length ? JSON.stringify(pm[same] ?? null).slice(0, 300) : undefined });
				expectWarm = null;
				postCompactT0 = Date.now();
			}
		}
	});

	pi.on("session_before_compact", async (event: any, ctx: any) => {
		if (off()) return;
		const { preparation, signal } = event;
		if (running) {
			const t0 = Date.now();
			let timer: ReturnType<typeof setTimeout> | undefined;
			const wait = Math.max(0, Math.min(150_000, jobEnd - Date.now()));
			await Promise.race([running, new Promise((r) => { timer = setTimeout(r, wait); })]);
			if (timer) clearTimeout(timer); // a pending timer would keep pi alive after the session ends
			dbg("waited for background work", { ms: Date.now() - t0, prepared: !!prepared });
		}
		dbg("before_compact", { segments: state.segments.length, hasLast: !!state.lastCovered, toSummarize: preparation?.messagesToSummarize?.length, prefix: preparation?.turnPrefixMessages?.length, split: preparation?.isSplitTurn });
		if (prepared && preparation && (preparation.previousSummary ?? undefined) === (state.baseSummary ?? undefined) &&
			canApply(ctx, prepared)) {
			const p = prepared;
			dbg("prepared compaction", { cut: p.cutEntryId, segments: p.segments });
			prepared = null;
			reset("applied");
			expectWarm = p.warm;
			return {
				compaction: {
					summary: p.summary,
					firstKeptEntryId: p.cutEntryId,
					tokensBefore: preparation.tokensBefore,
					details: { readFiles: p.readFiles, modifiedFiles: p.modifiedFiles, warmCompact: { mode: "prepared", aheadSegments: p.segments, lateMessages: 0 } },
				},
			};
		}
		if (!preparation || !state.segments.length || !state.lastCovered || state.mergedBase !== undefined) return;
		const { messagesToSummarize, turnPrefixMessages, isSplitTurn, firstKeptEntryId, tokensBefore, previousSummary, fileOps } = preparation;
		const windowSize = ctx.model?.contextWindow ?? 0;
		void windowSize;
		if ((previousSummary ?? undefined) !== (state.baseSummary ?? undefined)) { reset(); return; }
		if (summaryTooBig(windowSize)) { reset(); return; } // full compaction, new epoch
		// pi summarizes messagesToSummarize and, when it cuts inside one long turn, turnPrefixMessages too: treat both
		// as one continuous span (an autonomous session is often a single turn).
		const all: Msg[] = [...((messagesToSummarize as Msg[]) ?? []), ...(isSplitTurn ? ((turnPrefixMessages as Msg[]) ?? []) : [])];
		const idx = all.findIndex((m) => sameMessage(m, state.lastCovered));
		dbg("align idx", { idx, all: all.length, split: !!isSplitTurn });
		if (idx < 0) return;
		const remaining = all.slice(idx + 1);
		try { ctx.ui?.notify?.(`Pre-compaction: ${state.segments.length} segment(s) ready, ${remaining.length} late message(s) left`, "info"); } catch {}

		const b = await pickBackend(ctx);
		if (!b) return;
		try {
			const segments = [...state.segments];
			const earlier = () => [previousSummary ?? "", ...segments].join("\n\n");
			for (const chunk of chunkify(remaining.map((m) => ({ id: "", msg: m })), b.chunk)) {
				segments.push(await summarizeSegment(ctx, b, chunk.map((c) => c.msg), earlier(), signal));
			}
			// Append-only: the previous summary stays byte-identical at the start, so the prompt prefix stays cacheable.
			const body = segments.map((s, i) => `## Session segment ${i + 1}\n\n${s}`).join("\n\n");
			let summary = previousSummary ? `${previousSummary}\n\n---\n\n${body}` : body;
			const read = new Set<string>(fileOps?.read ?? []);
			const modified = new Set<string>([...(fileOps?.edited ?? []), ...(fileOps?.written ?? [])]);
			const readFiles = [...read].filter((f) => !modified.has(f)).sort();
			const modifiedFiles = [...modified].sort();
			const sections: string[] = [];
			if (readFiles.length) sections.push(`<read-files>\n${readFiles.join("\n")}\n</read-files>`);
			if (modifiedFiles.length) sections.push(`<modified-files>\n${modifiedFiles.join("\n")}\n</modified-files>`);
			if (sections.length) summary += `\n\n${sections.join("\n\n")}`;
			const ahead = state.segments.length;
			reset();
			return {
				compaction: {
					summary,
					firstKeptEntryId,
					tokensBefore,
					details: { readFiles, modifiedFiles, warmCompact: { backend: b.provider, aheadSegments: ahead, lateMessages: remaining.length } },
				},
			};
		} catch (err) {
			dbg("compact error", err instanceof Error ? err.stack ?? err.message : String(err));
			try { ctx.ui?.notify?.(`Pre-compaction failed (${err instanceof Error ? err.message : String(err)}), using normal compaction`, "warning"); } catch {}
			return;
		}
	});
}
