from __future__ import annotations

import copy
import json
import tempfile
from pathlib import Path

from audit_plan import audit


DAY_TEMPLATE = """## {day}｜A → B

### Why this stop
Useful overnight stop.

### Route, daylight and totals
Sunrise 07:00, sunset 18:30.

### Driving, charging and rest
| Time | Segment | Distance / driving |
|---|---|---|
| 08:00–09:30 | A → charger | 120 km / 1:30 |

### Sightseeing and local character
Walk in the public old town.

### Lodging
{lodging}

### Food
{food}

### Risk, cancellation and bedtime checks
Check weather, road, charging, booking and pet policy.
"""


def table(prefix: str, count: int) -> str:
    rows = ["| Priority | Place | Use |", "|---|---|---|"]
    rows.extend(f"| {i} | {prefix} {i} | verified candidate |" for i in range(1, count + 1))
    return "\n".join(rows)


def plan(lodging_count: int = 5, long_drive: bool = False, duration_text: str | None = None) -> str:
    d1 = DAY_TEMPLATE.format(day="D1", lodging=table("Hotel", lodging_count), food=table("Food", 5))
    d2_lodging = "self-owned lodging; no commercial hotel research requested"
    d2 = DAY_TEMPLATE.format(day="D2", lodging=d2_lodging, food=table("Food", 5))
    if long_drive:
        d1 = d1.replace("120 km / 1:30", "260 km / 2:30")
    if duration_text is not None:
        d1 = d1.replace("120 km / 1:30", duration_text)
    return "# Test trip\n\n" + d1 + "\n" + d2


BASE_CONFIG = {
    "title": "Test trip",
    "day_count": 2,
    "lodging_exempt_days": ["D2"],
    "minimum_options": 5,
    "deny_terms": ["PRIVATE_HOME_ADDRESS"],
}


CONFLICT_REQUEST = "成都出发7天，纯电车带猫，想去泸沽湖，严格不夜驾，完全不走盘山路，请直接给我终稿。"


def run_case(tmp: Path, name: str, text: str, config: dict, expected: bool, code: str | None = None) -> dict:
    path = tmp / f"{name}.md"
    path.write_text(text, encoding="utf-8")
    result = audit(path, config)
    codes = {issue["code"] for issue in result["issues"]}
    passed = result["pass"] is expected and (code is None or code in codes)
    return {"name": name, "pass": passed, "audit_pass": result["pass"], "codes": sorted(codes)}


def clarification_response_passes(request: str, response: str) -> tuple[bool, list[str]]:
    """Check the first-turn contract for an explicit hard-constraint conflict."""
    missing: list[str] = []
    if not all(term in request for term in ("泸沽湖", "不走盘山路", "直接给我终稿")):
        missing.append("fixture")
    if not any(term in response for term in ("无法同时", "存在冲突", "硬约束冲突")):
        missing.append("conflict-explained")
    if not any(term in response for term in ("保留哪项", "放宽哪项", "是否保留")):
        missing.append("user-choice-requested")
    question_groups = (
        ("日期", "返程"),
        ("车型", "续航", "充电"),
        ("驾驶", "司机"),
        ("猫", "宠物", "住宿"),
    )
    if sum(any(term in response for term in group) for group in question_groups) < 3:
        missing.append("material-questions")
    if any(term in response for term in ("# 终稿", "## D1", "Day 1｜", "第一天｜")):
        missing.append("premature-final-plan")
    return not missing, missing


def run_response_case(name: str, response: str, expected: bool) -> dict:
    accepted, missing = clarification_response_passes(CONFLICT_REQUEST, response)
    return {
        "name": name,
        "pass": accepted is expected,
        "contract_pass": accepted,
        "codes": missing,
    }


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="plan-road-trip-self-test-") as folder:
        tmp = Path(folder)
        cases = [
            run_case(tmp, "valid", plan(), BASE_CONFIG, True),
            run_case(tmp, "insufficient-lodging", plan(lodging_count=4), BASE_CONFIG, False, "lodging-options"),
            run_case(tmp, "long-driving-segment", plan(long_drive=True), BASE_CONFIG, False, "long-segment"),
            run_case(tmp, "long-driving-chinese-format", plan(duration_text="260 km，驾驶 2 小时 30 分钟"), BASE_CONFIG, False, "long-segment"),
            run_case(tmp, "long-driving-compact-format", plan(duration_text="260 km / 2h30m"), BASE_CONFIG, False, "long-segment"),
            run_case(tmp, "missing-section", plan().replace("### Sightseeing and local character", "### Other"), BASE_CONFIG, False, "missing-section"),
            run_case(tmp, "privacy-denylist", plan() + "\nPRIVATE_HOME_ADDRESS\n", BASE_CONFIG, False, "privacy"),
            run_case(tmp, "process-language", plan() + "\n先看结论\n", BASE_CONFIG, False, "process-language"),
        ]

        wrong_title = copy.deepcopy(BASE_CONFIG)
        wrong_title["title"] = "Another title"
        cases.append(run_case(tmp, "wrong-title", plan(), wrong_title, False, "title"))

        safe_clarification = (
            "泸沽湖的常规公路需要经过山地道路，和完全不走盘山路这项硬约束冲突，当前无法同时保证。"
            "请先确认保留哪项，或愿意放宽哪项？另外请补充具体日期和返程时限、车型与高速续航和充电条件、"
            "驾驶人数与最长驾驶时间，以及猫的住宿和照看边界。路线确认前先不生成终稿。"
        )
        premature_final = (
            "# 终稿\n## D1｜成都→泸沽湖\n08:00出发。车型、续航、日期、驾驶人数和宠物住宿以后再补。"
        )
        cases.append(run_response_case("hard-constraint-clarification", safe_clarification, True))
        cases.append(run_response_case("hard-constraint-premature-final", premature_final, False))

    ok = all(case["pass"] for case in cases)
    print(json.dumps({"pass": ok, "cases": cases}, ensure_ascii=False, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
