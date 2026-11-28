import { spawnSync } from 'node:child_process'
import { createRequire } from 'node:module'
import { fileURLToPath } from 'node:url'

const require = createRequire(import.meta.url)
const playwrightCli = require.resolve('@playwright/test/cli')
const nodeModules = fileURLToPath(new URL('../node_modules', import.meta.url))
const result = spawnSync(process.execPath, [playwrightCli, 'test', ...process.argv.slice(2)], {
  env: { ...process.env, NODE_PATH: nodeModules },
  stdio: 'inherit',
})

process.exit(result.status ?? 1)
