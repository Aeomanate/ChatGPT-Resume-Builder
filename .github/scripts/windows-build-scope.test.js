'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const { classifyChangedFiles, isWindowsBuildPath } = require('./windows-build-scope');

test('requires Windows build for any resume-generator input', function () {
  const result = classifyChangedFiles([{ filename: 'AeoCurResumeBuilder/definitions/content.json' }]);
  assert.equal(result.required, true);
  assert.deepEqual(result.matchingPaths, ['AeoCurResumeBuilder/definitions/content.json']);
});

test('requires Windows build when the CI entrypoint changes', function () {
  assert.equal(isWindowsBuildPath('.github/workflows/ci.yml'), true);
});

test('skips Windows build for task and documentation-only changes', function () {
  const result = classifyChangedFiles([
    { filename: '.ai/tasks/11-single-consumer-ci-entrypoint/README.md' },
    { filename: 'README.md' },
    { filename: '.github/scripts/cleanup-integrated-branches.test.js' },
  ]);
  assert.equal(result.required, false);
  assert.deepEqual(result.matchingPaths, []);
});

test('checks both sides of a rename', function () {
  const result = classifyChangedFiles([{
    filename: 'docs/resume-build-notes.md',
    previous_filename: 'AeoCurResumeBuilder/definitions/content.json',
  }]);
  assert.equal(result.required, true);
  assert.deepEqual(result.matchingPaths, ['AeoCurResumeBuilder/definitions/content.json']);
});

test('requires Windows build when a file is renamed into the generator tree', function () {
  const result = classifyChangedFiles([{
    filename: 'AeoCurResumeBuilder/new-generator-module.py',
    previous_filename: 'scripts/new-generator-module.py',
  }]);
  assert.equal(result.required, true);
});

test('accepts an empty changed-file list as no build inputs', function () {
  const result = classifyChangedFiles([]);
  assert.equal(result.required, false);
  assert.deepEqual(result.inspectedPaths, []);
});

test('fails closed when the GitHub 3,000-file response limit is reached', function () {
  const cappedFiles = Array.from({ length: 3000 }, function (_, index) {
    return { filename: 'docs/file-' + index + '.md' };
  });
  assert.throws(() => classifyChangedFiles(cappedFiles), /3,000-file API limit/);
});

test('rejects a missing or malformed changed-file list', function () {
  assert.throws(() => classifyChangedFiles(undefined), /must be an array/);
  assert.throws(() => classifyChangedFiles([null]), /valid filename/);
  assert.throws(() => classifyChangedFiles([{}]), /valid filename/);
  assert.throws(() => classifyChangedFiles([{ filename: 'README.md', previous_filename: 42 }]), /previous filename/);
  assert.throws(() => classifyChangedFiles(['']), /is empty/);
});

test('Windows job skips only on an explicit false classifier output', function () {
  const workflowPath = path.join(__dirname, '../workflows/ci.yml');
  const workflow = fs.readFileSync(workflowPath, 'utf8');
  assert.match(workflow, /needs\.windows-build-scope\.outputs\.required != 'false'/);
  assert.match(workflow, /needs\.windows-build-scope\.result != 'success'/);
});
