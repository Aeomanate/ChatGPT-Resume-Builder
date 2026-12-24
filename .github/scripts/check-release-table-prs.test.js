'use strict';

const assert = require('node:assert/strict');
const test = require('node:test');
const { extractPullRequestNumbers, validateMergedPullRequests } = require('./check-release-table-prs');

function table(firstCell, summary) {
  return [
    '| PR | Change |',
    '|---|---|',
    '| ' + firstCell + ' | ' + summary + ' |',
  ].join('\n');
}

test('accepts merged PR numbers when the release description is an editorial summary', async function () {
  const calls = [];
  const result = await validateMergedPullRequests(
    table('[#52](https://github.com/Aeomanate/ChatGPT-Resume-Builder/pull/52)', 'Avoid unnecessary Windows builds for documentation-only changes'),
    async function (number) {
      calls.push(number);
      return { number, merged_at: '2026-12-24T10:00:00Z', title: 'P1 - Single consumer CI entry point' };
    },
  );
  assert.deepEqual(result, [52]);
  assert.deepEqual(calls, [52]);
});

test('extracts every PR number from the first table content', function () {
  const source = [
    '| PR | Change |',
    '|---|---|',
    '| [#51](https://example.test/51) | A concise summary |',
    '| #52 | A different summary |',
  ].join('\n');
  assert.deepEqual(extractPullRequestNumbers(source), [51, 52]);
});

test('rejects an open PR', async function () {
  await assert.rejects(
    validateMergedPullRequests(table('#12', 'Summary'), async (number) => ({ number, merged_at: null })),
    /PR #12 is not merged/,
  );
});

test('rejects a closed but unmerged PR', async function () {
  await assert.rejects(
    validateMergedPullRequests(table('#13', 'Summary'), async (number) => ({ number, merged_at: null, state: 'closed' })),
    /PR #13 is not merged/,
  );
});

test('rejects a missing PR', async function () {
  await assert.rejects(
    validateMergedPullRequests(table('#14', 'Summary'), async () => null),
    /PR #14 was not found/,
  );
});

test('rejects malformed PR numbers', function () {
  assert.throws(() => extractPullRequestNumbers(table('not-a-number', 'Summary')), /must identify a pull request number/);
  assert.throws(() => extractPullRequestNumbers(table('#0', 'Summary')), /must identify a pull request number/);
});

test('rejects GitHub lookup failures with the PR number', async function () {
  await assert.rejects(
    validateMergedPullRequests(table('#15', 'Summary'), async () => { throw new Error('API unavailable'); }),
    /could not verify PR #15: API unavailable/,
  );
});

test('does not require summaries to match source PR titles or descriptions', async function () {
  const result = await validateMergedPullRequests(
    table('#16', 'Completely rewritten release summary'),
    async (number) => ({ number, merged_at: '2026-12-24T10:00:00Z', title: 'Original PR title', body: 'Original PR body' }),
  );
  assert.deepEqual(result, [16]);
});
