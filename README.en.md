# plan-road-trip

[中文](README.md) | [English](README.en.md)

A general-purpose AI Agent Skill for complex multi-city self-drive planning. It covers requirements intake, route comparison, evidence tracking, executable daily itineraries, EV charging, pet constraints, safety reroutes, Markdown/PDF delivery, privacy-safe public copies, and interactive website QA.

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
| Chinese | `zh/plan-road-trip/` | `plan-road-trip-zh-v1.1.1.zip` |
| English | `plan-road-trip/` | `plan-road-trip-en-v1.1.1.zip` |

Both ZIP files extract to a top-level `plan-road-trip/` folder and use the Skill ID `plan-road-trip`. Do not install both editions at the same time.

## Install

1. Download the English ZIP from [Releases](https://github.com/rrrrrredy/plan-road-trip-skill/releases), or copy the `plan-road-trip/` directory from the repository.
2. Keep the complete `plan-road-trip/` folder and import it through your AI client's skill installer, or place it in the client's documented user or project Skills directory.
3. Refresh or reload skills as required by the client. Installation paths, automatic discovery, and invocation syntax depend on the client.

The skill uses the [open Agent Skills format](https://agentskills.io/specification). `SKILL.md` is the entry point, `references/` contains on-demand guidance, and `scripts/` provides local validation. `agents/openai.yaml` is optional UI metadata; it is not used by the planning workflow or validation scripts and can be ignored by clients that do not recognize it.

The full workflow requires access to the bundled files, web access to verify current facts, and Python 3.10+ to run the audit scripts. PDF or website delivery also requires suitable generation and viewing tools. Available capabilities depend on the client and its configured tools; format compatibility does not mean every client has been tested.

Each ZIP contains exactly eight Skill files. It contains no cookies, tokens, raw social-platform data, or private itinerary examples.

## Use

```text
Follow the plan-road-trip skill to plan a multi-state EV road trip. Collect and clarify requirements first, and do not draft the final itinerary until the route is approved.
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

Four [fixed-evidence behavioral scenarios](evals/README.md) cover conflicting policies, missing evidence, charger direction and timetable recalculation. They use synthetic inputs and require review of actual responses, separately from the 11 scripted tests; they do not establish live retrieval quality or real-world travel performance.

## Research boundary

The Skill may use Xiaohongshu and similar travel notes as experience leads. It separates travelers, merchants, and advertising; reads decision-relevant image or video content; and closes critical facts with government, operator, map, OTA, or direct-contact evidence. It does not bypass login, safety verification, CAPTCHA, rate limits, or platform permissions, and it does not include social-media publishing actions.

## License

[MIT License](LICENSE)
