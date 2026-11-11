# Issue 4 (November 2003): ready for review

Extracted 2026-10-22 while Mike was busy. Same pipeline as Issues 2 and 3 (brief: `working/briefs/issue-04-extraction.md`). No design changes.

## What's in
- 17 pages in `src/content/articles/04/`:
  - Editorial, Green Monster, Soba interview, Frame Geometry
  - Capacitor Basics, Hotrod: pre-wired capacitors, "Capacitors: May the Force Remain With You", Sailor Jerry Collins: Machine Builder
  - 3 Readers' Machines (Kurt Wiscombe, Doc Forest, William Rafti's Cyberswash)
  - Shop Space (P.S.C. Tattoo renovation), What Happened?, Jay Decator interview, What's Your Problem?, Classifieds, Coloring Contest
- 59 photos and diagrams in `public/issues/04/img/` (crop specs `working/crops/issue-04-a.json`, `-b.json`).
- Credits and tagline ("the future of tattooing isn't what it used to be.") in `src/content/issues/04.md`.
- Teaser (readable before release): the Soba interview.
- 16 ads cut to `public/issues/04/ads/`, **not placed** (waiting on the ad-format review). This includes the Eikon repair ad under the classifieds and two half-page pairs (Eikon stickers + $2 capacitor; Abrasions + Metamorphic Tattoo).
- Checked in the browser: all pages load, every image is present, numbering matches the contents page, no sideways scrolling on phones.

## Layout fix made while checking (affects all issues)
- Side-floated photos could stack beside each other or squeeze a photo grid into a narrow gap (Shop Space). Now each side photo starts below the previous one on its side, and photo grids always start below any side photo. This only changes layouts that were broken; Issues 2 and 3 pages are otherwise unchanged.

## Decisions to confirm
1. **Yoda illustration (print p27).** The "Capacitors: May the Force Remain With You" title art is a Star Wars Yoda drawing. It's placed, but it's a third-party character: keep it or drop it?
2. **Three pieces aren't on the contents page:** Capacitor Basics (p22), Capacitors (p27) and Sailor Jerry Collins (pp28–29). Each got its own page and a made-up section label. Merge them, or rename the labels?
3. **Made-up titles:**
   - "The Dual Coil Machine Is Here to Stay" for What Happened?, from the contents line.
   - "Jay Decator, Machine Builder".
4. **Private contact details removed:**
   - Every address, phone and email in the classifieds and the Contacts box (PSC, Soba, Workhorse Irons, Jay Decator, Kurt Wiscombe).
   - Websites kept (reaperzripperz, sixonesix, workhorseirons, passage.ws, docforest.com, tattoo.net.nz). Most are probably dead: keep or drop?
   - The shop's 2003 phone number is painted on the window in the storefront photo; it's left in.
5. **Possible print errors, kept as printed and flagged:**
   - Hotrod step 9 says "top binding post", but the photo is the back one.
   - The Green Monster back spring is 1/4" (maybe 1 1/4").
   - Rafti's "15.4 W" (the maths gives about 5.4 W).
   - Assorted typos in the Soba and Jay Decator interviews.
6. **Soba, p17:** the "Rusto" photo seems to carry an engraved "A. Cain 2003". Check the caption.
7. **Strong language** in the Soba and Jay Decator interviews is kept as printed.
8. **Shop Space caption:** changed to "Dave's work area (left) and Marnie's work area (right)" to fit the side-by-side layout. Print says "(above)".
9. **No cover credit** is printed (woodburned machine on a log slice). The contents art is signed "DMZ".
10. **No letters page** in this issue.
