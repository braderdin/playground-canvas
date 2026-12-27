# mdn-web-docs — javascript es modules import export classes json map set

- Category: Core_HTML_CSS_JS
- Library ID: /mdn/content
- Source: Context7 MCP

### Import named exports with import statement

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/guide/modules/index.md

Import named exports from another module using the import statement with a comma-separated list of names in curly braces, followed by from and the module specifier.

```javascript
import { name, draw, reportArea, reportPerimeter } from "./modules/square.js";
```

--------------------------------

### Import JSON module with type attribute in HTML

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/reference/statements/import/with/index.md

Import a JSON module using the type attribute set to "json". The JSON module has only a default export, so named imports are not allowed. Serve the files over HTTP to see the result.

```json
{
  "name": "Shilpa"
}
```

```html
<!doctype html>
<html lang="en-US">
  <head>
    <meta charset="utf-8" />
    <script type="module">
      import data from "./data.json" with { type: "json" };

      const p = document.createElement("p");
      p.textContent = `name: ${data.name}`;
      document.body.appendChild(p);
    </script>
  </head>
  <body></body>
</html>
```

--------------------------------

### Import a JSON module with import attributes

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/guide/modules/index.md

Import a JSON file as a module using the with { type: "json" } import attribute. The loaded file must be parsed as JSON when the attribute is specified.

```javascript
import data from "./data.json" with { type: "json" };
```

--------------------------------

### Export a class from a module

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/guide/modules/index.md

Export the Square class so it can be imported by other modules.

```js
export { Square };
```

--------------------------------

### Import all exports as a module namespace object

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/guide/modules/index.md

Use this syntax to import all exports from a module as members of a single namespace object. The object name can then be used to access each export.

```js
import * as Module from "./modules/module.js";
```
