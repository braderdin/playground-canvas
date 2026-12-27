# monaco-editor — editor create model language worker theme

- Category: IDE_Web_Editor_Desktop
- Library ID: /microsoft/monaco-editor
- Source: Context7 MCP

### Import CSS and create a TypeScript editor with Vite

Source: https://github.com/microsoft/monaco-editor/blob/main/samples/browser-esm-vite/main.ts

From the browser-esm-vite sample: imports a stylesheet, registers the 'typescript' language, creates a monaco text model, and creates the editor on a DOM element (theme 'vs-dark'). The commented-out import block was elided. Note the monorepo sample imports the editor from '../../src/editor'; in a Vue 3 project you would import from 'monaco-editor' instead, but the CSS import and editor-creation pattern are directly applicable.

```typescript
import './style.css';
import * as monaco from '../../src/editor';

// ...

console.log('monaco', monaco);

monaco.languages.register({ id: 'typescript' });

const tm = monaco.editor.createModel(`class Test {}`, 'typescript',
	monaco.Uri.parse('file:///main.ts'));

const editor = monaco.editor.create(document.getElementById('root')!, {
	model: tm,
	language: 'typescript',
	theme: 'vs-dark',
});
```

--------------------------------

### Using Vite

Source: https://github.com/microsoft/monaco-editor/blob/main/docs/integrate-esm.md

### Using Vite

Adding monaco editor to [Vite](https://vitejs.dev/) is simple since it has built-in support for web workers. You only need to implement the `getWorker` function (NOT the `getWorkerUrl`) to use Vite's output ([Source](https://github.com/vitejs/vite/discussions/1791#discussioncomment-321046)):

```js
import * as monaco from 'monaco-editor';

self.MonacoEnvironment = {
	getWorker: function (workerId, label) {
		const getWorkerModule = (moduleUrl, label) => {
			return new Worker(self.MonacoEnvironment.getWorkerUrl(moduleUrl), {
				name: label,
				type: 'module'
			});
		};

		switch (label) {
			case 'json':
				return getWorkerModule('/monaco-editor/esm/vs/language/json/json.worker?worker', label);
			case 'css':
			case 'scss':
			case 'less':
				return getWorkerModule('/monaco-editor/esm/vs/language/css/css.worker?worker', label);
			case 'html':
			case 'handlebars':
			case 'razor':
				return getWorkerModule('/monaco-editor/esm/vs/language/html/html.worker?worker', label);
			case 'typescript':
			case 'javascript':
				return getWorkerModule('/monaco-editor/esm/vs/language/typescript/ts.worker?worker', label);
			default:
				return getWorkerModule('/monaco-editor/esm/vs/editor/editor.worker?worker', label);
		}
	}
};

monaco.editor.create(document.getElementById('container'), {
	value: "function hello() {\n\talert('Hello world!');\n}",
	language: 'javascript'
});
```

--------------------------------

### Option 2: index.js - Configure MonacoEnvironment and create editor

Source: https://github.com/microsoft/monaco-editor/blob/main/docs/integrate-esm.md

This entry point sets up the MonacoEnvironment to map worker labels to the correct worker bundle files. It then creates an editor instance with a JavaScript example. This configuration is required when using plain webpack without the plugin.

```javascript
import * as monaco from 'monaco-editor';

// Since packaging is done by you, you need
// to instruct the editor how you named the
// bundles that contain the web workers.
self.MonacoEnvironment = {
	getWorkerUrl: function (moduleId, label) {
		if (label === 'json') {
			return './json.worker.bundle.js';
		}
		if (label === 'css' || label === 'scss' || label === 'less') {
			return './css.worker.bundle.js';
		}
		if (label === 'html' || label === 'handlebars' || label === 'razor') {
			return './html.worker.bundle.js';
		}
		if (label === 'typescript' || label === 'javascript') {
			return './ts.worker.bundle.js';
		}
		return './editor.worker.bundle.js';
	}
};

monaco.editor.create(document.getElementById('container'), {
	value: ['function x() {', '\tconsole.log("Hello world!");', '}'].join('\n'),
	language: 'javascript'
});
```

--------------------------------

### Register a custom language with Monarch tokens and create the editor

Source: https://github.com/microsoft/monaco-editor/blob/main/website/src/website/data/playground-samples/extending-language-services/custom-languages/sample.js

Registers a new language id with `monaco.languages.register`, provides custom Monarch tokenizer rules via `monaco.languages.setMonarchTokensProvider`, defines a matching theme with `monaco.editor.defineTheme`, then creates the editor with `monaco.editor.create` using the new theme and language. The omitted middle section is a completion item provider and helper text.

```javascript
// Register a new language
monaco.languages.register({ id: "mySpecialLanguage" });

// Register a tokens provider for the language
monaco.languages.setMonarchTokensProvider("mySpecialLanguage", {
	tokenizer: {
		root: [
			[/\[error.*/, "custom-error"],
			[/\[notice.*/, "custom-notice"],
			[/\[info.*/, "custom-info"],
			[/\[[a-zA-Z 0-9:]+\]/, "custom-date"],
		],
	},
});

// Define a new theme that contains only rules that match this language
monaco.editor.defineTheme("myCoolTheme", {
	base: "vs",
	inherit: false,
	rules: [
		{ token: "custom-info", foreground: "808080" },
		{ token: "custom-error", foreground: "ff0000", fontStyle: "bold" },
		{ token: "custom-notice", foreground: "FFA500" },
		{ token: "custom-date", foreground: "008800" },
	],
	colors: {
		"editor.foreground": "#000000",
	},
});

// ...
monaco.editor.create(document.getElementById("container"), {
	theme: "myCoolTheme",
	value: getCode(),
	language: "mySpecialLanguage",
});
```

--------------------------------

### setModelLanguage changes the language of an existing model

Source: https://github.com/microsoft/monaco-editor/blob/main/test/manual/index.js

This shows the canonical usage of `monaco.editor.setModelLanguage(model, mode)`: when only the language mode changes (no new value), the editor keeps the existing model and switches its language in place, instead of disposing it and creating a new model with `monaco.editor.createModel(value, mode)`.

```javascript
	function updateEditor(mode, value, sampleName) {
		if (sampleName) {
			window.location.hash = sampleName;
		}

		if (typeof value !== 'undefined') {
			var oldModel = model;
			model = monaco.editor.createModel(value, mode);
			editor.setModel(model);
			if (oldModel) {
				oldModel.dispose();
			}
		} else {
			monaco.editor.setModelLanguage(model, mode);
		}

		modesComboBox.set(mode);
	}
```
