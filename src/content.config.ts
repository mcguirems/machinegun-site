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
    cover: z.string().optional(),
    tagline: z.string().optional(),
    // The other three covers, shown with the front cover in the carousel at the end of
    // the issue page's contents list.
    insideFront: z.object({ src: z.string(), alt: z.string(), who: z.string() }).optional(),
    insideBack: z.object({ src: z.string(), alt: z.string() }).optional(),
    backCover: z.object({ src: z.string(), alt: z.string(), who: z.string() }).optional(),
    credits: z.array(z.object({ role: z.string(), names: z.string() })).default([]),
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
  }),
});

export const collections = { issues, articles };
