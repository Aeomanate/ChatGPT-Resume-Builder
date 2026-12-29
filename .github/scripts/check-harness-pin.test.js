'use strict';

const assert = require('node:assert/strict');
const test = require('node:test');
const { validateHarnessPin } = require('./check-harness-pin');

const current = 'a'.repeat(40);
const previous = 'b'.repeat(40);

function validOptions(overrides) {
  return Object.assign({
    expectedSha: current,
    gitlinkOutput: '160000 commit ' + current + '\t.harness\n',
    workflowSources: [
      {
        name: 'ci.yml',
        content: 'uses: Aeomanate/Harness-for-free-ChatGPT/.github/workflows/consumer-ci.yml@' + current + '\n',
      },
      {
        name: 'merge-deleter.yml',
        content: 'uses: Aeomanate/Harness-for-free-ChatGPT/.github/workflows/merge-deleter-reusable.yml@' + current + '\n',
      },
    ],
  }, overrides || {});
}

test('accepts a gitlink and every reusable caller pinned to current dev', function () {
  const result = validateHarnessPin(validOptions());
  assert.equal(result.pinnedSha, current);
  assert.deepEqual(result.callers.map((caller) => caller.workflow), ['consumer-ci', 'merge-deleter-reusable']);
});

test('rejects a stale committed submodule gitlink', function () {
  const options = validOptions({
    gitlinkOutput: '160000 commit ' + previous + '\t.harness\n',
  });
  assert.throws(() => validateHarnessPin(options), /gitlink is stale/);
});

test('rejects a missing or non-gitlink Harness path', function () {
  const options = validOptions({ gitlinkOutput: '040000 tree ' + current + '\t.harness\n' });
  assert.throws(() => validateHarnessPin(options), /not a committed submodule gitlink/);
});

test('rejects a stale consumer reusable-workflow caller', function () {
  const options = validOptions({
    workflowSources: [{
      name: 'ci.yml',
      content: 'uses: Aeomanate/Harness-for-free-ChatGPT/.github/workflows/consumer-ci.yml@' + previous,
    }],
  });
  assert.throws(() => validateHarnessPin(options), /workflow callers must all use current dev/);
});

test('rejects a stale merge-deleter reusable-workflow caller', function () {
  const options = validOptions({
    workflowSources: [
      {
        name: 'ci.yml',
        content: 'uses: Aeomanate/Harness-for-free-ChatGPT/.github/workflows/consumer-ci.yml@' + current,
      },
      {
        name: 'merge-deleter.yml',
        content: 'uses: Aeomanate/Harness-for-free-ChatGPT/.github/workflows/merge-deleter-reusable.yml@' + previous,
      },
    ],
  });
  assert.throws(() => validateHarnessPin(options), /workflow callers must all use current dev/);
});

test('requires exactly one consumer CI caller', function () {
  const options = validOptions({
    workflowSources: [{
      name: 'ci.yml',
      content: [
        'uses: Aeomanate/Harness-for-free-ChatGPT/.github/workflows/consumer-ci.yml@' + current,
        'uses: Aeomanate/Harness-for-free-ChatGPT/.github/workflows/consumer-ci.yml@' + current,
      ].join('\n'),
    }],
  });
  assert.throws(() => validateHarnessPin(options), /exactly one consumer-ci caller/);
});

test('ignores commented-out examples and rejects a missing live consumer caller', function () {
  const options = validOptions({
    workflowSources: [{
      name: 'ci.yml',
      content: '# uses: Aeomanate/Harness-for-free-ChatGPT/.github/workflows/consumer-ci.yml@' + current,
    }],
  });
  assert.throws(() => validateHarnessPin(options), /exactly one consumer-ci caller/);
});

test('rejects malformed current Harness revisions', function () {
  const options = validOptions({ expectedSha: '1.23.0' });
  assert.throws(() => validateHarnessPin(options), /full lowercase 40-character SHA/);
});
