# Research and evidence

## Source hierarchy

Use current primary or operational sources for decisions:

| Topic | Preferred evidence |
|---|---|
| route, exit, POI, distance | current map or vehicle navigation |
| expressway, service area, closure | transport authority, operator, 12328 |
| weather and warning | meteorological authority and road authority |
| elevation and health | government, map elevation, authoritative medical guidance |
| charging | operator app plus a second current map/app; call operator for weak links |
| attraction, ticket, kennel, parking | attraction or government tourism source |
| hotel | current OTA page, direct hotel contact, order note |
| restaurant | current map/OTA page and direct contact where pet use matters |
| pet law | current local regulation and government explanation |
| traveler experience | recent first-hand notes, treated as leads |

Use at least two evidence classes for a consequential or volatile claim.

## Social travel-note research

When the user requests Xiaohongshu research and a lawful read-only method is available, search each relevant city or risk segment with combinations such as:

- place + locals recommend;
- place + small restaurant / food / must eat;
- place + must visit / check-in / avoid;
- place + self-drive parking;
- place + pet self-drive / pet-friendly hotel restaurant attraction;
- place + holiday avoidance / off-peak;
- place + EV charging / vehicle family;
- remote segment + snow / ice / wind / closure / charging queue / charging failure.

Honor an explicit no-search city list, including cross-city charging queries that contain those cities.

Save query, status, retry, rank, note identifier, source query, publication time, author type, and reason for selection. Deduplicate globally before reporting unique-note counts.

Do not use titles alone. Read selected text and the comments necessary for the claim. For a video that affects adoption or rejection, inspect the formal media type, key frames, on-screen text, and reliable subtitles or transcript. Downgrade any media that cannot be read reliably.

Separate independent travelers, merchants, tourism operators, and likely advertising. Preserve negative evidence and contradictory policies.

Do not bypass login, CAPTCHA, safety verification, rate limits, or platform permissions. Ask the user to complete required account verification, then continue at low frequency. Do not expose cookies, tokens, raw comments, note identifiers, or downloaded media in public artifacts.

## Evidence labels

Use these labels consistently:

- `current-official`: current primary or operator evidence;
- `current-platform`: current OTA/map/app label;
- `recent-first-hand`: dated traveler experience;
- `existence-only`: proves a place exists, not its policy;
- `conflict`: sources disagree;
- `pre-departure-check`: volatile and unresolved;
- `reject`: conflicts with hard constraints.

## Volatility schedule

Recheck:

- booking and cancellation before payment;
- hotel pet permission by phone and order note;
- attraction kennel and parking before ticket purchase;
- weather and road warning seven days before, the prior night, and departure morning;
- each weak charging station the prior night and departure morning;
- same-day queue and availability before leaving the previous reliable charger.
