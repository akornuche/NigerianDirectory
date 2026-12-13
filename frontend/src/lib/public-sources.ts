/**
 * Sources shown to readers. Wikipedia and Wikidata are research leads, never
 * public sources (documents/CONTENT_PLAYBOOK.md section 5.1a), so they are
 * removed here wherever a stored source list is rendered. The stored data is
 * left alone; admins still see every source.
 */
const LEAD_ONLY = /(^|\.)(wikipedia|wikidata|wikimedia|wikiwand)\.(org|com)$/i;

export function isLeadOnlySource(source: { url?: string; type?: string }): boolean {
  if (source.type && /^(wikipedia|wikidata)$/i.test(source.type)) return true;
  try {
    return LEAD_ONLY.test(new URL(source.url || '').hostname);
  } catch {
    return false;
  }
}

export function publicSources<T extends { url?: string; type?: string }>(sources?: T[] | null): T[] {
  return (sources || []).filter((s) => s && s.url && !isLeadOnlySource(s));
}
