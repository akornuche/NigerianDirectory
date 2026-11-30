#!/usr/bin/env node
/**
 * Google re-indexing from the command line: Search Console + Indexing API.
 *
 *   node tools/content/google_index.mjs check                 # credentials work? lists sitemaps
 *   node tools/content/google_index.mjs sitemap               # resubmit sitemap.xml
 *   node tools/content/google_index.mjs inspect <url>...      # is it indexed? last crawl? why not?
 *   node tools/content/google_index.mjs notify <url>...       # Indexing API URL_UPDATED
 *   node tools/content/google_index.mjs all --file urls.txt   # notify + sitemap + inspect
 *
 * Credentials: a Google Cloud service account key (JSON), given as either
 *   GOOGLE_SERVICE_ACCOUNT_JSON   the JSON itself, or base64 of it, or
 *   GOOGLE_APPLICATION_CREDENTIALS  a path to the JSON file.
 * The service account's email must be added in Search Console (Settings >
 * Users and permissions) as an OWNER of the property; the Indexing API
 * refuses anything less, and sitemap submission needs at least Full access.
 * Enable "Google Search Console API" and "Web Search Indexing API" in the
 * Google Cloud project the key belongs to.
 *
 * Property: GSC_SITE (default sc-domain:nigeriandirectory.com.ng). Use the
 * exact property string Search Console shows, e.g. https://www.nigeriandirectory.com.ng/
 * for a URL-prefix property.
 *
 * About "notify": Google documents the Indexing API for pages with JobPosting
 * or BroadcastEvent markup only. For other pages it accepts the call (and
 * counts it against a 200/day default quota) but may ignore it. It is a
 * nudge, not a guarantee: the reliable signals are the sitemap lastmod (bumped
 * by load_profiles.mjs), sitemap resubmission and "Request indexing" in the
 * Search Console UI. "inspect" tells you what actually happened.
 *
 * No dependencies: the service-account JWT is signed with node:crypto.
 */
import crypto from 'node:crypto';
import fs from 'node:fs';

const SITE = process.env.GSC_SITE || 'sc-domain:nigeriandirectory.com.ng';
const SITE_URL = (process.env.SITE_URL || 'https://www.nigeriandirectory.com.ng').replace(/\/$/, '');
const SCOPES = {
  webmasters: 'https://www.googleapis.com/auth/webmasters',
  indexing: 'https://www.googleapis.com/auth/indexing',
};

function loadKey() {
  let raw = process.env.GOOGLE_SERVICE_ACCOUNT_JSON;
  if (!raw && process.env.GOOGLE_APPLICATION_CREDENTIALS) {
    raw = fs.readFileSync(process.env.GOOGLE_APPLICATION_CREDENTIALS, 'utf8');
  }
  if (!raw) {
    console.error('No Google credentials: set GOOGLE_SERVICE_ACCOUNT_JSON (JSON or base64) or GOOGLE_APPLICATION_CREDENTIALS (file path).');
    process.exit(2);
  }
  raw = raw.trim();
  if (!raw.startsWith('{')) raw = Buffer.from(raw, 'base64').toString('utf8');
  const key = JSON.parse(raw);
  if (!key.client_email || !key.private_key) throw new Error('service account JSON needs client_email and private_key');
  return key;
}

const b64url = (v) => Buffer.from(typeof v === 'string' ? v : JSON.stringify(v)).toString('base64url');
const tokens = {};

async function token(scope) {
  if (tokens[scope]) return tokens[scope];
  const key = loadKey();
  const now = Math.floor(Date.now() / 1000);
  const unsigned = `${b64url({ alg: 'RS256', typ: 'JWT' })}.${b64url({
    iss: key.client_email, scope, aud: 'https://oauth2.googleapis.com/token', iat: now, exp: now + 3600,
  })}`;
  const sig = crypto.createSign('RSA-SHA256').update(unsigned).sign(key.private_key).toString('base64url');
  const res = await fetch('https://oauth2.googleapis.com/token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer', assertion: `${unsigned}.${sig}` }),
  });
  const body = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(`token: HTTP ${res.status} ${body.error || ''} ${body.error_description || ''}`.trim());
  tokens[scope] = body.access_token;
  return body.access_token;
}

async function call(scope, method, url, payload) {
  const res = await fetch(url, {
    method,
    headers: { Authorization: `Bearer ${await token(scope)}`, ...(payload ? { 'Content-Type': 'application/json' } : {}) },
    body: payload ? JSON.stringify(payload) : undefined,
  });
  const text = await res.text();
  let body;
  try { body = text ? JSON.parse(text) : {}; } catch { body = { raw: text }; }
  return { ok: res.ok, status: res.status, body };
}

const site = encodeURIComponent(SITE);
const why = (r) => r.body?.error?.message || JSON.stringify(r.body).slice(0, 200);

async function check() {
  const r = await call(SCOPES.webmasters, 'GET', `https://www.googleapis.com/webmasters/v3/sites/${site}/sitemaps`);
  if (!r.ok) {
    console.log(`FAIL ${SITE}: HTTP ${r.status} ${why(r)}`);
    console.log('  If 403: add the service account email as an Owner of this property in Search Console, and check GSC_SITE.');
    return false;
  }
  console.log(`OK   credentials can read ${SITE}`);
  for (const s of r.body.sitemap || []) {
    console.log(`     ${s.path}  last submitted ${s.lastSubmitted || '-'}  last downloaded ${s.lastDownloaded || '-'}  errors ${s.errors || 0}`);
  }
  return true;
}

async function sitemap() {
  const feed = `${SITE_URL}/sitemap.xml`;
  const r = await call(SCOPES.webmasters, 'PUT', `https://www.googleapis.com/webmasters/v3/sites/${site}/sitemaps/${encodeURIComponent(feed)}`);
  console.log(r.ok ? `OK   sitemap resubmitted: ${feed}` : `FAIL sitemap: HTTP ${r.status} ${why(r)}`);
  return r.ok;
}

async function notify(urls) {
  let ok = true;
  for (const url of urls) {
    const r = await call(SCOPES.indexing, 'POST', 'https://indexing.googleapis.com/v3/urlNotifications:publish', { url, type: 'URL_UPDATED' });
    ok &&= r.ok;
    console.log(r.ok ? `OK   notified ${url}` : `FAIL notify ${url}: HTTP ${r.status} ${why(r)}`);
    if (r.status === 429) { console.log('     daily Indexing API quota reached; continue tomorrow'); break; }
  }
  return ok;
}

async function inspect(urls) {
  let ok = true;
  for (const url of urls) {
    const r = await call(SCOPES.webmasters, 'POST', 'https://searchconsole.googleapis.com/v1/urlInspection/index:inspect',
      { inspectionUrl: url, siteUrl: SITE });
    if (!r.ok) { ok = false; console.log(`FAIL inspect ${url}: HTTP ${r.status} ${why(r)}`); continue; }
    const s = r.body.inspectionResult?.indexStatusResult || {};
    console.log(`${(s.verdict || '?').padEnd(8)} ${s.coverageState || '-'} | crawled ${s.lastCrawlTime || 'never'} | ` +
      `robots ${s.robotsTxtState || '-'} | indexing ${s.indexingState || '-'} | fetch ${s.pageFetchState || '-'} | ${url}`);
  }
  return ok;
}

function urlArgs(args) {
  const i = args.indexOf('--file');
  const urls = args.filter((a, j) => i < 0 || (j !== i && j !== i + 1));
  if (i >= 0) {
    urls.push(...fs.readFileSync(args[i + 1], 'utf8').split('\n').map((l) => l.trim()).filter((l) => l && !l.startsWith('#')));
  }
  if (!urls.length) { console.error('give URLs or --file urls.txt'); process.exit(2); }
  return urls;
}

const [cmd, ...rest] = process.argv.slice(2);
try {
  let ok;
  if (cmd === 'check') ok = await check();
  else if (cmd === 'sitemap') ok = await sitemap();
  else if (cmd === 'inspect') ok = await inspect(urlArgs(rest));
  else if (cmd === 'notify') ok = await notify(urlArgs(rest));
  else if (cmd === 'all') {
    const urls = urlArgs(rest);
    ok = (await notify(urls)) & (await sitemap()) & (await inspect(urls));
  } else {
    console.error('usage: google_index.mjs check | sitemap | inspect <url>... | notify <url>... | all --file urls.txt');
    process.exit(2);
  }
  process.exit(ok ? 0 : 1);
} catch (e) {
  console.error(`error: ${e.message}`);
  process.exit(1);
}
