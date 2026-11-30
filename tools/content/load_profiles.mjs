#!/usr/bin/env node
/**
 * Load profile files into schools.profile, all in one transaction.
 *
 *   DATABASE_URL=postgres://... node tools/content/load_profiles.mjs backend/database/profiles/261.json [...]
 *   DATABASE_URL_FILE=/path/to/url.txt node tools/content/load_profiles.mjs --dry-run backend/database/profiles/*.json
 *
 * Safety:
 *  - Run tools/content/validate_profile.py first; this script refuses a file
 *    without sections or FAQs, but the full rules live in the validator.
 *  - Each file names its row by "id". If the file also has "name", the row's
 *    current name must contain it (case-insensitive), so a typo in an id cannot
 *    overwrite another institution's page.
 *  - Every UPDATE must hit exactly one row or the whole transaction is rolled back.
 *  - Only {updated, sections, faqs} are stored; "id", "kind" and "name" stay in
 *    the file. updated_at is bumped so the sitemap lastmod changes and search
 *    engines see the page as updated.
 * Uses @neondatabase/serverless from frontend/node_modules (npm ci in frontend first).
 * Behind an HTTPS proxy, run with NODE_USE_ENV_PROXY=1.
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const { neon } = await import(path.join(here, '../../frontend/node_modules/@neondatabase/serverless/index.mjs'));

const args = process.argv.slice(2);
const dryRun = args.includes('--dry-run');
const files = args.filter((a) => a !== '--dry-run');
if (!files.length) {
  console.error('usage: node tools/content/load_profiles.mjs [--dry-run] <profile.json> ...');
  process.exit(2);
}
const url = process.env.DATABASE_URL
  || (process.env.DATABASE_URL_FILE && fs.readFileSync(process.env.DATABASE_URL_FILE, 'utf8').trim());
if (!url) {
  console.error('Set DATABASE_URL or DATABASE_URL_FILE');
  process.exit(2);
}
const sql = neon(url);

const profiles = files.map((f) => {
  const d = JSON.parse(fs.readFileSync(f, 'utf8'));
  if (!Number.isInteger(d.id)) throw new Error(`${f}: "id" must be an integer`);
  if (!d.sections?.length || !d.faqs?.length) throw new Error(`${f}: needs sections and faqs`);
  return { file: f, id: d.id, name: d.name || null, body: { updated: d.updated, sections: d.sections, faqs: d.faqs } };
});

const ids = profiles.map((p) => p.id);
const rows = await sql.query('SELECT id, name FROM schools WHERE id = ANY($1::int[])', [ids]);
const byId = new Map(rows.map((r) => [r.id, r.name]));
let bad = 0;
for (const p of profiles) {
  const current = byId.get(p.id);
  if (!current) { console.error(`${p.file}: no schools row with id ${p.id}`); bad++; continue; }
  if (p.name && !current.toLowerCase().includes(p.name.toLowerCase())) {
    console.error(`${p.file}: id ${p.id} is "${current}", not "${p.name}"`); bad++; continue;
  }
  console.log(`${dryRun ? 'would load' : 'loading'} ${p.id} ${current}`);
}
if (bad) process.exit(1);
if (dryRun) process.exit(0);

const results = await sql.transaction(profiles.map((p) => sql.query(
  'UPDATE schools SET profile = $1::jsonb, updated_at = now() WHERE id = $2 RETURNING id',
  [JSON.stringify(p.body), p.id],
)));
const hit = results.filter((r) => r.length === 1).length;
if (hit !== profiles.length) {
  console.error(`expected ${profiles.length} rows updated, got ${hit}`);
  process.exit(1);
}
console.log(`ok: ${hit} profiles loaded in one transaction`);
