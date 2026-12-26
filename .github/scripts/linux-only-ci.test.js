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
  assert.match(workflow, /consumer-ci\\.yml@stable/);
  assert.match(workflow, /pull_request:\\s+types: \\[opened, synchronize, reopened, ready_for_review\\]/);
  assert.match(workflow, /push:\\s+branches: \\["\\*\\*"\\]/);
  assert.match(workflow, /schedule:\\s+- cron: "17 3 \\* \\* \\*"/);
  assert.match(workflow, /workflow_dispatch:/);
  for (const permission of ['contents', 'pull-requests', 'checks', 'issues', 'actions']) {
    assert.match(workflow, new RegExp('^  ' + permission + ': write$', 'm'));
  }
  assert.match(workflow, /auto-update-pin: \\$\\{\\{ github\\.event_name != 'pull_request' \\}\\}/);
  assert.match(workflow, /pin-update-base: dev/);
  assert.doesNotMatch(workflow, /harness-pin:|latest immutable Harness release pin|same PR branch/);
  assert.match(workflow, /github\\.event_name != 'schedule'[\\s\\S]*github\\.ref != 'refs\\/heads\\/dev'/);
});
