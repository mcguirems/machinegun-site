import { getCollection, type CollectionEntry } from 'astro:content';

export const slugFor = (n: number) => String(n).padStart(2, '0');

// Review build (PUBLIC_REVIEW=1): every issue readable, for sharing with reviewers.
// It hides the "still to check" notes and asks search engines to stay away.
export const reviewBuild = import.meta.env.PUBLIC_REVIEW === '1';

// Local preview and the review build show everything; the live site only builds released issues.
export const showAll = import.meta.env.DEV || reviewBuild;
export const isReleased = (i: CollectionEntry<'issues'>) => showAll || i.data.released;
// Shown as out on the archive and in the menu. In preview and the review build an issue marked
// comingSoon is shown as coming soon (its pages are still built, for MENU › Preview).
export const isOut = (i: CollectionEntry<'issues'>) => i.data.released || (showAll && !i.data.comingSoon);
export const monthYear = new Intl.DateTimeFormat('en', { month: 'long', year: 'numeric', timeZone: 'UTC' });
export const monYear = new Intl.DateTimeFormat('en', { month: 'short', year: 'numeric', timeZone: 'UTC' });

export async function articlesFor(issue: number) {
  return (await getCollection('articles', (a) => a.data.issue === issue)).sort((a, b) => a.data.order - b.data.order);
}

// Article id is "01/green-monster"; the URL slug is the part after the folder.
export const articleSlug = (a: CollectionEntry<'articles'>) => a.id.split('/').pop()!;

// Title plus topic, for places that show one line (menus, pager, page title).
export const fullTitle = ({ data: { title, subtitle } }: CollectionEntry<'articles'>) =>
  !subtitle ? title : /[?!]$/.test(title) ? `${title} ${subtitle}` : `${title}: ${subtitle}`;

const NUMERALS: [number, string][] = [[10, 'X'], [9, 'IX'], [5, 'V'], [4, 'IV'], [1, 'I']];
export function roman(n: number) {
  let out = '';
  for (const [v, s] of NUMERALS) while (n >= v) { out += s; n -= v; }
  return out;
}
