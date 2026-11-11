# Issue 3 (November 2002): ready for review

Extracted 2026-10-22 while Mike was busy. Same pipeline and conventions as Issue 2. No design changes.

## What's in
- 18 pages in `src/content/articles/03/`: editorial, Green Monster, Juan Puente interview, Machine Part Names, Hotrod a Tattoo Machine, Sailor Jerry Experiment Bench, 6 Readers' Machines, Latex Reactions, Warren Lee interview, What Happened?, What's Your Problem?, Classifieds, Coloring Contest.
- 66 photos and diagrams in `public/issues/03/img/` (crop specs `working/crops/issue-03-a.json`, `-b.json`).
- Credits and tagline ("Good tattoos aren't cheap - cheap tattoos aren't good") in `src/content/issues/03.md`.
- Teaser (readable before release): the Juan Puente interview.
- 12 full-page ads cut to `public/issues/03/ads/` but **not placed**: waiting for Mike's review of the Issue 2 ad formats. No half-page ads inside articles this issue.
- Checked in the browser: all pages load, every image is present, numbering matches the contents page, no sideways scrolling on phones, floated photos read cleanly.

## Decisions to confirm
1. **No letters page.** Issue 3 has none (not in the contents, not in the pages).
2. **Private contact details removed:**
   - Classifieds: all phone numbers, emails and street addresses, shops included. Names and cities are kept.
   - Juan Puente's 2002 email at the end of his interview.
   - Kept: www.halobodyart.com in the classifieds, and the Health Educators phone and website in Latex Reactions, because it's an organisation. Drop either?
3. **Titles we made up:**
   - "Nickle Gap Shader... Dime Gap Liner" for What Happened? (from the speech bubble, as Issue 2 did).
   - "Experiment Bench" as the Sailor Jerry section label.
4. **Hotrod:**
   - Print sets the text in all-caps comic lettering; the site uses sentence case.
   - The joke vintage-comic captions ("Meanwhile... on the beach...") are left out. Want them back?
5. **Readers' Machines:**
   - No places are printed for any reader, so each says "Not given in print".
   - Geordie's entry was "Submitted by Tim".
   - The 9-machine grid is assumed to be Eric Parent's.
6. **Interviews:** speaker names are written out at first, then initials (BB/JP).
7. **Typos kept as printed:**
   - Spellings: "attatched", "dremmel", "it's own", "fathers", "nothings", "three-eigth".
   - Green Monster arithmetic (258 + 23 = 281).
   - All are flagged in each page's yellow "still to check" box, which shows only in the preview.
8. **Masthead:** the contributors line ends in a stray comma, so a name may be missing from print.
9. **Inside back cover:** the coloring contest winner is used as article content, not as an ad.

## Design note (not changed)
- On Issue 3's yellow cover colour, the coming-soon page's dark wash turns the masthead a muddy olive. It may want a different wash colour per issue.
