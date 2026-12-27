# codemirror — EditorView EditorState extensions language theme

- Category: IDE_Web_Editor_Desktop
- Library ID: /websites/codemirror_net
- Source: Context7 MCP

### EditorView > theme

Source: https://codemirror.net/docs/ref/

`static **theme**(spec: Object<StyleSpec>, options⁠?: {dark⁠?: boolean}) → Extension`

Create a theme extension. The first argument can be a `style-mod` style spec providing the styles for the theme. These will be prefixed with a generated class for the style.

Because the selectors will be prefixed with a scope class, rule that directly match the editor's wrapper element—to which the scope class will be added—need to be explicitly differentiated by adding an `&` to the selector for that element—for example `&.cm-focused`.

When `dark` is set to true, the theme will be marked as dark, which will cause the `&dark` rules from base themes to be used (as opposed to `&light` when a light theme is active).

--------------------------------

### static theme(spec: Object<StyleSpec>, options?: {dark?: boolean}) → Extension

Source: https://codemirror.net/docs/ref/

Creates a theme extension from a style-mod style spec. The styles are prefixed with a generated class for the theme. When the dark option is set to true, the theme is marked as dark, causing &dark rules from base themes to be used.

```APIDOC
## static theme(spec: Object<StyleSpec>, options?: {dark?: boolean}) → Extension

### Description
Creates a theme extension. The first argument can be a `style-mod` style spec providing the styles for the theme. These will be prefixed with a generated class for the style. Because the selectors will be prefixed with a scope class, rule that directly match the editor's wrapper element—to which the scope class will be added—need to be explicitly differentiated by adding an `&` to the selector for that element—for example `&.cm-focused`. When `dark` is set to true, the theme will be marked as dark, which will cause the `&dark` rules from base themes to be used (as opposed to `&light` when a light theme is active).

### Parameters
- **spec** (Object<StyleSpec>) - Required - A style-mod style spec providing the styles for the theme.
- **options** ({dark?: boolean}) - Optional - An object with a `dark` boolean option to mark the theme as dark.

### Returns
- **Extension** - The theme extension.
```

--------------------------------

### Create a theme with EditorView.theme

Source: https://codemirror.net/docs/guide/

Defines a theme extension that scopes CSS rules to the editor's unique class. The & character marks the wrapper element position, required for rules like .cm-focused. The example sets the default text color to darkorange and focused text to orange.

```javascript
import {EditorView} from "@codemirror/view"

let view = new EditorView({
  extensions: EditorView.theme({
    ".cm-content": {color: "darkorange"},
    "&.cm-focused .cm-content": {color: "orange"}
  })
})
```

--------------------------------

### Enable syntax highlighting and language support

Source: https://codemirror.net/docs/migration/

Adds JavaScript language support and a default highlight style to the editor. The javascript() extension enables JavaScript highlighting and indentation, while syntaxHighlighting(defaultHighlightStyle) applies the default highlight style.

```javascript
import {syntaxHighlighting, defaultHighlightStyle} from "@codemirror/language"
import {javascript} from "@codemirror/lang-javascript"

  // Add these extensions
  javascript(),
  syntaxHighlighting(defaultHighlightStyle),
```

--------------------------------

### Migration Guide > Creating an Editor

Source: https://codemirror.net/docs/migration/

`EditorView` from the view package is roughly the equivalent of the `CodeMirror` class from 5.x. This is a stateful object that manages the editor's DOM representation and basic user interaction.

The `parent` option makes the editor append itself to a given node in the DOM. We'll just crudely pass `document.body` there in these examples, but you'll usually pass your custom mount point there. It is also possible not to provide it and, after creating the editor, manually insert `view.dom` somewhere.

The new editor view comes with a bit less built-in behavior than the old `CodeMirror` class, though. By default it doesn't provide things like key bindings and an undo history.

To add a history and a default set of key bindings, we must add a few extensions to the editor. Configuration lives in the state, so in order to do that we'll have to create an editor state and provide that to the view.

Next, in order to highlight source code, we have to load a language package and a highlight style, and make sure those are enabled.

This gives you an editor with JavaScript highlighting and indentation.

A line number gutter is also available as an extension, as are features like rectangular selection and highlighting of non-printing characters.

By default, the view will show the browser's native selection. If you prefer something closer to the old custom-drawn selection, use the `drawSelection` extension. You can also enable multiple selections.
