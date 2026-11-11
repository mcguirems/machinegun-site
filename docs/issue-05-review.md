# Issue 5 (August 2004): ready for review

Extracted 2026-10-22 while Mike was away. Same pipeline as Issues 2–4 (brief: `working/briefs/issue-05-extraction.md`; printed page = PDF page, as in Issue 4). No design changes.

## What's in
- 11 pages in `src/content/articles/05/`:
  - Editorial, Project Machine: Green Monster toned down for everyday use, Popular Misconceptions: The Johnny Walker Frame
  - Interview: John Moniz (Mpire Tattoo Machines)
  - Readers' Machines: one gallery page of 18 captioned machines (print names builders and models, no readers)
  - Tattoo Machine Systems
  - Interviews: Tommy Stegall, Michael Oldham, Andy Johnson (Metamorphic Tattoo Studio)
  - Tattooing, What Happened?, Coloring Contest
- 67 photos and diagrams in `public/issues/05/img/` (crop specs `working/crops/issue-05-a.json`, `-b.json`).
- Credits and tagline ("Tattoos aren't for everyone... they're too good for most people.") in `src/content/issues/05.md`.
- Teaser (readable before release): the John Moniz interview.
- 5 ads cut to `public/issues/05/ads/`, **not placed**: Eikon "Do the math" (p2), Machinegun merchandise (p3), Tru-Spring and Eikon Direct Connection (p49, split into two), Eikon back cover (p52). Eikon is the only advertiser this issue.
- No letters, What's Your Problem? or Classifieds in this issue.

## Checks
- Done: every article's details are valid (the site build accepts them), every picture an article uses exists, the order matches the printed contents page, the teaser page and `/coming-soon/05/` build.
- Browser check (done afterwards in the main session, 2026-10-22): all 10 pages and `/coming-soon/05/` load, every image is present, no sideways scrolling at phone width, and the two side-floated photos (John Moniz, Johnny Walker frame) and the 18-machine gallery read cleanly.

## Decisions to confirm
1. **John Moniz, p13: questions and answers may be swapped in print.** A few bold-italic "question" turns read like Moniz telling his own story ("I was so limited… propane torch"). They're attributed as printed and flagged.
2. **Made-up or combined titles:**
   - "Green Monster: Toned Down for Everyday Use" (from the contents line).
   - "John Moniz, Mpire Tattoo Machines" (print stacks the two lines).
   - "Assorted Pictures from Here and There" for Readers' Machines.
   - "Tommy Stegall Tells It Like It Is" (from the page banner).
   - "Imagine a World with Customers Who Don't Know Anything" for What Happened? (from the contents line, as in Issue 4).
3. **Private contact details removed:** John Moniz's workshop phone (p18) and Michael Oldham's e-mail (p41). Websites kept: mpiretattoo.com, microtestlabs.com, and forum names (Texas Custom Irons, Fineline Tattoos). Keep or drop?
4. **Captions changed to fit the web layout:**
   - Moniz p16 caption ("Right: …") actually describes the photos on p17; changed to "From left to right".
   - Moniz p15 says "From top to bottom" under a 2×2 grid (kept, flagged).
   - Andy Johnson p44 caption belongs to the three photos on p45; split into one caption per photo.
   - Oldham power supply: "Left:" dropped because both views are one picture.
5. **Andy Johnson sterilization section** quotes a microbiologist's 2004 e-mail; it carries the same "historical document, check current guidance" note as other health pieces. Her name is printed both "Ensing" and "Ensign" (kept both).
6. **Coloring Contest:** rule 11 promises "an Eikon machine kit" but p51 offers the Green Monster frame kit (both kept). No city printed for winner Cary Aldridge.
7. **Machine Systems poster (pp26–27)** puts springs and binding posts under the electrical system. Kept as printed.
8. **Strong language and spelling quirks** kept as printed in all interviews (each listed in the article's to-do notes).
9. **Imperfect crops:** the Johnny Walker frame photo has a few text fragments in its corners (the text wraps tightly round it in print); the Moniz "Wedge" photo shows a corner of the overlapping photo; a few tube tips, a wing nut and the end of the prize's green base are slightly trimmed.
10. **Back cover ad** (p52) is the Eikon pin-up with nudity. Worth remembering when choosing ad networks.
11. **No cover credit** is printed (the cover is a pin-art toy shaped like a tattoo machine).
