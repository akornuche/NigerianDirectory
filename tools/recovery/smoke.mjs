#!/usr/bin/env node
// Post-deployment smoke test (guide §12.2). Read-only GETs, polite pace.
// Usage: node tools/recovery/smoke.mjs [baseUrl]
// Checks, per sampled URL: status, redirect hops, canonical, robots, sitemap
// membership. Exit code 1 if any check fails.
const BASE = (process.argv[2] || 'https://www.nigeriandirectory.com.ng').replace(/\/$/, '');
const UA = 'Mozilla/5.0 (compatible; NDSmoke/1.0)';
const get = (u) => fetch(u, { redirect: 'manual', headers: { 'user-agent': UA } });

async function final(u) {
  let hops = 0, r;
  for (; hops < 6; hops++) {
    r = await get(u);
    if (r.status >= 300 && r.status < 400) u = new URL(r.headers.get('location'), u).href; else break;
  }
  return { r, hops, url: u };
}
const tag = (html, re) => (html.match(re) || [])[1] || '';

// /sitemap.xml is an index; read every child and report counts per file.
const locs = async (u) => [...(await (await get(u)).text()).matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
const children = await locs(`${BASE}/sitemap.xml`);
const urls = [];
for (const c of children) {
  const l = c.endsWith('.xml') ? await locs(c) : [];
  console.log(`sitemap    ${l.length} URLs  ${c}`);
  urls.push(...(l.length ? l : []));
}
if (!children.length) { console.log('  FAIL empty sitemap index'); process.exit(1); }
const pick = (re, n) => urls.filter((u) => re.test(u)).slice(0, n);
const sample = [
  [BASE + '/', 'home'],
  ...pick(/\/education\/universities\/[^/]+\/[^/]+\/[^/]+\/$/, 3).map((u) => [u, 'university']),
  ...pick(/\/education\/schools\/[^/]+\/[^/]+\/[^/]+\/$/, 3).map((u) => [u, 'school']),
  ...pick(/\/education\/(schools|universities)\/[^/]+\/$/, 3).map((u) => [u, 'state']),
  ...pick(/\/news\//, 2).map((u) => [u, 'news']),
];
let bad = 0;
const fail = (m) => { bad++; console.log('  FAIL', m); };
for (const [u, kind] of sample) {
  const { r, hops, url } = await final(u);
  const html = r.status === 200 ? await r.text() : '';
  const canon = tag(html, /<link rel="canonical" href="([^"]+)"/);
  const robots = tag(html, /<meta name="robots" content="([^"]+)"/);
  console.log(`${kind.padEnd(10)} ${r.status} hops=${hops} ${u}`);
  if (r.status !== 200) fail('status');
  if (hops > 0) fail('sitemap URL redirects');
  if (canon !== url) fail(`canonical ${canon}`);
  if (/noindex/i.test(robots) || /noindex/i.test(r.headers.get('x-robots-tag') || '')) fail('noindex on a sitemap URL');
  if (kind === 'school' && /\/education\/universities\//.test(html.replace(/<nav[\s\S]*?<\/nav>/g, '').match(/href="[^"]*\/education\/universities\/[^"]*\/[^"]*\/[^"]*"/g)?.join('') || '')) { /* informational */ }
  await new Promise((s) => setTimeout(s, 300));
}
// Taxonomy (guide 6.1/12.2): every link on a school state page must resolve
// with 200. A university listed there answers 308 (it lives under /universities/).
for (const u of pick(/\/education\/schools\/[^/]+\/$/, 5)) {
  const html = await (await get(u)).text();
  const links = [...new Set(html.match(/href="\/education\/schools\/[^"]+\/[^"]+\/[^"]+\/"/g) || [])].map((h) => h.slice(6, -1));
  let redirecting = 0;
  for (const l of links) { if ((await get(BASE + l)).status !== 200) redirecting++; await new Promise((s) => setTimeout(s, 150)); }
  console.log(`taxonomy   ${u} links=${links.length} redirecting=${redirecting}`);
  if (redirecting) fail(`${redirecting} school-page link(s) point at a redirecting (university) URL`);
}
// Deleted page keeps a true 4xx.
const gone = await get(`${BASE}/education/schools/lagos/nowhere/does-not-exist/`);
console.log(`unknown    ${gone.status}`); if (![404, 410].includes(gone.status)) fail('unknown URL must be 404/410');
console.log(bad ? `\n${bad} failure(s)` : '\nall checks passed');
process.exit(bad ? 1 : 0);
