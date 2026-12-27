# eslint — flat config eslint.config.js rules plugins ignore

- Category: Modern_Web_JS_Runners
- Library ID: /eslint/eslint
- Source: Context7 MCP

### Configure ignores in flat config

Source: https://github.com/eslint/eslint/blob/main/docs/src/use/configure/migration-guide.md

Sets ignore patterns in a flat config object that contains no other properties. Glob patterns like `**/temp.js` must be used to match files across subdirectories, and dotfiles are not ignored by default.

```javascript
import { defineConfig } from "eslint/config";

export default defineConfig([
	// ...other config
	{
		// Note: there should be no other properties in this object
		ignores: ["**/temp.js", "config/*"],
	},
]);
```

--------------------------------

### Configure local plugin in eslint.config.js

Source: https://github.com/eslint/eslint/blob/main/docs/src/extend/custom-rule-tutorial.md

Create a flat configuration file to load the local plugin via the plugins object and enable the rule under rules with an error severity.

```shell
touch eslint.config.js
```

```javascript
// eslint.config.js
"use strict";

// Import the `defineConfig` helper function
const { defineConfig } = require("eslint/config");
// Import the ESLint plugin locally
const eslintPluginExample = require("./eslint-plugin-example");

module.exports = defineConfig([
	{
		files: ["**/*.js"],
		languageOptions: {
			sourceType: "commonjs",
			ecmaVersion: "latest",
		},
		// Using the eslint-plugin-example plugin defined locally
		plugins: { example: eslintPluginExample },
		rules: {
			"example/enforce-foo-bar": "error",
		},
	},
]);
```

--------------------------------

### Ignore Files

Source: https://github.com/eslint/eslint/blob/main/docs/src/use/configure/migration-guide.md

With eslintrc, you can make ESLint ignore files by creating a separate `.eslintignore` file in the root of your project. The `.eslintignore` file uses the same glob pattern syntax as `.gitignore` files. Alternatively, you can use an `ignorePatterns` property in your eslintrc file.

To ignore files with flat config, you can use the `ignores` property in a config object with no other properties. The `ignores` property accepts an array of glob patterns. Flat config does not support loading ignore patterns from `.eslintignore` files, so you'll need to migrate those patterns directly into flat config.

For example, here's a `.eslintignore` example you can use with an eslintrc config:

Here are the same patterns represented as `ignorePatterns` in a `.eslintrc.js` file:

The equivalent ignore patterns in flat config look like this:

In `.eslintignore`, `temp.js` ignores all files named `temp.js`, whereas in flat config, you need to specify this as `**/temp.js`. The pattern `temp.js` in flat config only ignores a file named `temp.js` in the same directory as the configuration file.

::: important
In flat config, dotfiles (e.g. `.dotfile.js`) are no longer ignored by default. If you want to ignore dotfiles, add an ignore pattern of `"**/.*"`.
:::

--------------------------------

### Configure plugin rules in eslint.config.js

Source: https://github.com/eslint/eslint/blob/main/docs/src/extend/plugins.md

Import the plugin into your configuration file, assign it a namespace in the plugins object, and reference rules using that namespace prefix.

```javascript
// eslint.config.js
import { defineConfig } from "eslint/config";
import example from "eslint-plugin-example";

export default defineConfig([
	{
		files: ["**/*.js"], // any patterns you want to apply the config to
		plugins: {
			example,
		},
		rules: {
			"example/dollar-sign": "error",
		},
	},
]);
```

--------------------------------

### Import and configure plugins in eslint.config.js

Source: https://github.com/eslint/eslint/blob/main/docs/src/use/configure/migration-guide.md

Imports plugin modules directly as JavaScript objects and registers them in the flat config plugins object.

```javascript
// eslint.config.js

import { defineConfig } from "eslint/config";
import jsdoc from "eslint-plugin-jsdoc";

export default defineConfig([
	{
		files: ["**/*.js"],
		plugins: {
			jsdoc: jsdoc,
		},
		rules: {
			"jsdoc/require-description": "error",
			"jsdoc/check-values": "error",
		},
	},
]);
```
