import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

// One entry per print issue. `released` gates the monthly roll-out:
// unreleased issues show in the home stack face down.
const issues = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/issues' }),
  schema: z.object({
    number: z.number().int(),
    title: z.string(),
    season: z.string(),
    releaseDate: z.coerce.date(),
    released: z.boolean().default(false),
    // Review site: show this unreleased issue as coming soon (band on its cover, archive and
    // menu open its coming-soon page; MENU › Preview opens the issue). Rolled out Issue 2 first.
    comingSoon: z.boolean().default(false),
    cover: z.string().optional(),
    tagline: z.string().optional(),
    // The other three covers, shown with the front cover in the carousel at the end of
    // the issue page's contents list.
    insideFront: z.object({ src: z.string(), alt: z.string(), who: z.string() }).optional(),
    insideBack: z.object({ src: z.string(), alt: z.string() }).optional(),
    backCover: z.object({ src: z.string(), alt: z.string(), who: z.string() }).optional(),
    credits: z.array(z.object({ role: z.string(), names: z.string() })).default([]),
    // Art over the "In this issue" list, from the print contents page (Issue 1: the boy
    // from p3). With it, the tagline moves from the header into a black bar under the art.
    contentsArt: z.object({ src: z.string(), alt: z.string(), width: z.number(), height: z.number() }).optional(),
    todo: z.array(z.string()).default([]),
  }),
});

// One entry per article, in a folder per issue (articles/01/green-monster.md).
const articles = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/articles' }),
  schema: z.object({
    issue: z.number().int(),
    title: z.string(),
    // The topic under a department title, as the contents pages print it
    // ("Tattooing, What Happened?" then "Cutback Machines").
    subtitle: z.string().optional(),
    section: z.string(),
    author: z.string().optional(),
    question: z.string(),
    order: z.number().int(),
    printPages: z.string(),
    pdfPages: z.string().optional(),
    // Pull quote repeats body text, so it lives here and is drawn as decoration
    // (aria-hidden) instead of being duplicated in the article for reader mode.
    pullquote: z.string().optional(),
    // Shown above the article, e.g. "historical, not current health advice".
    note: z.string().optional(),
    // Things the extraction couldn't settle; cleared once checked against print.
    todo: z.array(z.string()).default([]),
    // Readable before its issue is released (the coming-soon page links to it).
    teaser: z.boolean().default(false),
    // Words on the coming-soon page's "Read a story now: … →" button, when the title
    // doesn't read well there (Mike edits these). Without it, the full title is used.
    teaserLabel: z.string().optional(),
    // Print set the opening paragraph larger and bold: echo it (+12%, bold).
    lead: z.boolean().default(false),
    // Extra contents lines under the title, as print lists them (Readers' Machines:
    // one line per machine). Each jumps to its heading on the article page.
    contentsLines: z.array(z.object({ title: z.string(), anchor: z.string() })).optional(),
    // Extra rows under this story in the contents and the menu, each linking to a section
    // of the article (Issue 1: the forum pages at the end of the Interview).
    contentsRows: z.array(z.object({ title: z.string(), anchor: z.string(), cta: z.string().optional() })).optional(),
    // Editorial only: the small print sidebar beside the editorial (Issue 1: the letters
    // policy) and an optional tick-box quiz from the same sidebar.
    sidenote: z.object({
      text: z.string(),
      quiz: z.object({
        question: z.string(),
        options: z.array(z.object({ label: z.string(), reply: z.string() })),
        hand: z.string().optional(),
      }).optional(),
    }).optional(),
  }),
});

export const collections = { issues, articles };
