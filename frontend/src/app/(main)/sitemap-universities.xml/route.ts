import { buildSitemapGroups } from '@/lib/sitemap-builder';
import { renderUrlset, XML_HEADERS } from '@/lib/sitemap-xml';

export const dynamic = 'force-dynamic';

export async function GET() {
  try {
    const groups = await buildSitemapGroups();
    return new Response(renderUrlset(groups.universities), { status: 200, headers: XML_HEADERS });
  } catch (error) {
    console.error('sitemap-universities error:', error);
    return new Response('Unable to generate sitemap', { status: 500, headers: { 'Cache-Control': 'no-store' } });
  }
}
