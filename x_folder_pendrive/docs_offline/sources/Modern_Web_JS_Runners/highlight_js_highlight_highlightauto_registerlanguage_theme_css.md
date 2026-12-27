# highlight.js — highlight highlightAuto registerLanguage theme css

- Category: Modern_Web_JS_Runners
- Library ID: /highlightjs/highlight.js
- Source: Context7 MCP

### registerLanguage(languageName, languageDefinition)

Source: https://github.com/highlightjs/highlight.js/blob/main/docs/api.rst

Adds a new language to the library under the specified name. The language definition is a function that returns an object representing the language, and it receives the hljs object for access to common regular expressions.

```APIDOC
## registerLanguage(languageName, languageDefinition)

### Description
Adds a new language to the library under the specified name. Used mostly internally.

### Method
registerLanguage

### Parameters
- **languageName** (string) - Required - The name of the language being registered.
- **languageDefinition** (function) - Required - A function that returns an object representing the language definition. The function is passed the `hljs` object to be able to use common regular expressions defined within it.

### Request Example
```javascript
registerLanguage('myLang', function(hljs) {
  return {
    // language definition
  };
});
```

### Response
No return value documented.
```

--------------------------------

### registerLanguage

Source: https://github.com/highlightjs/highlight.js/blob/main/docs/api.rst

## registerLanguage

```default
registerLanguage(languageName, languageDefinition)
```

Adds new language to the library under the specified name. Used mostly internally.

* `languageName`: a string with the name of the language being registered
* `languageDefinition`: a function that returns an object which represents the
  language definition. The function is passed the `hljs` object to be able
  to use common regular expressions defined within it.

--------------------------------

### Load highlight.js from jsdelivr (ES6 Modules)

Source: https://github.com/highlightjs/highlight.js/blob/main/README.md

Use the default theme and import highlight.js as an ES6 module. Register additional languages with hljs.registerLanguage.

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/highlightjs/cdn-release@11.12.0/build/styles/default.min.css">
<script type="module">
import hljs from 'https://cdn.jsdelivr.net/gh/highlightjs/cdn-release@11.12.0/build/es/highlight.min.js';
//  and it's easy to individually load additional languages
import go from 'https://cdn.jsdelivr.net/gh/highlightjs/cdn-release@11.12.0/build/es/languages/go.min.js';
hljs.registerLanguage('go', go);
</script>
```

--------------------------------

### Load highlight.js from cdnjs (ES6 Modules)

Source: https://github.com/highlightjs/highlight.js/blob/main/README.md

Use the dark theme and import highlight.js as an ES6 module. Register additional languages with hljs.registerLanguage.

```html
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.12.0/styles/dark.min.css">
<script type="module">
import hljs from 'https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.12.0/es/highlight.min.js';
//  and it's easy to individually load additional languages
import go from 'https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.12.0/es/languages/go.min.js';
hljs.registerLanguage('go', go);
</script>
```

--------------------------------

### Core API > highlightAuto

Source: https://github.com/highlightjs/highlight.js/blob/main/docs/api.rst

## highlightAuto

```default
highlightAuto(code, languageSubset)
```

Highlighting with language detection.
Accepts a string with the code to highlight and an optional array of language names and aliases restricting detection to only those languages. The subset can also be set with `configure`, but the local parameter overrides the option if set.

Returns an object with the following properties:

* `language`: detected language
* `relevance`: integer value representing the relevance score
* `value`: HTML string with highlighting markup
* `secondBest`: object with the same structure for second-best heuristically detected language (may be absent)
