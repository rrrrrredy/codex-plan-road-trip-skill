# plan-road-trip

[中文](README.md) | [English](README.en.md)

A Codex Skill for complex multi-city self-drive planning. It covers requirements intake, route comparison, evidence tracking, executable daily itineraries, EV charging, pet constraints, safety reroutes, Markdown/PDF delivery, privacy-safe public copies, and interactive website QA.

The repository provides Chinese and English editions with the same workflow and deterministic tests. Install one language edition at a time.

## Use cases

- fixed departure and return deadlines with daylight-only driving;
- long-distance EV charging and weak charging corridors;
- pet-compatible lodging, attractions, meals, and kenneling boundaries;
- altitude, snow, ice, crosswind, and closure risks;
- daily plans that keep driving, charging, sightseeing, lodging, food, and checks together;
- separate private and privacy-safe public deliverables.

## Choose a language

| Edition | Repository path | Release asset |
|---|---|---|
| Chinese | `zh/plan-road-trip/` | `plan-road-trip-zh-v1.1.0.zip` |
| English | `plan-road-trip/` | `plan-road-trip-en-v1.1.0.zip` |

Both ZIP files extract to a top-level `plan-road-trip/` folder and use the Skill ID `plan-road-trip`. Do not install both editions at the same time.

## Install

The recommended path is to invoke `$skill-installer` in Codex:

```text
Use $skill-installer to install the Skill at plan-road-trip from https://github.com/rrrrrredy/codex-plan-road-trip-skill.
```

You can also download the English ZIP from [Releases](https://github.com/rrrrrredy/codex-plan-road-trip-skill/releases), extract it, and copy the `plan-road-trip` folder to `$HOME/.agents/skills/`. For repository-only use, copy it to `$REPO_ROOT/.agents/skills/`. Codex usually discovers new Skills automatically; restart Codex only if the Skill does not appear.

See the [official OpenAI Skills documentation](https://developers.openai.com/codex/skills) for discovery and installation paths.

Each ZIP contains exactly eight Skill files. It contains no cookies, tokens, raw social-platform data, or private itinerary examples.

## Use

```text
Use $plan-road-trip to plan a multi-state EV road trip. Collect and clarify requirements first, and do not draft the final itinerary until the route is approved.
```

The Skill identifies hard constraints and missing facts before comparing executable routes. If requirements conflict, it explains the conflict and asks the traveler to choose which constraint to keep.

## Layout

```text
plan-road-trip/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── daily-plan-contract.md
│   ├── intake-and-route.md
│   ├── release-and-qa.md
│   └── research-and-evidence.md
└── scripts/
    ├── audit_plan.py
    └── self_test.py
```

## Validate

Run the 11 deterministic regression cases:

```bash
python plan-road-trip/scripts/self_test.py
```

Audit a generated Markdown itinerary:

```bash
python plan-road-trip/scripts/audit_plan.py --plan plan.md --config audit-config.json
```

The audit script checks deterministic rules such as the title, day-section structure, lodging and food option counts, long-driving markers, privacy terms, and process language. Road direction, live charging, distance arithmetic, daylight, law, and pet policies still require separate verification.

## Research boundary

The Skill may use Xiaohongshu and similar travel notes as experience leads. It separates travelers, merchants, and advertising; reads decision-relevant image or video content; and closes critical facts with government, operator, map, OTA, or direct-contact evidence. It does not bypass login, safety verification, CAPTCHA, rate limits, or platform permissions, and it does not include social-media publishing actions.

## License

[MIT License](LICENSE)
