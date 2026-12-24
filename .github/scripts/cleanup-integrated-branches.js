'use strict';

const SHA_PATTERN = /^[0-9a-f]{40}$/i;

function isProtectedBranch(name) {
  return name === 'main' ||
    name === 'dev' ||
    name === 'resume-fit' ||
    name.startsWith('resume-tailoring/') ||
    name.startsWith('resume/');
}

function validateManifest(manifest) {
  if (!manifest || manifest.schema_version !== 1 || !Array.isArray(manifest.branches)) {
    throw new Error('Invalid branch-cleanup manifest: expected schema_version 1 and a branches array');
  }
  const seen = new Set();
  for (const entry of manifest.branches) {
    if (!entry || typeof entry.name !== 'string' || !entry.name ||
        entry.name.startsWith('/') || entry.name.endsWith('/') ||
        entry.name.includes('..') || entry.name.includes('//')) {
      throw new Error('Invalid branch-cleanup manifest: unsafe branch name');
    }
    if (seen.has(entry.name)) {
      throw new Error('Invalid branch-cleanup manifest: duplicate branch ' + entry.name);
    }
    seen.add(entry.name);
    if (!SHA_PATTERN.test(entry.sha || '')) {
      throw new Error('Invalid branch-cleanup manifest: invalid expected SHA for ' + entry.name);
    }
    if (entry.kind !== 'integrated' && entry.kind !== 'superseded-harness-pin') {
      throw new Error('Invalid branch-cleanup manifest: unsupported cleanup kind for ' + entry.name);
    }
  }
  if (manifest.branches.some(entry => entry.kind === 'superseded-harness-pin')) {
    if (!SHA_PATTERN.test(manifest.current_harness_sha || '') ||
        typeof manifest.harness_repository !== 'string' ||
        manifest.harness_repository.split('/').length !== 2) {
      throw new Error('Invalid branch-cleanup manifest: superseded pin proof is incomplete');
    }
  }
}

async function getBranchOrNull(github, owner, repo, name) {
  try {
    const result = await github.rest.repos.getBranch({ owner, repo, branch: name });
    return result.data;
  } catch (error) {
    if (error && error.status === 404) return null;
    throw error;
  }
}

async function hasOpenPullRequest(github, owner, repo, name) {
  const result = await github.rest.pulls.list({
    owner,
    repo,
    state: 'open',
    head: owner + ':' + name,
    per_page: 100,
  });
  return result.data.length > 0;
}

async function isReachableFrom(github, owner, repo, base, sha) {
  const result = await github.rest.repos.compareCommits({ owner, repo, base, head: sha });
  return result.data.ahead_by === 0;
}

async function validateIntegratedBranch(github, owner, repo, entry) {
  const inDev = await isReachableFrom(github, owner, repo, 'dev', entry.sha);
  if (inDev) return;
  const inMain = await isReachableFrom(github, owner, repo, 'main', entry.sha);
  if (!inMain) {
    throw new Error('Branch ' + entry.name + ' is not fully reachable from main or dev');
  }
}

async function validateSupersededHarnessPin(github, owner, repo, entry, manifest) {
  const targetDiff = await github.rest.repos.compareCommits({
    owner,
    repo,
    base: 'dev',
    head: entry.name,
  });
  const changedPaths = (targetDiff.data.files || []).map(file => file.filename);
  if (targetDiff.data.ahead_by !== 1 || changedPaths.length !== 1 || changedPaths[0] !== '.harness') {
    throw new Error('Branch ' + entry.name + ' is not a single obsolete .harness-only change');
  }

  const branchPin = await github.rest.repos.getContent({
    owner,
    repo,
    path: '.harness',
    ref: entry.name,
  });
  const currentPin = await github.rest.repos.getContent({
    owner,
    repo,
    path: '.harness',
    ref: 'dev',
  });
  if (branchPin.data.type !== 'submodule' || branchPin.data.sha !== entry.expected_harness_sha) {
    throw new Error('Branch ' + entry.name + ' does not contain its recorded obsolete Harness pin');
  }
  if (currentPin.data.type !== 'submodule' || currentPin.data.sha !== manifest.current_harness_sha) {
    throw new Error('Current dev Harness pin changed; refusing to delete ' + entry.name);
  }

  const parts = manifest.harness_repository.split('/');
  const pinDiff = await github.rest.repos.compareCommits({
    owner: parts[0],
    repo: parts[1],
    base: manifest.current_harness_sha,
    head: branchPin.data.sha,
  });
  if (pinDiff.data.ahead_by !== 0) {
    throw new Error('Old Harness pin for ' + entry.name + ' is not an ancestor of the current stable pin');
  }
}

async function preflightEntry(github, owner, repo, entry, manifest, core) {
  if (isProtectedBranch(entry.name)) {
    throw new Error('Protected branch ' + entry.name + ' is present in the cleanup manifest');
  }
  const branch = await getBranchOrNull(github, owner, repo, entry.name);
  if (!branch) {
    core.info('[branch-cleanup] already absent: ' + entry.name);
    return { entry, absent: true };
  }
  if (branch.commit.sha !== entry.sha) {
    throw new Error('Branch ' + entry.name + ' moved: expected ' + entry.sha + ', found ' + branch.commit.sha);
  }
  if (await hasOpenPullRequest(github, owner, repo, entry.name)) {
    throw new Error('Branch ' + entry.name + ' has an open PR; refusing deletion');
  }

  if (entry.kind === 'integrated') {
    await validateIntegratedBranch(github, owner, repo, entry);
  } else {
    await validateSupersededHarnessPin(github, owner, repo, entry, manifest);
  }
  core.info('[branch-cleanup] preflight passed: ' + entry.name + ' (' + entry.kind + ', ' + entry.sha + ')');
  return { entry, absent: false };
}

async function cleanupIntegratedBranches(options) {
  const github = options.github;
  const context = options.context;
  const core = options.core;
  const manifest = options.manifest;
  if (context.eventName !== 'push' || context.ref !== 'refs/heads/dev') {
    throw new Error('Branch cleanup is allowed only on a push to dev');
  }
  validateManifest(manifest);
  const owner = context.repo.owner;
  const repo = context.repo.repo;

  const plan = [];
  for (const entry of manifest.branches) {
    plan.push(await preflightEntry(github, owner, repo, entry, manifest, core));
  }

  const deleted = [];
  const alreadyAbsent = [];
  for (const item of plan) {
    if (item.absent) {
      alreadyAbsent.push(item.entry.name);
      continue;
    }
    const entry = item.entry;
    const current = await getBranchOrNull(github, owner, repo, entry.name);
    if (!current) {
      alreadyAbsent.push(entry.name);
      core.info('[branch-cleanup] disappeared after preflight: ' + entry.name);
      continue;
    }
    if (current.commit.sha !== entry.sha) {
      throw new Error('Branch ' + entry.name + ' moved after preflight; refusing deletion');
    }
    if (await hasOpenPullRequest(github, owner, repo, entry.name)) {
      throw new Error('Branch ' + entry.name + ' gained an open PR after preflight; refusing deletion');
    }
    await github.rest.git.deleteRef({ owner, repo, ref: 'heads/' + entry.name });
    deleted.push(entry.name);
    core.info('[branch-cleanup] deleted ' + entry.name + ' at ' + entry.sha);
  }

  core.info('[branch-cleanup] complete: deleted=' + deleted.length + ', already_absent=' + alreadyAbsent.length);
  return { deleted, alreadyAbsent };
}

module.exports = {
  cleanupIntegratedBranches,
  isProtectedBranch,
  validateManifest,
};
