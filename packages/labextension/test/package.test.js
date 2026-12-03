const assert = require('node:assert/strict');
const { execFileSync } = require('node:child_process');
const { dirname } = require('node:path');
const test = require('node:test');

const manifest = require('../package.json');

test('the npm package includes its style module', () => {
  const output = execFileSync(
    process.execPath,
    [
      process.env.npm_execpath,
      'pack',
      '--dry-run',
      '--json',
      '--ignore-scripts',
      '.',
    ],
    {
      cwd: dirname(require.resolve('../package.json')),
      encoding: 'utf8',
    },
  );
  const [archive] = JSON.parse(output);

  assert.ok(
    archive.files.some(file => file.path === manifest.styleModule),
    `Missing ${manifest.styleModule} from the npm package`,
  );
});
