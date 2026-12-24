'use strict';

const fs = require('node:fs');
const { execFileSync } = require('node:child_process');

function extractPullRequestNumbers(markdownTable) {
  if (typeof markdownTable !== 'string' || !markdownTable.trim()) {
    throw new TypeError('release table must be non-empty text');
  }

  const rows = markdownTable.split(/\r?\n/).filter((line) => /^\s*\|/.test(line));
  if (rows.length < 3) {
    throw new Error('release table must contain a header, separator and at least one data row');
  }

  const numbers = [];
  for (let index = 1; index < rows.length; index += 1) {
    const cells = rows[index].split('|').slice(1, -1).map((cell) => cell.trim());
    if (cells.length < 2) {
      throw new Error('release table row ' + (index + 1) + ' must contain a PR column and summary column');
    }
    if (cells.every((cell) => /^:?-{3,}:?$/.test(cell))) continue;

    const match = cells[0].match(/^\s*(?:\[#?(\d+)\](?:\([^)]*\))?|#?(\d+))\s*$/);
    const numberText = match && (match[1] || match[2]);
    if (!numberText || Number(numberText) < 1) {
      throw new Error('release table row ' + (index + 1) + ' must identify a pull request number in its first column');
    }
    numbers.push(Number(numberText));
  }

  if (numbers.length === 0) throw new Error('release table contains no pull-request rows');
  return numbers;
}

async function validateMergedPullRequests(markdownTable, lookupPullRequest, log) {
  if (typeof lookupPullRequest !== 'function') {
    throw new TypeError('lookupPullRequest must be a function');
  }
  const numbers = extractPullRequestNumbers(markdownTable);
  for (const number of numbers) {
    let pullRequest;
    try {
      pullRequest = await lookupPullRequest(number);
    } catch (error) {
      throw new Error('could not verify PR #' + number + ': ' + error.message);
    }
    if (!pullRequest || pullRequest.number !== number) {
      throw new Error('PR #' + number + ' was not found');
    }
    if (!pullRequest.merged_at) {
      throw new Error('PR #' + number + ' is not merged');
    }
    if (typeof log === 'function') log('verified merged PR #' + number);
  }
  return numbers;
}

async function main() {
  const tablePath = process.argv[2];
  const repository = process.env.GITHUB_REPOSITORY;
  if (!tablePath || !repository) {
    throw new Error('usage: node check-release-table-prs.js <table-file> (GITHUB_REPOSITORY is required)');
  }
  const table = fs.readFileSync(tablePath, 'utf8');
  await validateMergedPullRequests(table, async (number) => {
    const response = execFileSync('gh', [
      'api',
      'repos/' + repository + '/pulls/' + number,
      '--jq',
      '{number: .number, merged_at: .merged_at}',
    ], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
    return JSON.parse(response);
  }, (message) => process.stdout.write('[release-table] ' + message + '\n'));
}

if (require.main === module) {
  main().catch((error) => {
    process.stderr.write('[release-table] ERROR: ' + error.message + '\n');
    process.exitCode = 1;
  });
}

module.exports = { extractPullRequestNumbers, validateMergedPullRequests };
