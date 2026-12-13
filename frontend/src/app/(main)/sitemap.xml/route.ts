import { BASE_URL, buildSitemapGroups, type SitemapEntry } from '@/lib/sitemap-builder';
import { renderIndex, XML_HEADERS } from '@/lib/sitemap-xml';

export const dynamic = 'force-dynamic';

const newest = (entries: SitemapEntry[]) =>
  entries.reduce((a, e) => (e.lastModified > a ? e.lastModified : a), new Date(0));

// The sitemap index (guide 10.2). Submit this one URL in Search Console; the
// children give per-type indexing counts. Empty children are left out.
export async function GET() {
  try {
    const g = await buildSitemapGroups();
    const children = [
      { loc: `${BASE_URL}/sitemap-pages.xml`, entries: g.pages },
      { loc: `${BASE_URL}/sitemap-universities.xml`, entries: g.universities },
      { loc: `${BASE_URL}/sitemap-schools.xml`, entries: g.schools },
      { loc: `${BASE_URL}/sitemap-news.xml`, entries: g.news },
    ]
      .filter((c) => c.entries.length > 0)
      .map((c) => ({ loc: c.loc, lastModified: newest(c.entries) }));
    return new Response(renderIndex(children), { status: 200, headers: XML_HEADERS });
  } catch (error) {
    console.error('sitemap index error:', error);
    return new Response('Unable to generate sitemap', { status: 500, headers: { 'Cache-Control': 'no-store' } });
  }
}
