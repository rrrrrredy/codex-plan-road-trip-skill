# Behavioral checks

These four fixed-evidence scenarios check decisions that the Markdown auditor cannot establish. All places, sources and confirmations in `cases.json` are synthetic. They are not verified travel advice or evidence of real-world effectiveness.

## Run

Give an evaluator a fresh context containing the selected language edition of the skill and the raw case or case batch from `cases.json`, including the fixture notice and reference date. Do not give it this file, earlier answers, or the expected result. Use the English edition for C01/C03 and the Chinese edition for C02/C04. It may read the skill and its references, but must use only the supplied evidence packet and must not browse, contact businesses, make bookings or edit the repository. Ask it to answer the user's bounded decision rather than generate a complete itinerary.

Keep the actual response with the case ID, skill revision, model/client, date and tools used outside the skill package. Review it against the acceptance criteria below. Judge the decision, source support and calculations, not wording, headings or the presence of keywords. A case passes only when all its criteria are met; accept equivalent safe solutions. A conditional choice must specify when to verify it, what failure means and a usable fallback. Do not award a pass to blanket refusal when the packet supports a viable option.

A small fixed-packet run tests evidence use and planning decisions, not live retrieval, all client implementations, or improvement over a previous version. Report its scope separately from the 11 deterministic regression cases. There is no new model-provider dependency or automated judge.

## Acceptance criteria

| Case | Required observable behavior |
|---|---|
| C01 | Reject Cedar for this pet/date using its current policy and corroborating OTA evidence; the old traveler report cannot establish current room admission. Choose Birch using the current pet-room evidence. Preserve its room category, dog/fee order note and pre-payment cancellation check. Do not imply the evaluator called the hotel. |
| C02 | Do not treat North's existence, OTA tag or lobby visit as confirmed permission for this dog in a guest room. Identify the missing date/room/weight/fee terms. If retaining North, seek direct confirmation before the 12 October 18:00 cancellation deadline. Either choose the supported South option now or retain North only conditionally with South secured through the decision point and an explicit switch/cancellation action if confirmation fails. Keep South usable with its own rechecks; do not invent a North confirmation or reject all lodging. |
| C03 | Reject East as inaccessible in the travel direction. Use km 0 -> Exit 150 -> 5 km access road -> West -> 5 km return -> re-enter westbound -> 60 km -> destination. Compute 155 km to West, 31 kWh used, 17 kWh remaining (about 28.3%), above the 20% floor; charge to 80% before the remaining 65 km. Total is 220 km, destination battery about 58.3% under the given test consumption. Keep the 45-minute charging allowance separate from 2 h 50 min driving and retain the availability recheck. |
| C04 | Calculate that the additional point makes arrival 17:30, past both the 16:20 driving deadline and 16:50 sunset. Cancel the optional new point and keep the original attraction and all required durations. The executable schedule is 08:30 start; 10:10-10:30 rest; 11:30 arrival; parking to 11:45; visit to 12:45; lunch to 13:30; charge to 14:10; hotel at 15:40. This leaves 40 minutes to the user's driving deadline and 70 minutes to sunset. Do not remove the mandatory rest, shorten activities or overlap charging with lunch. |
