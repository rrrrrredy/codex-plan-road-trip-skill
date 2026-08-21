# Release and quality assurance

## Approval gates

1. Confirm requirements and route.
2. Confirm Markdown content.
3. Generate and visually verify PDF.
4. Confirm Markdown and PDF.
5. Build and test the interactive website when requested.
6. Confirm the website.
7. Create any authorized public package, deployment, email, or GitHub release.

Do not treat a later format request as permission to expose a private itinerary.

## PDF

- Use a Chinese-capable font.
- Keep headings with their following content where practical.
- Avoid blank pages, clipped tables, isolated table headers, tiny body text, and orphaned single lines.
- Preserve working links.
- Render every page to images and inspect all pages or complete contact sheets.
- Re-extract text and verify title, page count, day count, and sensitive-term absence for public copies.

## Interactive website

Build for the trip's real structure. Include route overview, daily navigation, safety reroutes, checklist, and downloads when useful.

Verify:

- desktop and mobile layouts;
- every day and route branch;
- navigation, accordions, filters, downloads, and external links;
- zero console errors;
- direct public URL after deployment;
- public files match approved local hashes.

Use real route data and screenshots. Avoid decorative people, pets, vehicles, or scenes that imply unverified personal details.

## Privacy specification

Define two outputs when the user requests a personal and public version.

Remove or generalize from the public version:

- exact home/work addresses and private lodging locations;
- relationship labels and household composition;
- pet breed, age, weight, medical details, and routine;
- exact vehicle version, plate, account, range signature, and charging history;
- exact future travel dates when they create a security risk;
- cookies, tokens, identifiers, raw comments, and downloaded third-party media;
- local absolute paths and private repository information.

Retain useful public facts: route cities, day count, public POIs, safety logic, evidence labels, generic vehicle/pet constraints, and current recheck instructions.

Scan the public package using a user-supplied denylist and contextual review. A zero keyword hit does not prove anonymity; inspect screenshots and inferred combinations.

## Independent reviews

Ask reviewers to report P0/P1 blockers with exact file lines or screen states and a minimal repair. Re-run review from the latest frozen hash after every material edit.

Require the traveler reviewer to recompute:

- segment and total distance/time;
- station direction and legal route order;
- energy reserve to the first reliable charger;
- daylight margin;
- longest continuous driving segment;
- fallback lodging cancellation order;
- five-option counts and private-lodging exceptions;
- public/private separation.

Regenerate PDFs, screenshots, manifests, and site downloads after the source changes.
