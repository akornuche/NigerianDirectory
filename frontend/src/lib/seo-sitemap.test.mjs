import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import path from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
import ts from 'typescript';

const directory = path.dirname(fileURLToPath(import.meta.url));

async function loadTypeScriptModule(fileName) {
  const source = await readFile(path.join(directory, fileName), 'utf8');
  const { outputText } = ts.transpileModule(source, {
    compilerOptions: { module: ts.ModuleKind.ESNext },
  });
  return import(`data:text/javascript,${encodeURIComponent(outputText)}`);
}

const { pageTitle } = await loadTypeScriptModule('seo.ts');
const { stateSlugsFromIndexableListings } = await loadTypeScriptModule('sitemap-utils.ts');

test('pageTitle strips a stored brand suffix and uses the fallback for blank input', () => {
  assert.equal(pageTitle('University Name | NigerianDirectory', 'Fallback'), 'University Name');
  assert.equal(pageTitle('  ', 'Fallback'), 'Fallback');
});

test('state sitemap slugs include only unique states from the supplied listings', () => {
  assert.deepEqual(
    stateSlugsFromIndexableListings([
      { state: 'lagos' },
      { state: 'kaduna' },
      { state: 'lagos' },
    ]),
    ['lagos', 'kaduna'],
  );
  assert.deepEqual(stateSlugsFromIndexableListings([]), []);
});

const { renderUrlset, renderIndex } = await loadTypeScriptModule('sitemap-xml.ts');

test('urlset escapes URLs and writes a date-only lastmod', () => {
  const xml = renderUrlset([{ url: 'https://x.test/a?b=1&c=2', lastModified: new Date('2026-12-10T10:33:49Z') }]);
  assert.match(xml, /<urlset /);
  assert.ok(xml.includes('<loc>https://x.test/a?b=1&amp;c=2</loc>'));
  assert.ok(xml.includes('<lastmod>2026-12-10</lastmod>'));
});

test('sitemap index lists children', () => {
  const xml = renderIndex([{ loc: 'https://x.test/sitemap-schools.xml', lastModified: new Date('2026-12-01') }]);
  assert.match(xml, /<sitemapindex /);
  assert.ok(xml.includes('<loc>https://x.test/sitemap-schools.xml</loc>'));
});
