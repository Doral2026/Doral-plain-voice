# Doral-plain-voice

[中文](./README.md) | English

A universal, zero-dependency Agent Skill for natural Chinese and English writing. Designed to remove mechanical AI-writing patterns without flattening the author's voice, relying on rigid banned-word lists, or inventing facts.

> **🧩 Compatible clients**: This skill follows the universal Agent Skills spec and works in **Trae CN, Qoder, WorkBuddy, Claude Code, Codex, Cursor** — any agent client that supports Skills. Load the `skills/<dir>/` folder (or `SKILL.md` + `references/` + `scripts/`) into your client's skills directory.

## Why Doral-plain-voice

Most "humanizer" prompts fail in two ways:
1. **Static word blacklists miss deeper patterns**: A draft can avoid every cliché buzzword and still read robotic due to dense binary contrasts, formulaic paragraph bridges, and forced philosophical wrap-ups.
2. **Aggressive rewriting ruins good prose**: Dumping dozens of style rules into a single rewrite pass causes models to chop smooth sentences, strip concrete details, or fabricate personal anecdotes.

`Doral-plain-voice` combines a **Four-Dimension Naturalness Model**, **Genre Exemptions**, **Five Over-Editing Safeguards**, and a **Python Standard-Library Audit Script**.

## Three Modes

| Mode | Example Trigger | Behavior |
| :--- | :--- | :--- |
| **Direct Edit (Default)** | "Humanize this draft" / "Make this sound natural" | Audits objective signals, applies minimal targeted edits, re-audits, and returns the revised text + before/after delta |
| **Audit Only** | "Check if this sounds like AI, don't rewrite yet" | Outputs an ordered, quote-backed diagnostic report tagged by severity (`High Signal` / `Watch` / `Genre-Exempt`) |
| **Guided Co-Edit** | "Coach me to rewrite this in my own voice" | Asks one focused open question per high-priority passage to uncover real intent before revising |

## Installation

### Option 1: Via `skills` CLI (Recommended)

After pushing to GitHub, replace `<your-username>`:

```bash
npx skills add <your-username>/Doral-plain-voice
```

### Option 2: Manual Installation

```bash
git clone https://github.com/<your-username>/Doral-plain-voice.git
cp -R Doral-plain-voice/skills/doral-plain-voice ~/.claude/skills/doral-plain-voice
```

## Bundled Audit Script (Zero Dependencies)

`skills/doral-plain-voice/scripts/text_audit.py` uses only the Python 3 standard library, automatically ignores fenced Markdown code blocks, and supports both Chinese and English sentence cadence.

```bash
# Audit a single file (add --json for machine-readable output)
python3 skills/doral-plain-voice/scripts/text_audit.py draft.md

# Compare before and after edits
python3 skills/doral-plain-voice/scripts/text_audit.py --compare before.md after.md
```

## Repository Layout

```text
Doral-plain-voice/
├── README.md
├── README.en.md
├── LICENSE
├── .gitignore
└── skills/
    └── doral-plain-voice/
        ├── SKILL.md
        ├── references/
        │   └── signal_guide.md
        └── scripts/
            └── text_audit.py
```

## License

Released under the [MIT License](./LICENSE).

## 🧰 More handy tools (by Doral)

| Repo | What it does |
|---|---|
| [Doral-pdf-to-pptx](https://github.com/Doral2026/Doral-pdf-to-pptx) | Turn NotebookLM-style AI slide PDFs into fully editable PPTX |
| [Doral-slides](https://github.com/Doral2026/Doral-slides) | One prompt → fully editable .pptx deck (python-pptx) |
| [Doral-plain-voice](https://github.com/Doral2026/Doral-plain-voice) | Strip AI tone, rewrite like a human (Chinese & English) |
| [Doral-art-poster](https://github.com/Doral2026/Doral-art-poster) | 22 tested art-poster prompt styles, auto-routed |
| [cailun-skill](https://github.com/Doral2026/cailun-skill) | Distill course videos into searchable notes & docs |
| [paoding-skill](https://github.com/Doral2026/paoding-skill) | Distill messy folders & docs into SOP skills |
| [Doral-Addictive-Storytelling](https://github.com/Doral2026/Doral-Addictive-Storytelling) | Audit & rewrite short-video scripts |
| [Doral-ai-daily-gzh](https://github.com/Doral2026/Doral-ai-daily-gzh) | AI news → WeChat article, automated pipeline |
| [Doral-colab-model-suite](https://github.com/Doral2026/Doral-colab-model-suite) | WAV2LIP & IndexTTS suites on Google Colab |

> 全套索引见 [doral.asia](https://doral.asia) · 官网首页 [github.com/Doral2026](https://github.com/Doral2026)

## About the Author

**Doral (`多乐Doral`)** — builds practical AI agent workbenches, RAG knowledge bases, business ledgers and reusable Agent Skills for office teams and business owners.

- GitHub: [https://github.com/Doral2026](https://github.com/Doral2026)
- WeChat: `DORAL2026`

---

<!-- Crafted by Doral (多乐) · github.com/Doral2026 · 搬运请保留本署名与 LICENSE / Keep this attribution and the LICENSE when mirroring. -->
<p align="right"><sub>Crafted with ♥ by <a href="https://github.com/Doral2026">Doral</a></sub></p>
