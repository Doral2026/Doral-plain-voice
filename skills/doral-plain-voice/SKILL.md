---
name: doral-plain-voice
description: Universal natural-writing and AI-tone removal skill for Chinese and English text. Use whenever the user asks to remove AI tone, humanize writing, check if text sounds AI-generated, polish drafts to sound natural, or audit writing for robotic patterns (去AI味、润色自然、检测AI腔、改得像人话、自然写作). Supports direct minimal rewriting, diagnostic-only auditing, and guided intent-based co-editing across articles, posts, scripts, docs, and messages.
author: Doral
source: https://github.com/Doral2026/Doral-plain-voice
---

# Doral-plain-voice

> ⚙️ Client-agnostic: works in Trae CN / Qoder / WorkBuddy / Claude Code / Codex / Cursor — any client supporting the Agent Skills spec.

Make Chinese or English writing read as clear, direct, and genuinely human without flattening the author's voice or inventing facts.

## When to Use

- The user asks to remove AI tone, humanize a draft, or make text sound natural.
- The user wants an audit or diagnosis of whether a piece of text feels machine-written.
- The user wants guided coaching to replace formulaic passages with their own expression.
- The user is drafting or revising articles, docs, product copy, scripts, social posts, or chat messages and wants to prevent robotic habits.

## Modes and Default Behavior

Choose the mode from the user's request. If unspecified, use **Direct Edit** so the skill works immediately out of the box.

1. **Direct Edit (Default)** - Triggered by requests like "去AI味", "改自然点", "润色一下", or "humanize this". Run the audit script when available, perform minimal targeted edits, re-audit to verify improvement, and deliver the revised text plus a brief before/after delta.
2. **Audit Only** - Triggered by requests like "帮我看看有没有AI味", "先检测别改", or "check for AI patterns". Output a sequential, quote-backed diagnostic report without rewriting. End by offering either Direct Edit or Guided Co-Edit.
3. **Guided Co-Edit** - Triggered by requests like "引导我自己改" or "帮我找到自己的写法". Do not rewrite directly. For the highest-priority flagged passages, ask one concise open question at a time to uncover what the user actually meant to say, then revise only after the user answers.

## Workflow

### Step 1: Identify Genre and Grounding Boundary

Before touching a single word, determine the text's genre (long-form essay, spoken/video script, short social post, technical/formal doc, or casual message). Genre exemptions live in `references/signal_guide.md`.

Lock the **fact boundary**: every claim, number, example, and first-person experience in the output must come strictly from the user's source text or stated context. Never fabricate anecdotes, emotions, or data to make text feel "human".

### Step 2: Run Quantitative Signal Audit

When working with a file or text longer than ~200 characters (or ~80 English words), run the bundled zero-dependency Python analyzer to capture objective baseline metrics:

```bash
python3 scripts/text_audit.py <input_file> --json
```

For short chat messages or inline snippets, you may skip the script and inspect directly. Treat script counts as **review prompts, not automatic edit orders** - a high count only signals where to read closely.

### Step 3: Evaluate Across Four Original Dimensions

Read `references/signal_guide.md` for detailed patterns and genre exemptions. Check the text across four layers:

1. **Voice and Friction** - Flag over-polished perfection: preemptively refuting imaginary objections, inflating minor points into grand philosophy, forcing inspirational endings, or using vague action fillers where concrete verbs belong.
2. **Syntax and Rhythm** - Flag mechanical sentence habits: dense binary contrasts ("不是A，而是B" / "not X, but Y"), stacked pre-nominal modifiers, unnatural synonym cycling (avoiding repeating an accurate term), heavy parallel enumerations, and translationese.
3. **Structure and Pacing** - Flag template geometry: slicing prose into overly uniform mini-sections, colon-announced conclusions ("核心是："), overly clicky subtitle-style headings, and overly smooth bridge openers on every paragraph.
4. **Genre and Model Fingerprint Check** - Apply genre exemptions before flagging. Notice that punctuation habits (such as heavy em-dashes vs. heavy semicolons) vary by model and author; only trim them when they actually hurt readability.

### Step 4: Execute According to Mode

- **In Audit Only mode**: List findings in the exact order they appear in the text (not grouped by category). For each hit, quote the exact passage, explain the concrete issue in 1-2 plain sentences, and tag severity (`High Signal` / `Watch` / `Genre-Exempt`). If the text is already clean, say so directly without inventing flaws.
- **In Guided Co-Edit mode**: Pick the top 1-3 `High Signal` hits. Ask one open question per hit targeting the author's real intent (never use binary leading questions or robotic phrasing in your own questions). Wait for the user's reply before rewriting.
- **In Direct Edit mode**: Rewrite under the Five Safeguards below, then re-run `scripts/text_audit.py --compare <before_file> <after_file>` (when files are used) to confirm reduced mechanical signals without structural damage.

## Five Safeguards Against Over-Editing

1. **Minimal Touch** - Edit only the specific phrase or clause that triggers a genuine issue. Leave clear, natural sentences untouched.
2. **Information Conservation** - Preserve all original facts, nuances, and qualifiers. Do not delete concrete details to sound "punchy", and do not invent details to sound "vivid".
3. **No Artificial Rhythm** - Never chop smooth sentences into staccato fragments or forcibly vary sentence length just to chase a variance metric.
4. **Preserve Macro Structure** - Keep the author's section order and paragraph logic unless the user explicitly asks to restructure.
5. **End When Done** - Once the final point is made, stop. Do not tack on a wrap-up summary, moral lesson, or encouraging sign-off.

## Output Format

- **Direct Edit**: Deliver the clean revised text first. Below it, add a compact 3-5 line change summary noting what patterns were cleaned up (and key metric deltas if the script ran).
- **Audit Only**: Deliver the ordered quote-based report, followed by a 1-2 sentence overall read and a brief prompt asking whether to Direct Edit or Guided Co-Edit.
- **Guided Co-Edit**: Briefly name the top issue observed, then ask one focused open question.

## Gotchas

- Never rely on a static banned-word list alone. Modern drafts can avoid every buzzword and still read like a machine because of uniform cadence, pre-emptive hedging, or constant conclusion-signposting.
- Do not strip normal rhetorical devices (such as a single well-placed contrast or a real rhetorical question) when they appear at low density and serve the argument.
- Never replace an accurate repeated noun with three awkward synonyms just to increase vocabulary variety.
- Match the user's language (Chinese in, Chinese out; English in, English out) and keep your own explanations free of the exact AI habits you are auditing.
