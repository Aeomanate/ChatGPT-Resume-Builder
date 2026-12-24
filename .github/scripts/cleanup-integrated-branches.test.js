'use strict';

const assert = require('node:assert/strict');
const test = require('node:test');
const { cleanupIntegratedBranches, isProtectedBranch } = require('./cleanup-integrated-branches');

const owner = 'Aeomanate';
const targetRepo = 'ChatGPT-Resume-Builder';
const harnessRepo = 'Harness-for-free-ChatGPT';
const currentPin = 'c'.repeat(40);
const context = {
  eventName: 'push',
  ref: 'refs/heads/dev',
  repo: { owner, repo: targetRepo },
};
const core = { info() {}, warning() {} };

function makeManifest(entry, extra) {
  return Object.assign({
    schema_version: 1,
    observed_main_sha: '1'.repeat(40),
    observed_dev_sha: '2'.repeat(40),
    harness_repository: owner + '/' + harnessRepo,
    current_harness_sha: currentPin,
    branches: [entry],
  }, extra || {});
}

function makeMock(options) {
  const config = options || {};
  const deleted = [];
  const github = {
    rest: {
      repos: {
        getBranch: async function (args) {
          if (!config.branches || !config.branches[args.branch]) {
            const error = new Error('not found');
            error.status = 404;
            throw error;
          }
          const value = typeof config.branches[args.branch] === 'function'
            ? config.branches[args.branch]()
            : config.branches[args.branch];
          return { data: { commit: { sha: value } } };
        },
        compareCommits: async function (args) {
          const key = [args.owner, args.repo, args.base, args.head].join('|');
          return { data: (config.comparisons && config.comparisons[key]) || { ahead_by: 1, files: [] } };
        },
        getContent: async function (args) {
          const key = args.ref + '|' + args.path;
          return { data: config.contents && config.contents[key] };
        },
      },
      pulls: {
        list: async function (args) {
          if (typeof config.pullRequests === 'function') return { data: config.pullRequests(args) };
          return { data: (config.pullRequests && config.pullRequests[args.head]) || [] };
        },
      },
      git: {
        deleteRef: async function (args) {
          deleted.push(args.ref);
          return { status: 204 };
        },
      },
    },
  };
  return { github, deleted };
}

test('deletes an exact branch head already reachable from dev', async function () {
  const sha = 'a'.repeat(40);
  const mock = makeMock({
    branches: { 'safe-feature': sha },
    comparisons: {
      [owner + '|' + targetRepo + '|dev|' + sha]: { ahead_by: 0, files: [] },
    },
  });
  const result = await cleanupIntegratedBranches({
    github: mock.github,
    context,
    core,
    manifest: makeManifest({ name: 'safe-feature', sha, kind: 'integrated' }),
  });
  assert.deepEqual(result.deleted, ['safe-feature']);
  assert.deepEqual(mock.deleted, ['heads/safe-feature']);
});

test('does not delete a branch whose head changed after inventory', async function () {
  const expected = 'a'.repeat(40);
  const actual = 'b'.repeat(40);
  const mock = makeMock({ branches: { 'safe-feature': actual } });
  await assert.rejects(
    cleanupIntegratedBranches({
      github: mock.github,
      context,
      core,
      manifest: makeManifest({ name: 'safe-feature', sha: expected, kind: 'integrated' }),
    }),
    /moved/,
  );
  assert.deepEqual(mock.deleted, []);
});

test('does not delete a branch with an open PR', async function () {
  const sha = 'a'.repeat(40);
  const mock = makeMock({
    branches: { 'safe-feature': sha },
    pullRequests: { [owner + ':safe-feature']: [{ number: 12 }] },
  });
  await assert.rejects(
    cleanupIntegratedBranches({
      github: mock.github,
      context,
      core,
      manifest: makeManifest({ name: 'safe-feature', sha, kind: 'integrated' }),
    }),
    /open PR/,
  );
  assert.deepEqual(mock.deleted, []);
});

test('does not delete a branch with commits outside main and dev', async function () {
  const sha = 'a'.repeat(40);
  const mock = makeMock({
    branches: { 'safe-feature': sha },
    comparisons: {
      [owner + '|' + targetRepo + '|dev|' + sha]: { ahead_by: 1, files: [] },
      [owner + '|' + targetRepo + '|main|' + sha]: { ahead_by: 2, files: [] },
    },
  });
  await assert.rejects(
    cleanupIntegratedBranches({
      github: mock.github,
      context,
      core,
      manifest: makeManifest({ name: 'safe-feature', sha, kind: 'integrated' }),
    }),
    /not fully reachable/,
  );
  assert.deepEqual(mock.deleted, []);
});

test('never deletes persistent resume branches', async function () {
  const mock = makeMock();
  await assert.rejects(
    cleanupIntegratedBranches({
      github: mock.github,
      context,
      core,
      manifest: makeManifest({ name: 'resume-tailoring/company/role', sha: 'a'.repeat(40), kind: 'integrated' }),
    }),
    /Protected branch/,
  );
  assert.deepEqual(mock.deleted, []);
});

test('deletes a stale Harness-pin branch only when its pin is superseded', async function () {
  const branchSha = 'a'.repeat(40);
  const oldPin = 'b'.repeat(40);
  const mock = makeMock({
    branches: { 'automation/bump-harness': branchSha },
    comparisons: {
      [owner + '|' + targetRepo + '|dev|automation/bump-harness']: {
        ahead_by: 1,
        files: [{ filename: '.harness' }],
      },
      [owner + '|' + harnessRepo + '|' + currentPin + '|' + oldPin]: {
        ahead_by: 0,
        files: [],
      },
    },
    contents: {
      'automation/bump-harness|.harness': { type: 'submodule', sha: oldPin },
      'dev|.harness': { type: 'submodule', sha: currentPin },
    },
  });
  const result = await cleanupIntegratedBranches({
    github: mock.github,
    context,
    core,
    manifest: makeManifest(
      {
        name: 'automation/bump-harness',
        sha: branchSha,
        kind: 'superseded-harness-pin',
        expected_harness_sha: oldPin,
      },
    ),
  });
  assert.deepEqual(result.deleted, ['automation/bump-harness']);
  assert.deepEqual(mock.deleted, ['heads/automation/bump-harness']);
});

test('does not delete a stale pin branch that also changes another file', async function () {
  const branchSha = 'a'.repeat(40);
  const oldPin = 'b'.repeat(40);
  const mock = makeMock({
    branches: { 'automation/bump-harness': branchSha },
    comparisons: {
      [owner + '|' + targetRepo + '|dev|automation/bump-harness']: {
        ahead_by: 1,
        files: [{ filename: '.harness' }, { filename: 'README.md' }],
      },
    },
  });
  await assert.rejects(
    cleanupIntegratedBranches({
      github: mock.github,
      context,
      core,
      manifest: makeManifest({
        name: 'automation/bump-harness',
        sha: branchSha,
        kind: 'superseded-harness-pin',
        expected_harness_sha: oldPin,
      }),
    }),
    /single obsolete .harness-only change/,
  );
  assert.deepEqual(mock.deleted, []);
});

test('does not delete a superseded pin when the old Harness commit is not an ancestor', async function () {
  const branchSha = 'a'.repeat(40);
  const oldPin = 'b'.repeat(40);
  const mock = makeMock({
    branches: { 'automation/bump-harness': branchSha },
    comparisons: {
      [owner + '|' + targetRepo + '|dev|automation/bump-harness']: {
        ahead_by: 1,
        files: [{ filename: '.harness' }],
      },
      [owner + '|' + harnessRepo + '|' + currentPin + '|' + oldPin]: {
        ahead_by: 1,
        files: [],
      },
    },
    contents: {
      'automation/bump-harness|.harness': { type: 'submodule', sha: oldPin },
      'dev|.harness': { type: 'submodule', sha: currentPin },
    },
  });
  await assert.rejects(
    cleanupIntegratedBranches({
      github: mock.github,
      context,
      core,
      manifest: makeManifest({
        name: 'automation/bump-harness',
        sha: branchSha,
        kind: 'superseded-harness-pin',
        expected_harness_sha: oldPin,
      }),
    }),
    /not an ancestor/,
  );
  assert.deepEqual(mock.deleted, []);
});

test('treats already absent branches as idempotent skips', async function () {
  const mock = makeMock();
  const result = await cleanupIntegratedBranches({
    github: mock.github,
    context,
    core,
    manifest: makeManifest({ name: 'already-gone', sha: 'a'.repeat(40), kind: 'integrated' }),
  });
  assert.deepEqual(result.deleted, []);
  assert.deepEqual(result.alreadyAbsent, ['already-gone']);
});

test('rejects duplicate branch names in the manifest', async function () {
  const mock = makeMock();
  await assert.rejects(
    cleanupIntegratedBranches({
      github: mock.github,
      context,
      core,
      manifest: makeManifest(
        { name: 'safe-feature', sha: 'a'.repeat(40), kind: 'integrated' },
        { branches: [
          { name: 'safe-feature', sha: 'a'.repeat(40), kind: 'integrated' },
          { name: 'safe-feature', sha: 'a'.repeat(40), kind: 'integrated' },
        ] },
      ),
    }),
    /duplicate branch/,
  );
  assert.deepEqual(mock.deleted, []);
});

test('refuses to run from a branch other than dev', async function () {
  const mock = makeMock();
  await assert.rejects(
    cleanupIntegratedBranches({
      github: mock.github,
      context: Object.assign({}, context, { ref: 'refs/heads/main' }),
      core,
      manifest: makeManifest({ name: 'safe-feature', sha: 'a'.repeat(40), kind: 'integrated' }),
    }),
    /only on a push to dev/,
  );
  assert.deepEqual(mock.deleted, []);
});

test('protects main, dev and tailoring branches', async function () {
  const protectedNames = [
    'main',
    'dev',
    'resume-tailoring/company/role',
  ];
  for (const name of protectedNames) {
    const mock = makeMock();
    await assert.rejects(
      cleanupIntegratedBranches({
        github: mock.github,
        context,
        core,
        manifest: makeManifest({ name, sha: 'a'.repeat(40), kind: 'integrated' }),
      }),
      /Protected branch/,
    );
    assert.deepEqual(mock.deleted, []);
  }
});


test('does not protect branch prefixes outside the current tailoring pattern', function () {
  assert.equal(isProtectedBranch('resume-fit'), false);
  assert.equal(isProtectedBranch('resume/active-vacancy'), false);
  assert.equal(isProtectedBranch('resume-tailoring/company/role'), true);
});

test('preflights every candidate before deleting the first branch', async function () {
  const safeSha = 'a'.repeat(40);
  const unsafeSha = 'b'.repeat(40);
  const mock = makeMock({
    branches: { 'safe-feature': safeSha, 'unmerged-feature': unsafeSha },
    comparisons: {
      [owner + '|' + targetRepo + '|dev|' + safeSha]: { ahead_by: 0, files: [] },
      [owner + '|' + targetRepo + '|dev|' + unsafeSha]: { ahead_by: 1, files: [] },
      [owner + '|' + targetRepo + '|main|' + unsafeSha]: { ahead_by: 1, files: [] },
    },
  });
  await assert.rejects(
    cleanupIntegratedBranches({
      github: mock.github,
      context,
      core,
      manifest: makeManifest(
        { name: 'safe-feature', sha: safeSha, kind: 'integrated' },
        { branches: [
          { name: 'safe-feature', sha: safeSha, kind: 'integrated' },
          { name: 'unmerged-feature', sha: unsafeSha, kind: 'integrated' },
        ] },
      ),
    }),
    /not fully reachable/,
  );
  assert.deepEqual(mock.deleted, []);
});

test('rechecks the branch head immediately before deletion', async function () {
  const expected = 'a'.repeat(40);
  const changed = 'b'.repeat(40);
  let reads = 0;
  const mock = makeMock({
    branches: { 'safe-feature': function () { reads += 1; return reads === 1 ? expected : changed; } },
    comparisons: {
      [owner + '|' + targetRepo + '|dev|' + expected]: { ahead_by: 0, files: [] },
    },
  });
  await assert.rejects(
    cleanupIntegratedBranches({
      github: mock.github,
      context,
      core,
      manifest: makeManifest({ name: 'safe-feature', sha: expected, kind: 'integrated' }),
    }),
    /moved after preflight/,
  );
  assert.deepEqual(mock.deleted, []);
});

test('rechecks open PRs immediately before deletion', async function () {
  const sha = 'a'.repeat(40);
  let calls = 0;
  const mock = makeMock({
    branches: { 'safe-feature': sha },
    comparisons: {
      [owner + '|' + targetRepo + '|dev|' + sha]: { ahead_by: 0, files: [] },
    },
    pullRequests: function () {
      calls += 1;
      return calls === 1 ? [] : [{ number: 18 }];
    },
  });
  await assert.rejects(
    cleanupIntegratedBranches({
      github: mock.github,
      context,
      core,
      manifest: makeManifest({ name: 'safe-feature', sha, kind: 'integrated' }),
    }),
    /gained an open PR after preflight/,
  );
  assert.deepEqual(mock.deleted, []);
});
