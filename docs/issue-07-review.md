# Issue 7 (September 2006): ready for review

Extracted 2026-10-22 while Mike was away. Same pipeline as Issues 3–6 (brief: `working/briefs/issue-07-extraction.md`). Printed page = PDF page; contents and masthead on PDF p6, editorial on p7. No design changes.

## What's in
- 18 pages in `src/content/articles/07/`:
  - Editorial, How Much Power Is Your Machine Using?, Needle Making (three 11-step photo stories)
  - 5 Readers' Machines (Goriri, Bad Brass, S. Reed, Jacky Beaugeois, Brad Dawe)
  - The Connection (Dietzel vs Melroy), Machine Measurements, Machine Force
  - Cut-Back Machine Frame, Customize Your Coils, Keone Nunes interview, Bill Baker Finally Retires
  - Tattoo Machine Set-up Basics, What Happened? ("Imagine a World Without Stencil Machines"), Coloring Contest
- 117 photos and diagrams in `public/issues/07/img/` (crop specs `working/crops/issue-07-a.json`, `-b.json`).
- Credits and tagline ("The beautiful thing about buying collector tattoo machines is, you never paid too much... you just bought early.") in `src/content/issues/07.md`.
- Teaser (readable before release): the Keone Nunes interview.
- 7 ads cut to `public/issues/07/ads/`, **not placed**. All are Eikon's own. PDF p4 (needles and soldering supplies) was missing from `docs/ads.md` and has been added.
- Checked in the browser: all pages and `/coming-soon/07/` load, every image is present, numbering matches the contents page, no sideways scrolling on phones, side photos read cleanly.

## Decisions to confirm
1. **Explicit photos left out (Customize Your Coils).** The magazine pile on p30 includes a topless cover, and the step-7 photo on p32 is a page of hardcore video ads. Neither was cut; the step-7 caption is kept as text. Add them back, perhaps cropped?
2. **Keone Nunes health note.** He describes handing used, blood-contaminated materials back to the client. A "historical, not current practice" note was added. Keep it?
3. **Titles follow the printed headlines,** not the contents page:
   - "The Connection"
   - "Force, Stroke Length, Armature Bar Weight"
   - "Cut-Back Machine Frame"
   - "Give Your Coils the Look You Like to Look At"
   - "Tattoo Machine Set-up Basics"
   - What Happened? takes its title from the contents line.
4. **Made-up section labels:** "Power", "Cut Back", "Feature". These pages have no printed department label.
5. **Bill Baker Finally Retires** has no byline, but it's first-person and the caption says "Baker", so it's credited to Bill Baker.
6. **Readers' Machines:**
   - Bad Brass and Brad Dawe have no place printed.
   - The "Crop Circle" photo is given to Bad Brass.
   - The Beaugeois entry was submitted by Clement Demers.
7. **Cover credit:** the masthead says "The usual rubbish, but with influence from: Front Cover: Robert Crumb, then Filip Leu". Credit it like that?
8. **Needle Making:** the repeated tools/flux/clean-up photos are shown once, with each 11-step sequence in full.
9. **Interview attribution:** one Keone Nunes turn on p38 reads like Bill's question but is typeset as Keone's answer; it's kept as typeset.
10. **Typos kept as printed** and flagged: for example "its becoming", "decribe", "Kuaii style", "Tazmanian devils", "Zanadu" (Issue 6 had "Xanadu").
