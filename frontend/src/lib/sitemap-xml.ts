import type { SitemapEntry } from './sitemap-builder';

const esc = (v: string) =>
  v.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

const day = (d: Date) => d.toISOString().split('T')[0];

export function renderUrlset(entries: SitemapEntry[]): string {
  const rows = entries
    .map((e) => `  <url>\n    <loc>${esc(e.url)}</loc>\n    <lastmod>${day(e.lastModified)}</lastmod>\n  </url>`)
    .join('\n');
  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${rows}\n</urlset>\n`;
}

export function renderIndex(children: { loc: string; lastModified: Date }[]): string {
  const rows = children
    .map((c) => `  <sitemap>\n    <loc>${esc(c.loc)}</loc>\n    <lastmod>${day(c.lastModified)}</lastmod>\n  </sitemap>`)
    .join('\n');
  return `<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${rows}\n</sitemapindex>\n`;
}

export const XML_HEADERS = {
  'Content-Type': 'application/xml; charset=utf-8',
  // Served at request time (no database access during the build) and cached by
  // the CDN for an hour; a failed run is never cached.
  'Cache-Control': 'public, s-maxage=21600, stale-while-revalidate=86400',
};
