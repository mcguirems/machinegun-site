// Active via markdown.rehypePlugins in astro.config.mjs (uses @astrojs/markdown-remark).
// It tags article paragraphs so the site can echo the print typography without
// adding markup to the Markdown:
//   interviews  -> p.turn-q (interviewer) / p.turn-a (interviewee), from the bold
//                  speaker labels ("**Bill Baker:**", "**BB:**", ...). Only on pages
//                  that have an interviewer label, so ordinary "**Tools:**" lists are left alone.
//   letters     -> p.letter / p.letter-sig / p.letter-reply, per "###" section of a
//                  Letters page: before the italic reader signature is the letter, after
//                  it the editor's reply; a section with no signature is all reply.
//   lead        -> p.lead on the opening paragraph, only when the article's frontmatter
//                  says `lead: true` (set where print set the opening larger and bold).

const INTERVIEWERS = new Set(['Bill Baker', 'BB', 'Bill', 'Stefan D', 'SD']);

const text = (n) => (n.type === 'text' ? n.value : (n.children || []).map(text).join(''));
const elements = (n) => (n.children || []).filter((c) => c.type === 'element');
const addClass = (n, cls) => {
  n.properties ||= {};
  const cur = n.properties.className || [];
  n.properties.className = [...(Array.isArray(cur) ? cur : [cur]), cls];
};
const isP = (n) => n.type === 'element' && n.tagName === 'p';

function speaker(p) {
  const first = elements(p)[0];
  if (!first || first.tagName !== 'strong') return null;
  const label = text(first).trim();
  if (!/:$/.test(label) || !text(p).trim().startsWith(label)) return null;
  return label.replace(/:$/, '').trim();
}

// A paragraph that is nothing but one italic run: a standfirst or a letter signature.
function onlyEm(p) {
  const kids = (p.children || []).filter((c) => !(c.type === 'text' && !c.value.trim()));
  return kids.length === 1 && kids[0].type === 'element' && kids[0].tagName === 'em';
}

export default function rehypePrintStyles() {
  return (tree, file) => {
    const fm = file.data?.astro?.frontmatter || {};
    const nodes = tree.children || [];

    // Interviews
    if (nodes.some((n) => isP(n) && INTERVIEWERS.has(speaker(n)))) {
      let current = null;
      for (const n of nodes) {
        if (n.type !== 'element') continue;
        if (/^h[23]$/.test(n.tagName)) { current = null; continue; }
        if (!isP(n)) continue;
        const who = speaker(n);
        if (who) current = INTERVIEWERS.has(who) ? 'turn-q' : 'turn-a';
        if (current) addClass(n, current);
      }
    }

    // Letters to the Editor
    if (fm.section === 'Letters') {
      const sections = [];
      let cur = null;
      for (const n of nodes) {
        if (n.type === 'element' && n.tagName === 'h3') { cur = []; sections.push(cur); continue; }
        if ((n.type === 'raw' && /<aside/.test(n.value)) || (n.type === 'element' && n.tagName === 'h2')) { cur = null; continue; }
        if (cur && isP(n)) cur.push(n);
      }
      for (const sec of sections) {
        const sig = sec.findIndex(onlyEm);
        sec.forEach((p, i) => addClass(p, sig === -1 || i > sig ? 'letter-reply' : i === sig ? 'letter-sig' : 'letter'));
      }
    }

    // Opening paragraph, where print set it larger and bold
    if (fm.lead) {
      const lead = nodes.find((n) => isP(n) && !onlyEm(n) && !speaker(n));
      if (lead) addClass(lead, 'lead');
    }
  };
}
