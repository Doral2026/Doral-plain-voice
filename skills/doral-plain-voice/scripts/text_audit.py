#!/usr/bin/env python3
"""
Doral-Plain-Voice text_audit.py
Zero-dependency Python 3 script that measures objective writing signals
in Chinese and English drafts to guide minimal, evidence-based editing.
"""

# Copyright (c) 2026 Doral · MIT · github.com/Doral2026/doral-plain-voice
__author__ = "Doral"

import argparse
import json
import re
import statistics
import sys
from pathlib import Path
from typing import Any, Dict, List


CODE_BLOCK_PATTERN = re.compile(r"```[\s\S]*?```")

CONTRAST_PATTERNS = [
    re.compile(r"(?:不是|并非|不只是|不仅是)[^。！？\n]{1,40}(?:而是|而在于|更是)"),
    re.compile(r"\bnot\s+(?:just\s+|only\s+|merely\s+)?[^.!?\n]{2,50},\s*but\b", re.IGNORECASE),
]

COLON_ANNOUNCE_PATTERNS = [
    re.compile(r"(?:核心是|关键是|关键在于|真相是|现实是|本质是|结论是|问题在于|答案是|换句话说)[：:]"),
    re.compile(r"\b(?:the\s+(?:key|truth|reality|answer|takeaway|bottom\s+line)\s+is|in\s+short)\s*:", re.IGNORECASE),
]

BRIDGE_OPENER_PATTERNS = [
    re.compile(r"^\s*(?:在这个[^，。！？\n]{2,12}的时代|这也解释了|从这个角度(?:看|来看|来说)|值得注意的是|不可否认的是|换言之|总而言之|综上所述|与此同时|进一步来说|由此可见)"),
    re.compile(r"^\s*(?:furthermore|moreover|additionally|notably|importantly|in conclusion|ultimately|that said|with that in mind)\b", re.IGNORECASE),
]

ELEVATION_PATTERNS = [
    re.compile(r"(?:归根结底|本质上(?:来说|讲)?|从某种意义上说|真正重要的是|更重要的是|不可忽视的是)"),
    re.compile(r"\b(?:at its core|fundamentally|in essence|ultimately,?\s+it\s+is\s+about)\b", re.IGNORECASE),
]

TRANSLATIONESE_PATTERNS = [
    re.compile(r"(?:作为一个|基于(?:以上|这一|上述)|进行了(?:深入|全面|系统)的|起到了(?:关键|重要)的作用|在某种程度上)"),
]

TITLE_COLON_PATTERN = re.compile(r"^\s*#{1,6}\s+[^\n]{2,40}[：:][^\n]{2,40}$")
HEADING_PATTERN = re.compile(r"^\s*#{1,6}\s+\S+")
LONG_DE_CHAIN_PATTERN = re.compile(r"[^，。！？；：\n]{16,}的[^，。！？；：\n]{1,12}")


def strip_code_blocks(text: str) -> str:
    return CODE_BLOCK_PATTERN.sub("", text)


def split_sentences(prose_text: str) -> List[str]:
    lines = [ln for ln in prose_text.splitlines() if not HEADING_PATTERN.match(ln)]
    body = "\n".join(lines)
    raw = re.split(r"[。！？!?]+|(?<!\d)\.(?=\s|$)|\n{2,}", body)
    return [s.strip() for s in raw if len(s.strip()) >= 4]


def count_cjk(text: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", text))


def count_en_words(text: str) -> int:
    return len(re.findall(r"\b[A-Za-z][A-Za-z'-]*\b", text))


def find_matches(patterns: List[re.Pattern], text: str) -> List[str]:
    hits: List[str] = []
    for pat in patterns:
        for m in pat.finditer(text):
            hits.append(m.group(0).strip())
    return hits


def analyze_text(text: str) -> Dict[str, Any]:
    prose_text = strip_code_blocks(text)
    lines = prose_text.splitlines()
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", prose_text) if p.strip() and not HEADING_PATTERN.match(p.strip())]
    headings = [ln.strip() for ln in lines if HEADING_PATTERN.match(ln)]
    sentences = split_sentences(prose_text)

    cjk_chars = count_cjk(prose_text)
    en_words = count_en_words(prose_text)
    is_zh = cjk_chars >= en_words
    unit_count = cjk_chars if is_zh else max(en_words, 1)
    per_k_factor = 1000.0 / max(unit_count, 1)

    sent_lengths = [
        count_cjk(s) if is_zh else max(count_en_words(s), 1)
        for s in sentences
    ]
    mean_len = round(statistics.mean(sent_lengths), 2) if sent_lengths else 0.0
    cv_len = (
        round(statistics.stdev(sent_lengths) / mean_len, 3)
        if len(sent_lengths) >= 3 and mean_len > 0
        else 0.0
    )

    contrast_hits = find_matches(CONTRAST_PATTERNS, prose_text)
    colon_announce_hits = find_matches(COLON_ANNOUNCE_PATTERNS, prose_text)
    elevation_hits = find_matches(ELEVATION_PATTERNS, prose_text)
    translationese_hits = find_matches(TRANSLATIONESE_PATTERNS, prose_text) if is_zh else []
    bridge_hits = [
        p[:28] for p in paragraphs if any(pat.search(p) for pat in BRIDGE_OPENER_PATTERNS)
    ]
    colon_headings = [h for h in headings if TITLE_COLON_PATTERN.match(h)]
    long_de_hits = LONG_DE_CHAIN_PATTERN.findall(prose_text) if is_zh else []

    em_dash_count = len(re.findall(r"——|--|—", prose_text))
    semicolon_count = len(re.findall(r"[；;]", prose_text))
    enum_comma_count = len(re.findall(r"、", prose_text))

    warnings: List[Dict[str, Any]] = []

    def add_warn(code: str, level: str, message: str, count: int, samples: List[str]) -> None:
        warnings.append({
            "code": code,
            "level": level,
            "count": count,
            "message": message,
            "samples": samples[:5],
        })

    contrast_per_k = round(len(contrast_hits) * per_k_factor, 2)
    if len(contrast_hits) >= 2 and contrast_per_k >= 2.0:
        add_warn(
            "dense_contrast",
            "HIGH",
            "Dense binary contrast templates ('不是A而是B' / 'not X, but Y'). Keep only the strongest one.",
            len(contrast_hits),
            contrast_hits,
        )

    if len(colon_announce_hits) >= 2:
        add_warn(
            "colon_announcement",
            "HIGH",
            "Repeated conclusion-announcement colons ('核心是：', '真相是：'). State points directly.",
            len(colon_announce_hits),
            colon_announce_hits,
        )

    if len(bridge_hits) >= 2:
        add_warn(
            "over_smooth_bridges",
            "HIGH",
            "Consecutive or frequent formulaic paragraph openers. Let some paragraphs jump directly to the next idea.",
            len(bridge_hits),
            bridge_hits,
        )

    if len(elevation_hits) >= 2:
        add_warn(
            "forced_elevation",
            "MEDIUM",
            "Frequent elevation phrases ('归根结底', '本质上'). Check whether the claim truly needs philosophical framing.",
            len(elevation_hits),
            elevation_hits,
        )

    if colon_headings:
        add_warn(
            "colon_headings",
            "MEDIUM",
            "Colon-split headings detected. Check if a plain descriptive heading reads cleaner.",
            len(colon_headings),
            colon_headings,
        )

    if len(translationese_hits) >= 2:
        add_warn(
            "translationese",
            "MEDIUM",
            "Written translationese phrasing detected. Consider direct spoken Chinese equivalents.",
            len(translationese_hits),
            translationese_hits,
        )

    if len(long_de_hits) >= 3:
        add_warn(
            "long_modifiers",
            "MEDIUM",
            "Multiple long pre-nominal '的' modifier chains. Consider splitting into shorter clauses.",
            len(long_de_hits),
            long_de_hits,
        )

    em_dash_per_k = round(em_dash_count * per_k_factor, 2)
    if em_dash_count >= 4 and em_dash_per_k >= 4.0:
        add_warn(
            "heavy_dashes",
            "WATCH",
            "High em-dash frequency. Trim only where commas or periods read more naturally.",
            em_dash_count,
            [],
        )

    heading_per_k = round(len(headings) * per_k_factor, 2)
    if len(headings) >= 5 and heading_per_k >= 2.0:
        add_warn(
            "fragmented_headings",
            "WATCH",
            "High heading density (text may feel sliced into uniform mini-sections). Review only if flow feels choppy.",
            len(headings),
            headings[:5],
        )

    return {
        "language": "zh" if is_zh else "en",
        "stats": {
            "cjk_chars": cjk_chars,
            "en_words": en_words,
            "paragraphs": len(paragraphs),
            "sentences": len(sentences),
            "headings": len(headings),
            "mean_sentence_len": mean_len,
            "sentence_len_cv": cv_len,
        },
        "signals": {
            "contrast_templates": len(contrast_hits),
            "colon_announcements": len(colon_announce_hits),
            "bridge_openers": len(bridge_hits),
            "elevation_phrases": len(elevation_hits),
            "translationese": len(translationese_hits),
            "colon_headings": len(colon_headings),
            "long_de_modifiers": len(long_de_hits),
            "em_dashes": em_dash_count,
            "semicolons": semicolon_count,
            "enum_commas": enum_comma_count,
        },
        "warnings": warnings,
    }


def format_report(report: Dict[str, Any], label: str = "Input") -> str:
    s = report["stats"]
    sig = report["signals"]
    lines = [
        f"=== Doral-Plain-Voice Audit: {label} ({report['language']}) ===",
        f"Size: {s['cjk_chars']} CJK chars | {s['en_words']} EN words | {s['paragraphs']} paras | {s['sentences']} sents | {s['headings']} headings",
        f"Cadence (info only, do not artificially manipulate): mean={s['mean_sentence_len']}, CV={s['sentence_len_cv']}",
        "Signals: "
        + ", ".join(f"{k}={v}" for k, v in sig.items() if v > 0)
        if any(v > 0 for v in sig.values())
        else "Signals: none flagged",
    ]
    if report["warnings"]:
        lines.append("\nReview Prompts:")
        for w in report["warnings"]:
            lines.append(f"- [{w['level']}] {w['code']} (x{w['count']}): {w['message']}")
            if w["samples"]:
                lines.append("  Samples: " + " | ".join(w["samples"]))
    else:
        lines.append("\nReview Prompts: No high-frequency mechanical patterns detected.")
    return "\n".join(lines)


def format_compare(before: Dict[str, Any], after: Dict[str, Any]) -> str:
    lines = ["=== Doral-Plain-Voice Before vs After ==="]
    keys = [
        "contrast_templates",
        "colon_announcements",
        "bridge_openers",
        "elevation_phrases",
        "translationese",
        "colon_headings",
        "long_de_modifiers",
        "em_dashes",
    ]
    for k in keys:
        b = before["signals"][k]
        a = after["signals"][k]
        if b > 0 or a > 0:
            delta = a - b
            sign = "+" if delta > 0 else ""
            lines.append(f"- {k}: {b} -> {a} ({sign}{delta})")
    lines.append(
        f"- warnings: {len(before['warnings'])} -> {len(after['warnings'])}"
    )
    return "\n".join(lines)


def run_self_test() -> int:
    robotic = (
        "# 产品设计：克制，但不简陋\n\n"
        "值得注意的是，用户购买的不是功能参数，而是顺手的工作流。归根结底，核心是：别让工具抢戏。\n\n"
        "这也解释了为什么它不是简单的模板，而是重塑习惯的入口。本质上，真相是：越复杂越难坚持。\n"
    )
    clean = (
        "# 产品设计\n\n"
        "用户买的是顺手的工作流，工具别抢戏。太复杂的方案很难长期坚持。\n"
    )
    code_only = (
        "# 脚本用法\n\n"
        "```python\n"
        "# 这不是注释，而是代码：核心是：测试\n"
        "print('not a, but b')\n"
        "```\n\n"
        "直接运行即可。\n"
    )
    r_bad = analyze_text(robotic)
    r_good = analyze_text(clean)
    r_code = analyze_text(code_only)
    assert len(r_bad["warnings"]) >= 3, f"Expected >=3 warnings, got {r_bad['warnings']}"
    assert len(r_good["warnings"]) == 0, f"Expected 0 warnings, got {r_good['warnings']}"
    assert len(r_code["warnings"]) == 0 and r_code["stats"]["headings"] == 1, f"Code block leaked: {r_code}"
    print("Self-test passed.")
    print(format_compare(r_bad, r_good))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Doral-Plain-Voice objective text signal auditor")
    parser.add_argument("file", nargs="?", help="Path to text/markdown file")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument("--compare", nargs=2, metavar=("BEFORE", "AFTER"), help="Compare before and after files")
    parser.add_argument("--self-test", action="store_true", help="Run built-in self-test")
    args = parser.parse_args()

    if args.self_test:
        return run_self_test()

    if args.compare:
        b_text = Path(args.compare[0]).read_text(encoding="utf-8")
        a_text = Path(args.compare[1]).read_text(encoding="utf-8")
        b_rep = analyze_text(b_text)
        a_rep = analyze_text(a_text)
        if args.json:
            print(json.dumps({"before": b_rep, "after": a_rep}, ensure_ascii=False, indent=2))
        else:
            print(format_compare(b_rep, a_rep))
        return 0

    if not args.file:
        text = sys.stdin.read()
        label = "stdin"
    else:
        text = Path(args.file).read_text(encoding="utf-8")
        label = args.file

    rep = analyze_text(text)
    if args.json:
        print(json.dumps(rep, ensure_ascii=False, indent=2))
    else:
        print(format_report(rep, label=label))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
