# Daily plan contract

## Required document order

1. Route overview and why the shape fits.
2. Total distance, driving load, elevation, weather, safety reroute, and reservation calendar.
3. One self-contained section per day.
4. Final pre-departure checklist and evidence boundary.

Use the user-specified title exactly. Remove version history, agent vocabulary, process commentary, and private discussion from the traveler-facing document.

## Required day section

Use this stable structure:

```markdown
## D1｜Start → destination

### Why this stop
### Route, daylight and totals
### Driving, charging and rest
### Sightseeing and local character
### Lodging
### Food
### Risk, cancellation and bedtime checks
```

Within the day:

- name the actual start and destination;
- show sunrise, sunset, and a natural-light buffer;
- list every driving segment with endpoints, distance, driving time, charging/rest time, and direction;
- include expressway exit or city-entry road chain and the distance to the primary lodging or public destination;
- keep driving, charging, parking, sightseeing, lodging, food, pet use, and reminders together;
- list at least five real lodging options unless the user explicitly uses private lodging;
- list at least five real food options, with takeaway/outdoor/alternating-meal handling;
- include local character and actual things to see, not just arrival and sleep;
- state next-day weather, road, charging, booking, and pet checks.

## Calculation and fatigue rules

- Add segment distances and times from the table; do not type a separate estimated total.
- Keep mutually exclusive route branches in separate totals.
- Include city detours, charging exits, and exit-to-hotel travel once.
- Stop or switch drivers every 90–120 minutes unless the user gives a stricter limit.
- Name the mandatory rest location when a segment could exceed the limit.
- Never hide charging and rest inside driving time.
- Recompute downstream times after inserting a stop.

## EV rules

- Use the user's observed usable range; lower it for cold, wind, elevation gain, rain, traffic, cabin climate, and detours.
- Define minimum arrival state of charge and departure target.
- Verify station direction, access, connector, operator, and an alternate.
- Allow skipping a failed station only when vehicle navigation predicts arrival at the next confirmed station above the stated reserve.
- For remote gaps, require two-app verification and operator confirmation; if the chain is not closed, use the safe route.

## Pet rules

- Do not assume a chain-wide hotel policy.
- Distinguish legal restrictions, platform labels, historical stays, and phone confirmation.
- Keep the pet with the traveler unless the user accepts official kenneling and the facility is verified.
- Do not leave the pet alone in the vehicle.
- Treat indoor restaurants as no-pet unless the venue confirms otherwise; use outdoor seating, takeaway, delivery, or alternating meals.

## Fallback contract

For every weather, road, charging, daylight, health, or lodging trigger, specify:

1. exact decision time and location;
2. observable pass/fail conditions;
3. where to stop or sleep;
4. charging action and minimum reserve;
5. booking and cancellation action;
6. next day's route and how it rejoins the trip;
7. which sightseeing item is removed first.

Reserve the fallback room early enough that it still exists when the trigger occurs. Keep the room until the final dependency has passed, not merely until the previous charger works.
