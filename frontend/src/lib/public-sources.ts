/**
 * Sources shown to readers.
 *
 * Wikipedia and its sister projects may be cited, but only once, in the
 * reference list at the foot of a page, never named in the body text
 * (documents/CONTENT_PLAYBOOK.md section 5.1a). This helper removes empty and
 * duplicate entries and puts official and press sources ahead of the
 * encyclopedia ones, so the institution's own pages lead the list.
 */
const ENCYCLOPEDIA = /(^|\.)(wikipedia|wikidata|wikimedia|wikiwand)\.(org|com)$/i;

export function isEncyclopediaSource(source: { url?: string; type?: string }): boolean {
  if (source.type && /^(wikipedia|wikidata)$/i.test(source.type)) return true;
  try {
    return ENCYCLOPEDIA.test(new URL(source.url || '').hostname);
  } catch {
    return false;
  }
}

function key(url: string): string {
  return url.trim().replace(/^https?:\/\/(www\.)?/i, '').replace(/[#?].*$/, '').replace(/\/+$/, '').toLowerCase();
}

export function publicSources<T extends { url?: string; type?: string }>(sources?: T[] | null): T[] {
  const seen = new Set<string>();
  const unique = (sources || []).filter((s) => {
    if (!s || !s.url) return false;
    const k = key(s.url);
    if (seen.has(k)) return false;
    seen.add(k);
    return true;
  });
  return [...unique.filter((s) => !isEncyclopediaSource(s)), ...unique.filter((s) => isEncyclopediaSource(s))];
}
