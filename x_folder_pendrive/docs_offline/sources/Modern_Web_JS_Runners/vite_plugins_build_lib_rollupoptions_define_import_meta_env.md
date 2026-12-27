# vite — plugins build lib rollupoptions define import.meta.env

- Category: Modern_Web_JS_Runners
- Library ID: /vitejs/vite
- Source: Context7 MCP

### Library Mode > Environment Variables

Source: https://github.com/vitejs/vite/blob/main/docs/guide/build.md

In library mode, all [`import.meta.env.*`](./env-and-mode.md) usage are statically replaced when building for production. However, `process.env.*` usage are not, so that consumers of your library can dynamically change it. If this is undesirable, you can use `define: { 'process.env.NODE_ENV': '"production"' }` for example to statically replace them, or use [`esm-env`](https://github.com/benmccann/esm-env) for better compatibility with bundlers and runtimes.

--------------------------------

### Other Related Deprecations

Source: https://github.com/vitejs/vite/blob/main/docs/guide/migration.md

The following options are deprecated and will be removed in the future:

- `build.rollupOptions`: renamed to `build.rolldownOptions`
- `worker.rollupOptions`: renamed to `worker.rolldownOptions`
- `build.commonjsOptions`: it is now no-op
- `build.dynamicImportVarsOptions.warnOnError`: it is now no-op
- `resolve.alias[].customResolver`: Use a custom plugin with `resolveId` hook and `enforce: 'pre'` instead

--------------------------------

### define.ts: build-side assignment of bare import.meta.env to importMetaEnvVal

Source: https://github.com/vitejs/vite/blob/main/packages/vite/src/node/plugins/define.ts

In the build plugin options hook, `define['import.meta.env']` is set to importMetaEnvVal (which contains `...userDefineEnv`), and `import.meta.env.*` defaults to `undefined`. This confirms bare `import.meta.env` in build includes config.define custom properties whose keys start with `import.meta.env.`.

```typescript
    applyToEnvironment(environment) {
      if (environment.config.isBundled) {
        return {
          name: 'vite:define',
          options(option) {
            const [define, _pattern, importMetaEnvVal] = getPattern(
              this.environment,
            )
            define['import.meta.env'] = importMetaEnvVal
            define['import.meta.env.*'] = 'undefined'
            option.transform ??= {}
            option.transform.define = { ...option.transform.define, ...define }
          },
        }
      }
      return true
    },
```

--------------------------------

### Configure Rolldown options via build.rolldownOptions in vite.config.js

Source: https://github.com/vitejs/vite/blob/main/docs/guide/build.md

Use build.rolldownOptions to directly adjust the underlying Rolldown options. This allows specifying multiple Rolldown outputs with plugins that are only applied during build.

```js
export default defineConfig({
  build: {
    rolldownOptions: {
      // https://rolldown.rs/reference/
    },
  },
})
```

--------------------------------

### envPrefix

Source: https://github.com/vitejs/vite/blob/main/docs/config/shared-options.md

## envPrefix

- **Type:** `string | string[]`
- **Default:** `VITE_`

Env variables starting with `envPrefix` will be exposed to your client source code via `import.meta.env`.

:::warning SECURITY NOTES
`envPrefix` should not be set as `''`, which will expose all your env variables and cause unexpected leaking of sensitive information. Vite will throw an error when detecting `''`.

If you would like to expose an unprefixed variable, you can use [define](#define) to expose it:

:::
