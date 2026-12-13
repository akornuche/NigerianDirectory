import { neon } from '@neondatabase/serverless';
import { getContent } from '@/lib/content';
import { assessContentQuality } from '@/lib/content-quality';
import { toSlugSegment } from '@/lib/slug';
import { stateSlugsFromIndexableListings } from '@/lib/sitemap-utils';

export interface SitemapEntry {
  url: string;
  lastModified: Date;
  changeFrequency?: 'daily' | 'weekly' | 'monthly' | 'yearly';
  priority?: number;
}

export const BASE_URL = process.env.NEXT_PUBLIC_SITE_URL || 'https://www.nigeriandirectory.com.ng';
const SITE_UPDATED = new Date('2026-10-19');

// Must match the segments the pages link to and the API resolves.
const toSlug = (s: string) => toSlugSegment(s);

export interface SitemapGroups {
  pages: SitemapEntry[];
  universities: SitemapEntry[];
  schools: SitemapEntry[];
  news: SitemapEntry[];
}

/**
 * One query set, four sitemaps grouped by content type (guide 10.1-10.2). Only
 * indexable, canonical, 200 URLs are listed. A database error throws, so a
 * route answers 500 (not cached) instead of publishing an empty sitemap.
 */
export async function buildSitemapGroups(): Promise<SitemapGroups> {
  const [schools, universities, blogPosts, newsDays] = await Promise.all([
    getSchools(),
    getUniversities(),
    getBlogPosts(),
    getNewsDays(),
  ]);

  // A listing page changed when a record on it changed, not on a fixed date.
  const latestByState = (rows: { state: string; updated_at: string }[]) => {
    const m = new Map<string, Date>();
    for (const r of rows) {
      if (!r.updated_at) continue;
      const d = new Date(r.updated_at);
      if (!m.has(r.state) || d > m.get(r.state)!) m.set(r.state, d);
    }
    return m;
  };
  const schoolLatest = latestByState(schools);
  const uniLatest = latestByState(universities);
  const latestOf = (m: Map<string, Date>) =>
    Array.from(m.values()).reduce((a, b) => (b > a ? b : a), SITE_UPDATED);

  const staticPages: SitemapEntry[] = [
    { url: `${BASE_URL}/`,                       lastModified: SITE_UPDATED, changeFrequency: 'daily',   priority: 1.0 },
    { url: `${BASE_URL}/education/schools/`,      lastModified: latestOf(schoolLatest), changeFrequency: 'weekly',  priority: 0.9 },
    { url: `${BASE_URL}/education/universities/`, lastModified: latestOf(uniLatest), changeFrequency: 'weekly',  priority: 0.9 },
    { url: `${BASE_URL}/blog/`,                   lastModified: SITE_UPDATED, changeFrequency: 'daily',   priority: 0.8 },
    { url: `${BASE_URL}/about/`,                  lastModified: SITE_UPDATED, changeFrequency: 'monthly', priority: 0.5 },
    { url: `${BASE_URL}/contact/`,                lastModified: SITE_UPDATED, changeFrequency: 'monthly', priority: 0.5 },
    { url: `${BASE_URL}/terms/`,                  lastModified: SITE_UPDATED, changeFrequency: 'yearly',  priority: 0.3 },
    { url: `${BASE_URL}/privacy/`,                lastModified: SITE_UPDATED, changeFrequency: 'yearly',  priority: 0.3 },
  ];

  const schoolStates = stateSlugsFromIndexableListings(schools);
  const universityStates = stateSlugsFromIndexableListings(universities);

  const schoolStatePages = schoolStates.map((s) => ({
    url: `${BASE_URL}/education/schools/${s}/`,
    lastModified: schoolLatest.get(s) ?? SITE_UPDATED, changeFrequency: 'weekly' as const, priority: 0.8,
  }));

  const uniStatePages = universityStates.map((s) => ({
    url: `${BASE_URL}/education/universities/${s}/`,
    lastModified: uniLatest.get(s) ?? SITE_UPDATED, changeFrequency: 'weekly' as const, priority: 0.8,
  }));

  const schoolPages = schools.map((s) => ({
    url: `${BASE_URL}/education/schools/${s.state}/${s.area}/${s.slug}/`,
    lastModified: s.updated_at ? new Date(s.updated_at) : SITE_UPDATED,
    changeFrequency: 'weekly' as const, priority: 0.9,
  }));

  const universityPages = universities.map((u) => ({
    url: `${BASE_URL}/education/universities/${u.state}/${u.city}/${u.slug}/`,
    lastModified: u.updated_at ? new Date(u.updated_at) : SITE_UPDATED,
    changeFrequency: 'weekly' as const, priority: 0.9,
  }));

  const blogPostPages = blogPosts.map((p) => ({
    url: `${BASE_URL}/blog/${p.slug}/`,
    lastModified: new Date(p.publishedAt),
    changeFrequency: 'monthly' as const, priority: 0.7,
  }));

  // The news digest: the archive, each month and each published day.
  const newsPages: SitemapEntry[] = newsDays.length
    ? [
        { url: `${BASE_URL}/news/`, lastModified: new Date(newsDays[0].updated_at), changeFrequency: 'daily', priority: 0.9 },
        ...Array.from(new Set(newsDays.map((d) => d.day.slice(0, 7)))).map((ym) => ({
          url: `${BASE_URL}/news/${ym.slice(0, 4)}/${ym.slice(5, 7)}/`,
          lastModified: new Date(newsDays.find((d) => d.day.startsWith(ym))!.updated_at),
          changeFrequency: 'daily' as const, priority: 0.6,
        })),
        ...newsDays.map((d) => ({
          url: `${BASE_URL}/news/${d.day.slice(0, 4)}/${d.day.slice(5, 7)}/${d.day.slice(8, 10)}/`,
          lastModified: new Date(d.updated_at),
          changeFrequency: 'monthly' as const, priority: 0.7,
        })),
      ]
    : [];

  return {
    pages: [...staticPages, ...schoolStatePages, ...uniStatePages, ...blogPostPages],
    universities: universityPages,
    schools: schoolPages,
    news: newsPages,
  };
}

async function getSchools() {
  const sql = neon(process.env.DATABASE_URL!);
  const rows = await sql`
    SELECT slug, state, area, updated_at,
           enriched_history, enriched_academics,
           enriched_campus_info, enriched_student_life, profile
    FROM schools
    WHERE institution_category = 'school' AND verification_status = 'verified' ORDER BY state, name
  `;
  return rows.filter((r) => assessContentQuality(r, { profileRequired: true }).indexable).map((r) => ({
    slug: r.slug as string,
    state: toSlug(r.state as string),
    area: toSlug((r.area ?? r.state) as string),
    updated_at: r.updated_at as string,
  }));
}

async function getUniversities() {
  const sql = neon(process.env.DATABASE_URL!);
  const rows = await sql`
    SELECT slug, state, city, updated_at,
           enriched_history, enriched_academics,
           enriched_campus_info, enriched_student_life, profile
    FROM schools
    WHERE institution_category = 'university' AND verification_status = 'verified' ORDER BY state, name
  `;
  return rows.filter((r) => assessContentQuality(r).indexable).map((r) => ({
    slug: r.slug as string,
    state: toSlug(r.state as string),
    city: toSlug((r.city ?? r.state) as string),
    updated_at: r.updated_at as string,
  }));
}

async function getBlogPosts() {
  try {
    const posts = await getContent().getAllPosts();
    return posts.map((p) => ({ slug: p.slug, publishedAt: p.publishedAt }));
  } catch { return []; }
}

async function getNewsDays() {
  const sql = neon(process.env.DATABASE_URL!);
  const rows = await sql`
    SELECT TO_CHAR(day, 'YYYY-MM-DD') AS day, updated_at
    FROM news_days WHERE status = 'published' ORDER BY day DESC
  `;
  return rows.map((r) => ({ day: r.day as string, updated_at: r.updated_at as string }));
}
