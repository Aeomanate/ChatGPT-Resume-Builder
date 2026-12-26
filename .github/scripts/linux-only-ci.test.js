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

test('consumer CI enables automatic stable Harness refresh and scoped stale-PR scans', function () {
  const workflow = fs.readFileSync(path.join(__dirname, '../workflows/ci.yml'), 'utf8');
  assert.ok(workflow.includes('consumer-ci.yml@stable'));
  assert.ok(workflow.includes('types: [opened, synchronize, reopened, ready_for_review]'));
  assert.ok(workflow.includes('branches: ["**"]'));
  assert.ok(workflow.includes('cron: "17 3 * * *"'));
  assert.ok(workflow.includes('workflow_dispatch:'));
  for (const permission of ['contents', 'pull-requests', 'checks', 'issues', 'actions']) {
    assert.ok(workflow.includes('  ' + permission + ': write'));
  }
  assert.ok(workflow.includes("auto-update-pin: ${{ github.event_name != 'pull_request' }}"));
  assert.ok(workflow.includes('pin-update-base: dev'));
  assert.doesNotMatch(workflow, /harness-pin:|latest immutable Harness release pin|same PR branch/);
  assert.ok(workflow.includes("github.event_name != 'schedule' && (github.event_name != 'push' || github.ref != 'refs/heads/dev')"));
});
