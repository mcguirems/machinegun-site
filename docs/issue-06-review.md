# Issue 6 (September 2005): ready for review

Extracted 2026-10-22 while Mike was away. Same pipeline as Issues 3–5 (brief: `working/briefs/issue-06-extraction.md`). Printed page = PDF page. **The contents page is PDF p4 in this issue, not p8.** No design changes.

## What's in
- 12 pages in `src/content/articles/06/`:
  - Editorial, Green Monster: The Final Chapter (four machines), Machine Part Names (62-part key)
  - Why Duty Cycle Matters, Needles and Machine Force, Tattoo Machine Function, This Is Not Force
  - Red Rat Grip Covers (interview with Malia)
  - Readers' Machines (one gallery: two shop write-ups plus 15 captioned machines)
  - Questions and Answers (six questions), What Happened? ("Voltage-Happy Losers"), Coloring Contest
- 45 photos and diagrams in `public/issues/06/img/` (crop specs `working/crops/issue-06-a.json`, `-b.json`).
- Credits and tagline ("Avoid the Rush - Quit Tattooing Today") in `src/content/issues/06.md`.
- Teaser (readable before release): the Red Rat grip covers interview.
- 8 ads cut to `public/issues/06/ads/`, **not placed**. All are Eikon's own. Page 49 is split into Tru-Spring and Crown Coils. The page 19 handwashing procedure poster ends with the Eikon logo, so it counts as an ad and was added to `docs/ads.md`.
- Checked in the browser: all pages and `/coming-soon/06/` load, every image is present, numbering matches the contents page, no sideways scrolling on phones. Side photos read cleanly; the Q&A clip-art drawing was moved below its heading so the text wraps around it.

## Decisions to confirm
1. **Handwashing posters:** p18 has no branding, so it's included as a figure in Needles and Machine Force (with a health note). p19 carries Eikon branding, so it's treated as an ad.
2. **Section labels:** pp10–23 have no printed department labels, so we made up "Machine Part Names", "Duty Cycle", "Machine Force" and "Machine Function". Two pieces share "Machine Force".
3. **Titles:**
   - "Green Monster: The Final Chapter" combines the contents line ("Four Green Monsters") and the page title.
   - "Real Machines Used by Real Readers" and "Voltage-Happy Losers" come from the contents page.
4. **Contents page error:** it says Questions and Answers starts on p34; it actually starts on p32.
5. **Red Rat interview:** there's no byline. The interviewer appears only as "Bill:", so it's credited to Bill Baker. Malia's surname isn't printed. Health note added, because it covers autoclaving and green soap.
6. **Duty cycle flow chart** (runs across pp12–13) is written out as a nested list instead of an image.
7. **Contact details removed:** both shops' street addresses and phones on p29. Kept: metamorphictattoos.com, and the magazine's own submissions address.
8. **Photos of people:** the "Hawaii 1966 / 1977" photos in What Happened? show unnamed people; the alt text doesn't identify them.
9. **Typos kept as printed** and flagged in each page's preview checklist: for example "made theses grip covers", "puchased", "In conjuction with", and Back Binding Post listed twice (39 and 46).
10. **No cover credit** is printed.
