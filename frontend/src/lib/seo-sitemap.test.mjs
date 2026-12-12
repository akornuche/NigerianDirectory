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
