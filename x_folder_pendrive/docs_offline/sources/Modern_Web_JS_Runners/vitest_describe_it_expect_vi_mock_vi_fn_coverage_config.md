# vitest — describe it expect vi.mock vi.fn coverage config

- Category: Modern_Web_JS_Runners
- Library ID: /vitest-dev/vitest
- Source: Context7 MCP

### Enable Coverage via CLI Flag or vitest.config.ts

Source: https://github.com/vitest-dev/vitest/blob/main/docs/guide/coverage.md

Use the `--coverage` CLI flag or set `coverage.enabled` in `vitest.config.ts` to run tests with coverage. The package.json script shows the CLI approach.

```json
{
  "scripts": {
    "test": "vitest",
    "coverage": "vitest run --coverage"
  }
}
```

```ts
import { defineConfig } from 'vitest/config'

export default defineConfig({
  test: {
    coverage: {
      enabled: true
    },
  },
})
```

--------------------------------

### Mock an exported function with vi.mock

Source: https://github.com/vitest-dev/vitest/blob/main/docs/guide/mocking.md

Mock a module function by passing a factory function returning a mock method with vi.fn. Remember that vi.mock calls are hoisted to the top of the file before imports.

```typescript
export function method() {}
```

```typescript
import { method } from './example.js'

vi.mock('./example.js', () => ({
  method: vi.fn()
}))
```

--------------------------------

### Select Coverage Provider in vitest.config.ts

Source: https://github.com/vitest-dev/vitest/blob/main/docs/guide/coverage.md

Set test.coverage.provider to 'v8' or 'istanbul' in the Vitest config. Defaults to 'v8' if not specified.

```ts
import { defineConfig } from 'vitest/config'

export default defineConfig({
  test: {
    coverage: {
      provider: 'v8' // or 'istanbul'
    },
  },
})
```

--------------------------------

### Mocking module exports with vi.mock

Source: https://github.com/vitest-dev/vitest/blob/main/docs/guide/learn/mock-functions.md

Replaces a module's exports with mock implementations using vi.mock and dynamic import(). vi.mock calls are hoisted to the top of the file and run before any imports.

```js
import { expect, test, vi } from 'vitest'
import { getUser } from './db.js'

vi.mock(import('./db.js'), () => ({
  getUser: vi.fn(),
}))

test('mock a module', () => {
  vi.mocked(getUser).mockReturnValue({ name: 'Alice' })

  const user = getUser(1)
  expect(user.name).toBe('Alice')
  expect(getUser).toHaveBeenCalledWith(1)
})
```

--------------------------------

### coverage.reporter

Source: https://github.com/vitest-dev/vitest/blob/main/docs/config/coverage.md

## coverage.reporter

- **Type:** `string | string[] | [string, {}][]`
- **Default:** `['text', 'html', 'clover', 'json']`
- **Available for providers:** `'v8' | 'istanbul'`
- **CLI:** `--coverage.reporter=<reporter>`, `--coverage.reporter=<reporter1> --coverage.reporter=<reporter2>`

Coverage reporters to use. See [istanbul documentation](https://istanbul.js.org/docs/advanced/alternative-reporters/) for detailed list of all reporters. See [`@vitest/istanbul-lib-report`](https://github.com/vitest-dev/istanbuljs/tree/main/packages/istanbul-lib-report/src/reports) for details about reporter specific options.

The reporter has three different types:

- A single reporter: `{ reporter: 'html' }`
- Multiple reporters without options: `{ reporter: ['html', 'json'] }`
- A single or multiple reporters with reporter options:
  ```ts
  {
    reporter: [
      ['lcov', { 'projectRoot': './src' }],
      ['json', { 'file': 'coverage.json' }],
      ['text']
    ]
  }
  ```

You can also pass custom coverage reporters. See [Guide - Custom Coverage Reporter](/guide/coverage#custom-coverage-reporter) for more information.

```ts
  {
    reporter: [
      // Specify reporter using name of the NPM package
      '@vitest/custom-coverage-reporter',
      ['@vitest/custom-coverage-reporter', { someOption: true }],

      // Specify reporter using local path
      '/absolute/path/to/custom-reporter.cjs',
      ['/absolute/path/to/custom-reporter.cjs', { someOption: true }],
    ]
  }
```

You can check your coverage report in Vitest UI: check [Vitest UI Coverage](/guide/coverage#vitest-ui) for more details.

::: tip AI coding agents
When Vitest detects it is running inside an AI coding agent, it automatically adds the `text-summary` reporter and sets `skipFull: true` on the `text` reporter to reduce output and minimize token usage.
:::
