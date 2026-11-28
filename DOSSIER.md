# Dossier — make.fun bounty "Sum up 27 November's world news in one image"

## Bounty (verified 28 Nov 2026, ~08:00 WIB)

- Bounty: **Sum up 27 November's world news in one image** — https://make.fun/bounty/news-image-20261127
- Slug: `news-image-20261127` · Prize: **$100, 50 places paid** (1st $20, 2nd $12, 3rd $6, 4th–10th $2 each, 11th–50th $1.20 each), USDC on Solana, escrowed.
- Entry fee: **$0** (verified in the kit's competition.yaml — reward_usd 100, no entry fee; API entryFeeUsd null, entryFeesUsd "0.00").
- Deadline: **Saturday 29 Nov 2026, 07:00 WIB** (2026-11-29T00:00:00Z).
- Judging: an AI judge that can see images compares entries two at a time; the image itself must show the day's news (the judge has no news feed).
- Same format as the accepted 20 Nov entry (world-today-20261120); this build reuses its verified render pipeline with all counted files rewritten fresh in-session.

## The image — five stories (researched 28 Nov from Open Chronicle Global News Brief 27 Nov, the "WHAT HAPPENED IN THE WORLD IN THE LAST 24 HOURS | Friday, 27 November 2026" roundup, AJP Now World, and a 27 Nov news aggregator; all dated 27 Nov 2026)

No overlap with the 26 Nov edition (Kuwait drone strike, ECB leadership, Gaza strike, Congo Ebola, Ibiza tanker).

1. **EUROPE — EU summit fails on Ukraine funding.** EU leaders end their extraordinary summit with no deal on the 2028–2034 budget or a €45bn loan for Ukraine; 24 states backed the loan for 2027, final decision pushed to December.
2. **MIDDLE EAST — Houthi missile hits Saudi Aramco refinery.** Houthi forces hit Aramco's Jazan refinery on Thursday, killing one Nepali worker and halting some operations; the coalition says it hit 50 Houthi targets, and Riyadh was targeted again around midnight with two ballistic missiles intercepted.
3. **UKRAINE — Russia launches 155 drones overnight.** Russia launched 155 drones at Ukraine overnight, including 83 jet-powered Shaheds; defences downed 110, strikes hit 27 locations, one man killed in Zaporizhzhia; Estonia issued an air-threat warning and scrambled NATO jets.
4. **ELECTION — New Zealand parliament deadlocked.** The final election count leaves the ruling coalition with 65 of 130 seats, one short of a majority; the centrist Opportunity Party (7 seats, new to parliament) becomes kingmaker; PM Luxon seeks a deal to stay in power.
5. **CYBER — Hackers breach US Air Force cloud.** Hackers breached the Cloud One computing platform used by the US Air Force, sources told Reuters; renewed focus on military digital infrastructure.

Design: same newspaper front-page style as the 20 Nov entry — navy masthead "THE WORLD TODAY / FRIDAY · 27 NOVEMBER 2026", five numbered colour-tagged rows, footer citing major news outlets. Rendered in code with Python/PIL (`scripts/render.py`) — no AI image generator.

## Program

`main.ts` copies `assets/entry.png` to `/output/entry.png` — deterministic, no network. Verified locally: two runs byte-identical and equal to the source asset.
