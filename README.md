# Doral-plain-voice

**An Agent Skill that removes AI tone and rewrites text like a human — detect, fix, co-write (Chinese & English).**

中文 | [English](./README.en.md)

一个通用、零外部依赖的中英文**去 AI 味与自然写作 Agent Skill**。不绑定特定垂直场景，也不靠死板禁用词表，支持**开箱直改、纯体检诊断、追问共创**三种模式，并内置 Python 静态信号检测与前后复测脚本。

> **🧩 适用客户端**：本 Skill 遵循通用 Agent Skills 规范，**Trae CN · Qoder · WorkBuddy · Claude Code · Codex · Cursor** 等任意支持 Skills 的 Agent 客户端均可使用——将本仓库 `skills/<技能目录>/`（或根目录的 `SKILL.md` + `references/` + `scripts/`）装入对应客户端的技能目录即可，安装路径细节见各客户端文档。

## 为什么做这个 Skill

常见的去 AI 味 Prompt 通常有两个毛病：
1. **黑名单词表管不住深层机械感**：就算全文删光了“赋能”“闭环”，密集的“不是 A，而是 B”、段段顺滑的承接词、强行升维的总结，依然一眼就能看出是机器写的。
2. **规则一多就容易改过头**：把一堆风格要求直接喂给模型一键改稿，模型往往会把原本顺畅的句子硬拆碎、删掉必要细节，甚至编造并不存在的“个人经历”来装作像人。

`Doral-plain-voice` 把问题拆成**四维文本自然度模型**，并用**五条防过度改写护栏**管住模型的手。

## 核心能力：三种工作模式

| 模式 | 触发方式示例 | 行为说明 |
| :--- | :--- | :--- |
| **直改模式（默认）** | “帮我把这段去一下 AI 味”“改自然点” | 先扫描客观文本信号，按最小改动原则直接改写，复测后输出成稿与改动对比 |
| **纯体检模式** | “帮我看看有没有 AI 味，先别改” | 按原文顺序逐处摘录命中句，说明问题与信号强弱（强信号 / 需留意 / 体裁豁免），不动原稿 |
| **共创追问模式** | “引导我自己改”“帮我找到自己的写法” | 针对高优先级套路，每次只问 1 个直击写作意图的开放问题，等你回答后再改写 |

## 四维检测框架与五条护栏

**四维文本自然度模型**：
- **表达摩擦与真实感**：清理提前堵反驳、强行哲学升维、模板化温暖收尾、含糊动作填充词，严禁编造材料之外的事实或第一人称经历。
- **句法与节奏**：打散高密度“不是 A 而是 B”、拆分过长前置定语、允许准确词语自然重复（不刻意轮换近义词）、消除翻译腔与密集排比。
- **结构与密度**：避免把短文切碎成整齐小节、去掉冒号式“结论预告”与“副标题金句感”，让段落可以自然跳转。
- **体裁豁免与防误伤**：区分长文、口播/短视频脚本、社媒短帖、技术/正式文档与日常聊天五类体裁，不把正常修辞一刀切。

**五条防过度改写护栏**：
1. **最小改动**：只动真正触发问题的局部，不重写原本自然的句子。
2. **信息守恒**：保留全部原始事实与限定条件，不为了“干练”乱删细节，也不编造细节。
3. **不人为制造参差**：不为了拉高句长方差而把顺畅句子硬拆碎。
4. **保留宏观结构**：除非明确要求，不擅自打乱原有章节顺序。
5. **说完就收**：最后一点讲完直接结束，不强补总结段。

## 安装

### 方式一：使用 `skills` CLI（推荐）

将仓库上传到你的 GitHub 后，替换 `<your-username>` 即可一键安装到 Claude Code、Codex、Cursor 等兼容 Agent：

```bash
npx skills add <your-username>/Doral-plain-voice
```

### 方式二：手动复制到本地 Skills 目录

```bash
git clone https://github.com/<your-username>/Doral-plain-voice.git
cp -R Doral-plain-voice/skills/doral-plain-voice ~/.claude/skills/doral-plain-voice
# 若使用 Codex，可复制到 ~/.codex/skills/doral-plain-voice
```

## 内置脚本：客观信号扫描与前后复测

脚本位于 `skills/doral-plain-voice/scripts/text_audit.py`，仅使用 Python 3 标准库，无需安装任何第三方包，自动过滤 Markdown 代码块并支持中英文分句。

```bash
# 1. 扫描单篇文稿（支持 --json 输出）
python3 skills/doral-plain-voice/scripts/text_audit.py draft.md

# 2. 对比改写前后变化
python3 skills/doral-plain-voice/scripts/text_audit.py --compare before.md after.md
```

## 目录结构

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

## 开源协议

本项目基于 [MIT License](./LICENSE) 开源，可自由修改、分发与商用。

## 🧰 更多顺手工具（Doral 出品）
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

## 关于作者

**多乐Doral** — 专注为办公人群与企业老板打造顺手的 AI 智能体工作台、RAG 知识库、业务台账与实用 Agent Skills。

- GitHub：[https://github.com/Doral2026](https://github.com/Doral2026)
- 微信：`DORAL2026`

---

<!-- Crafted by Doral (多乐) · github.com/Doral2026 · 搬运请保留本署名与 LICENSE / Keep this attribution and the LICENSE when mirroring. -->
<p align="right"><sub>Crafted with ♥ by <a href="https://github.com/Doral2026">Doral</a></sub></p>