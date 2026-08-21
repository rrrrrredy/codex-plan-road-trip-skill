from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Iterable


DEFAULT_SECTION_ALIASES = {
    "why": ["Why this stop", "为什么去", "为什么停", "当天看点"],
    "route": ["Route, daylight and totals", "路线与光照", "路线、光照", "路线和光照"],
    "drive": ["Driving, charging and rest", "行车与补能", "驾驶、充电", "驾驶与充电"],
    "sightseeing": ["Sightseeing and local character", "游玩与地方特色", "游览与地方特色", "游玩安排"],
    "lodging": ["Lodging", "住宿"],
    "food": ["Food", "餐饮", "美食"],
    "risk": ["Risk, cancellation and bedtime checks", "风险与睡前复核", "风险、取消", "注意事项与睡前复核"],
}

DEFAULT_BANNED_PHRASES = [
    "先看结论",
    "先说结论",
    "硬性闸门",
    "这版的关键变化",
    "根据你的反馈",
    "agent语言",
]

PRIVATE_LODGING_MARKERS = [
    "private lodging",
    "self-owned lodging",
    "stay with family",
    "自有住宿",
    "亲友家",
]


@dataclass
class Issue:
    code: str
    message: str
    day: str | None = None
    line: int | None = None


def load_config(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("config must be a JSON object")
    return data


def first_h1(text: str) -> str | None:
    match = re.search(r"^#\s+(.+?)\s*$", text, re.M)
    return match.group(1) if match else None


def day_sections(text: str) -> list[tuple[str, int, str]]:
    matches = list(re.finditer(r"^##\s+(D\d+)\s*[｜|:]?.*$", text, re.M | re.I))
    result = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        line = text.count("\n", 0, match.start()) + 1
        result.append((match.group(1).upper(), line, text[match.start():end]))
    return result


def subheading_blocks(section: str) -> list[tuple[str, str]]:
    matches = list(re.finditer(r"^###\s+(.+?)\s*$", section, re.M))
    blocks = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(section)
        blocks.append((match.group(1).strip(), section[match.end():end]))
    return blocks


def find_block(blocks: list[tuple[str, str]], aliases: Iterable[str]) -> str | None:
    aliases_folded = [alias.casefold() for alias in aliases]
    for heading, body in blocks:
        folded = heading.casefold()
        if any(alias in folded for alias in aliases_folded):
            return body
    return None


def numbered_table_rows(block: str) -> int:
    return len(re.findall(r"^\|\s*\d+\s*\|", block, re.M))


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def audit(plan_path: Path, config: dict) -> dict:
    text = plan_path.read_text(encoding="utf-8")
    issues: list[Issue] = []

    expected_title = config.get("title")
    actual_title = first_h1(text)
    if expected_title and actual_title != expected_title:
        issues.append(Issue("title", f"expected title {expected_title!r}, found {actual_title!r}"))

    days = day_sections(text)
    expected_days = int(config.get("day_count", 0))
    if expected_days and len(days) != expected_days:
        issues.append(Issue("day-count", f"expected {expected_days} day sections, found {len(days)}"))

    aliases = dict(DEFAULT_SECTION_ALIASES)
    aliases.update(config.get("section_aliases", {}))
    lodging_exempt = {value.upper() for value in config.get("lodging_exempt_days", [])}
    min_options = int(config.get("minimum_options", 5))

    for day, day_line, section in days:
        blocks = subheading_blocks(section)
        for key, names in aliases.items():
            if find_block(blocks, names) is None:
                issues.append(Issue("missing-section", f"missing required section {key}", day, day_line))

        lodging = find_block(blocks, aliases["lodging"])
        private_lodging = bool(lodging) and any(marker.casefold() in lodging.casefold() for marker in PRIVATE_LODGING_MARKERS)
        if lodging is not None and day not in lodging_exempt and not private_lodging:
            count = numbered_table_rows(lodging)
            if count < min_options:
                issues.append(Issue("lodging-options", f"needs {min_options} lodging options, found {count}", day, day_line))

        food = find_block(blocks, aliases["food"])
        if food is not None:
            count = numbered_table_rows(food)
            if count < min_options:
                issues.append(Issue("food-options", f"needs {min_options} food options, found {count}", day, day_line))

    duration_patterns = [
        re.compile(r"(?:/|约)\s*(\d{1,2}):(\d{2})(?!\d)"),
        re.compile(r"(?<!\d)(\d{1,2})\s*小时\s*(\d{1,2})\s*分钟"),
        re.compile(r"(?<![\w])(\d{1,2})\s*h\s*(\d{1,2})\s*m\b", re.I),
    ]
    for current_line, row in enumerate(text.splitlines(), start=1):
        durations = {
            int(match.group(1)) * 60 + int(match.group(2))
            for pattern in duration_patterns
            for match in pattern.finditer(row)
        }
        if durations:
            minutes = max(durations)
            if minutes > 120 and not re.search(r"mandatory|必停|强制休息|换驾", row, re.I):
                issues.append(Issue("long-segment", f"driving duration {minutes} minutes lacks a mandatory rest marker", line=current_line))

    banned = list(DEFAULT_BANNED_PHRASES) + list(config.get("banned_phrases", []))
    for phrase in banned:
        offset = text.find(phrase)
        if offset >= 0:
            issues.append(Issue("process-language", f"banned process phrase found: {phrase}", line=line_number(text, offset)))

    for term in config.get("deny_terms", []):
        offset = text.find(term)
        if offset >= 0:
            issues.append(Issue("privacy", f"denylist term found: {term}", line=line_number(text, offset)))

    payload = {
        "pass": not issues,
        "plan": str(plan_path),
        "day_sections": [day for day, _, _ in days],
        "issues": [asdict(issue) for issue in issues],
        "limits": {
            "structural_only": True,
            "not_verified": [
                "road direction",
                "live charging availability",
                "distance arithmetic",
                "daylight feasibility",
                "legal and pet policy accuracy",
            ],
        },
    }
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit the deterministic structure and privacy gates of a road-trip Markdown plan.")
    parser.add_argument("--plan", required=True, type=Path)
    parser.add_argument("--config", required=True, type=Path)
    args = parser.parse_args()

    result = audit(args.plan, load_config(args.config))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
