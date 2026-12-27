# marked — parse renderer options markdown html javascript

- Category: Modern_Web_JS_Runners
- Library ID: /markedjs/marked
- Source: Context7 MCP

### Options

Source: https://github.com/markedjs/marked/blob/master/docs/USING_ADVANCED.md

|Member      |Type      |Default  |Since    |Notes         |
|:-----------|:---------|:--------|:--------|:-------------|
|async       |`boolean` |`false`  |4.1.0    |If true, `walkTokens` functions can be async and `marked.parse` will return a promise that resolves when all walk tokens functions resolve.|
|breaks      |`boolean` |`false`  |v0.2.7   |If true, add `<br>` on a single line break (copies GitHub behavior on comments, but not on rendered markdown files). Requires `gfm` be `true`.|
|gfm         |`boolean` |`true`   |v0.2.1   |If true, use approved [GitHub Flavored Markdown (GFM) specification](https://github.github.com/gfm/).|
|pedantic    |`boolean` |`false`  |v0.2.1   |If true, conform to the original `markdown.pl` as much as possible. Don't fix original markdown bugs or behavior. Set `gfm: false` when using `pedantic`.|
|renderer    |`object`  |`new Renderer()`|v0.3.0|An object containing functions to render tokens to HTML. See [extensibility](/using_pro) for more details.|
|silent      |`boolean` |`false`  |v0.2.7   |If true, errors caught by `marked.parse` / `marked.parseInline` are returned as an HTML error message instead of being thrown. Problems the lexer or parser recover from (an unknown token type, the infinite-loop guard) are logged with `console.error` instead of thrown.|
|tokenizer    |`object`  |`new Tokenizer()`|v1.0.0|An object containing functions to create tokens from markdown. See [extensibility](/using_pro) for more details.|
|walkTokens   |`function`  |`null`|v1.1.0|A function which is called for every token. See [extensibility](/using_pro) for more details.|

--------------------------------

### marked.parse(markdownString [, options])

Source: https://github.com/markedjs/marked/blob/master/docs/USING_ADVANCED.md

Parses a markdown string and returns the compiled HTML. When async is enabled, returns a promise that resolves to the HTML.

```APIDOC
## marked.parse(markdownString [, options])

### Description
Parses a markdown string and returns the compiled HTML. When async is enabled, returns a promise that resolves to the HTML.

### Method
Function

### Endpoint
`marked.parse(markdownString [, options])`

### Parameters
#### Arguments
- **markdownString** (string) - Required - String of markdown source to be compiled.
- **options** (object) - Optional - Hash of options. Can also use `marked.use` to set global options.

### Response
#### Success Response
Returns the compiled HTML string, or a promise resolving to the HTML string when async is enabled.

### Request Example
```js
import { marked } from 'marked';
marked.parse(markdownString [,options])
```

### Alternative using reference
When `async` is enabled, await the result of `marked.parse()` to get the HTML.

```js
import { marked } from 'marked';

marked.use({ async: true });
const html = await marked.parse('# Hello');
console.log(html); // <h1>Hello</h1>
```
```

--------------------------------

### Per-call `renderer` option accepts a Renderer instance

Source: https://github.com/markedjs/marked/blob/master/src/MarkedOptions.ts

In `MarkedOptions`, the options hash that can be passed per call to `marked.parse`, the `renderer` member is the per-call option: an object (a `_Renderer` instance) containing functions that render tokens to HTML. This is the per-call hook point for customizing how tokens such as raw HTML, links, and images are rendered.

```typescript
  /**
   * Type: object Default: new Renderer()
   *
   * An object containing functions to render tokens to HTML.
   */
  renderer?: _Renderer<ParserOutput, RendererOutput> | null;
```

--------------------------------

### Extending Marked > The Renderer : `renderer`

Source: https://github.com/markedjs/marked/blob/master/docs/USING_PRO.md

The renderer defines the HTML output of a given token. If you supply a `renderer` in the options object passed to `marked.use()`, any functions in the object will override the default handling of that token type.

--------------------------------

### renderer

Source: https://github.com/markedjs/marked/blob/master/docs/USING_PRO.md

<dt><code><strong>renderer</strong>(<i>object</i> token)</code></dt>
<dd>A function that reads a token and returns the generated HTML output string.

The renderer function has access to the parser in the `this` object, which can be used if any part of the token needs needs to be parsed further, such as any child tokens. The key functions that may be useful include:

<dl>
<dt><code><strong>this.parser.parse</strong>(<i>array</i> tokens)</code></dt>
<dd>Runs the block renderer functions (including any extensions) on the provided array of tokens, and returns the resulting HTML string output. This is used to generate the HTML from any child block-level tokens, for example if your extension is a "container"-type token (such as a blockquote) that can potentially include other block-level tokens inside.</dd>

<dt><code><strong>this.parser.parseInline</strong>(<i>array</i> tokens)</code></dt>
<dd>Runs the inline renderer functions (including any extensions) on the provided array of tokens, and returns the resulting HTML string output. This is used to generate the HTML from any child inline-level tokens.</dd>
</dl>
</dd>
