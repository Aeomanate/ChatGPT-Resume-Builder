'use strict';

const childProcess = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');

const CALLER_PATTERN = /Aeomanate\/Harness-for-free-ChatGPT\/\.github\/workflows\/(consumer-ci|merge-deleter-reusable)\.yml@([^\\s#]+)/g;
const SHA_PATTERN = /^[0-9a-f]{40}$/;

function validateHarnessPin(options) {
  const expectedSha = options.expectedSha;
  if (!SHA_PATTERN.test(expectedSha || '')) {
    throw new Error('Expected current Harness dev revision must be a full lowercase 40-character SHA.');
  }

  const gitlinkOutput = String(options.gitlinkOutput || '');
  const pin = gitlinkOutput.match(/^160000 commit ([0-9a-f]{40})\t\.harness$/m);
  if (!pin) {
    throw new Error('The .harness path is not a committed submodule gitlink.');
  }
  if (pin[1] !== expectedSha) {
    throw new Error('Harness gitlink is stale: expected ' + expectedSha + ', found ' + pin[1] + '.');
  }

  const sources = Array.isArray(options.workflowSources) ? options.workflowSources : [];
  const callers = [];
  for (const source of sources) {
    if (!source || typeof source.name !== 'string' || typeof source.content !== 'string') {
      throw new Error('Workflow source entries must contain a filename and text content.');
    }
    for (const line of source.content.split(/\r?\n/)) {
      if (/^\s*#/.test(line)) continue;
      CALLER_PATTERN.lastIndex = 0;
      for (const match of line.matchAll(CALLER_PATTERN)) {
        callers.push({ file: source.name, workflow: match[1], ref: match[2] });
      }
    }
  }

  const consumerCallers = callers.filter((caller) => caller.workflow === 'consumer-ci');
  if (consumerCallers.length !== 1) {
    throw new Error('Expected exactly one consumer-ci caller; found ' + consumerCallers.length + '.');
  }
  if (callers.length === 0) {
    throw new Error('No Harness reusable-workflow caller was found.');
  }

  const stale = callers.filter((caller) => caller.ref !== expectedSha);
  if (stale.length) {
    throw new Error('Harness workflow callers must all use current dev ' + expectedSha + ': ' +
      stale.map((caller) => caller.file + '@' + caller.ref).join(', ') + '.');
  }

  return { expectedSha, pinnedSha: pin[1], callers };
}

function inspectHarnessPin(options) {
  const root = path.resolve(options.root || process.cwd());
  const gitlinkOutput = childProcess.execFileSync(
    'git',
    ['ls-tree', 'HEAD', '--', '.harness'],
    { cwd: root, encoding: 'utf8' },
  );
  const workflowDir = path.join(root, '.github', 'workflows');
  const files = fs.readdirSync(workflowDir).filter((name) => /\.ya?ml$/i.test(name)).sort();
  const workflowSources = files.map((name) => {
    const fullPath = path.join(workflowDir, name);
    const stat = fs.lstatSync(fullPath);
    if (!stat.isFile() || stat.isSymbolicLink()) {
      throw new Error('Workflow path must be a regular file: ' + name + '.');
    }
    return { name, content: fs.readFileSync(fullPath, 'utf8') };
  });
  return validateHarnessPin({ expectedSha: options.expectedSha, gitlinkOutput, workflowSources });
}

function main(argv) {
  const expectedSha = argv[0] || '';
  const rootIndex = argv.indexOf('--root');
  const root = rootIndex >= 0 ? argv[rootIndex + 1] : process.cwd();
  if (rootIndex >= 0 && !root) {
    throw new Error('--root requires a path.');
  }
  const result = inspectHarnessPin({ expectedSha, root });
  console.log('[harness-pin] gitlink and ' + result.callers.length +
    ' reusable-workflow caller(s) match current dev ' + result.expectedSha + '.');
}

if (require.main === module) {
  try {
    main(process.argv.slice(2));
  } catch (error) {
    console.error('[harness-pin] ERROR: ' + error.message);
    process.exitCode = 1;
  }
}

module.exports = { validateHarnessPin, inspectHarnessPin };
