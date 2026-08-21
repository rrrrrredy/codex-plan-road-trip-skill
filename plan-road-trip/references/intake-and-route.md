# Intake and route selection

## Question set

Ask only missing items, in short batches.

1. Start area and final destination at city or district level; do not request a home address unless exact routing truly needs it.
2. Earliest departure, latest arrival, and whether astronomical sunset or usable natural light defines the driving boundary.
3. Drivers, rotation, ordinary driving limit, rare long-day limit, and rest needs.
4. Vehicle, observed usable range, charging standards, acceptable station gaps, apps, and whether service-area or town charging is acceptable.
5. Must-visit, optional, already-visited, and explicitly excluded places.
6. Meaning of no-backtracking and whether safety may override it.
7. Paved-road, mountain-road, tunnel, pass, low-clearance, and weather constraints.
8. Altitude tolerance, health constraints, walking ability, motion sickness, and fatigue concerns.
9. Pet size, travel experience, room requirements, proof, fees, official kenneling tolerance, and separation rules.
10. Lodging quality, budget, food restrictions, outdoor seating, takeaway, and alternating-meal tolerance.
11. Required hotel/restaurant choice count and delivery formats.
12. Existing bookings, private lodging cities, approval gates, and external publication permissions.

## Route comparison table

For each option, report:

| Field | Required comparison |
|---|---|
| Shape | cities and direction |
| Distance | realistic range, including necessary detours |
| Driving | ordinary and longest days |
| Daylight | tightest day and delay margin |
| Charging | longest interval and weak links |
| Elevation | highest sleeping point and high-road exposure |
| Weather | seasonal snow, ice, wind, flood, heat, or sand risk |
| Pet | rooms, attractions, restaurants, and official kenneling |
| Sightseeing | actual time at destinations, not city collection |
| Fallback | where the traveler sleeps if the route fails |
| Tradeoff | what is gained and removed |

Reject an option that depends on unverified private roads, non-paved shortcuts, impossible daylight, or a charging gap outside the user's tolerance.

## Selection gate

Ask the user to choose only when the alternatives are genuinely distinct. If one option violates a hard constraint, explain and remove it instead of presenting a false choice.
