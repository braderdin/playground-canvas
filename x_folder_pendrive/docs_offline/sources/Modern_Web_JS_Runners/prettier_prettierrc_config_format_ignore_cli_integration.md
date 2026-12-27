# prettier — prettierrc config format ignore cli integration

- Category: Modern_Web_JS_Runners
- Library ID: /prettier/prettier
- Source: Context7 MCP

### Where ignore patterns come from (`--ignore-path`, not config JSON)

Source: https://github.com/prettier/prettier/blob/main/src/cli/cli-options.evaluate.js

Shows that Prettier's ignore patterns are not set in the JSON config file; by default the CLI reads patterns from `.gitignore` and `.prettierignore` files (multiple files accepted), configurable via the `--ignore-path` option. This answers the "config JSON ignore patterns" part.

```javascript
  ignorePath: {
    array: true,
    category: optionCategories.CATEGORY_CONFIG,
    default: [{ value: [".gitignore", ".prettierignore"] }],
    description: outdent`
      Path to a file with patterns describing files to ignore.
      Multiple values are accepted.
    `,
    type: "path",
  },
```

--------------------------------

### CLI > Ignore `.gitignore`d files by default

Source: https://github.com/prettier/prettier/blob/main/website/blog/2023-07-05-3.0.0.md

### CLI

#### Ignore `.gitignore`d files by default ([#14731](https://github.com/prettier/prettier/pull/14731) by [@fisker](https://github.com/fisker))

Prettier ignores files ignored by `.gitignore` by default.
If you want the old behavior(only ignore files ignored by `.prettierignore`), use

```console
prettier . --write --ignore-path=.prettierignore
```

--------------------------------

### Ignore only .prettierignore files

Source: https://github.com/prettier/prettier/blob/main/website/blog/2023-07-05-3.0.0.md

Use this CLI command to ignore only files ignored by `.prettierignore` instead of also ignoring `.gitignore`d files.

```console
prettier . --write --ignore-path=.prettierignore
```

--------------------------------

### Usage > CLI > --find-config-path and --config

Source: https://github.com/prettier/prettier/blob/main/tests/format/markdown/markdown/real-world-case.md

If you are repeatedly formatting individual files with `prettier`, you will incur a small performance cost
when prettier attempts to look up a [configuration file](#configuration-file). In order to skip this, you may
ask prettier to find the config file once, and re-use it later on.

```bash
prettier --find-config-path ./my/file.js
./my/.prettierrc
```

This will provide you with a path to the configuration file, which you can pass to `--config`:

```bash
prettier --config ./my/.prettierrc --write ./my/file.js
```

You can also use `--config` if your configuration file lives somewhere where prettier cannot find it,
such as a `config/` directory.

If you don't have a configuration file, or want to ignore it if it does exist,
you can pass `--no-config` instead.

--------------------------------

### Use Prettier config file with --config

Source: https://github.com/prettier/prettier/blob/main/tests/format/markdown/markdown/real-world-case.md

Pass a configuration file path to --config to skip the config lookup overhead when formatting individual files.

```bash
prettier --config ./my/.prettierrc --write ./my/file.js
```
