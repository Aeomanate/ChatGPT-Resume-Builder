'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

test('consumer CI runs the Harness workflow exactly once on Linux', function () {
  const workflow = fs.readFileSync(path.join(__dirname, '../workflows/ci.yml'), 'utf8');
  assert.equal((workflow.match(/uses: Aeomanate\/Harness-for-free-ChatGPT\//g) || []).length, 1);
  assert.match(workflow, /runs-on: ubuntu-latest/);
  assert.match(workflow, /target-artifact-paths:[\s\S]*resume\.docx[\s\S]*resume\.pdf/);
});

test('consumer CI contains no Windows runner or Windows build path', function () {
  const workflow = fs.readFileSync(path.join(__dirname, '../workflows/ci.yml'), 'utf8');
  assert.doesNotMatch(workflow, /windows-latest|windows-build|build\.bat|setup-python/);
});


test('consumer CI grants the current Harness workflow status publication permission', function () {
  const workflow = fs.readFileSync(path.join(__dirname, '../workflows/ci.yml'), 'utf8');
  assert.equal((workflow.match(/^\s+statuses:\s+write$/gm) || []).length, 2);
  assert.doesNotMatch(workflow, /^\s+checks:\s+write$/m);
});


test('consumer index exposes the mandatory sources as preflight-readable links', function () {
  const index = fs.readFileSync(path.join(__dirname, '../../INDEX.md'), 'utf8');
  assert.match(index, /^## Mandatory reading order$/m);
  for (const source of [
    '.harness/INDEX.md',
    '.harness/tools/harness/integration/README.md',
    'README.md',
    'AGENTS.md',
    '.ai/standards/README.md',
    '.ai/workflows/README.md',
  ]) {
    assert.ok(index.includes(`](${source})`), `mandatory source link is missing: ${source}`);
  }
});

test('consumer ignores generated preflight receipts', function () {
  const gitignore = fs.readFileSync(path.join(__dirname, '../../.gitignore'), 'utf8');
  assert.match(gitignore, /^\/snapshot\/$/m);
});
