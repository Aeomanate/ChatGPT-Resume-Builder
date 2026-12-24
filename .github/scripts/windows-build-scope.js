'use strict';

const WINDOWS_BUILD_ROOT = 'AeoCurResumeBuilder/';
const WINDOWS_CI_WORKFLOW = '.github/workflows/ci.yml';
const GITHUB_PULL_REQUEST_FILE_LIMIT = 3000;

function isWindowsBuildPath(path) {
  return path === WINDOWS_CI_WORKFLOW || path.startsWith(WINDOWS_BUILD_ROOT);
}

function classifyChangedFiles(changedFiles) {
  if (!Array.isArray(changedFiles)) {
    throw new TypeError('changed files must be an array returned by the GitHub pull-request files API');
  }

  if (changedFiles.length >= GITHUB_PULL_REQUEST_FILE_LIMIT) {
    throw new RangeError('GitHub returned ' + changedFiles.length + ' files; the 3,000-file API limit may have truncated the list');
  }

  const paths = [];
  for (let index = 0; index < changedFiles.length; index += 1) {
    const entry = changedFiles[index];
    if (typeof entry === 'string') {
      if (!entry) throw new TypeError('changed file path at index ' + index + ' is empty');
      paths.push(entry);
      continue;
    }
    if (!entry || typeof entry !== 'object' || Array.isArray(entry) ||
        typeof entry.filename !== 'string' || !entry.filename) {
      throw new TypeError('changed file entry at index ' + index + ' has no valid filename');
    }
    paths.push(entry.filename);
    if (entry.previous_filename !== undefined && entry.previous_filename !== null) {
      if (typeof entry.previous_filename !== 'string' || !entry.previous_filename) {
        throw new TypeError('previous filename at index ' + index + ' is invalid');
      }
      paths.push(entry.previous_filename);
    }
  }

  const matchingPaths = [...new Set(paths.filter(isWindowsBuildPath))];
  return {
    required: matchingPaths.length > 0,
    inspectedPaths: [...new Set(paths)],
    matchingPaths,
  };
}

module.exports = { classifyChangedFiles, isWindowsBuildPath };
