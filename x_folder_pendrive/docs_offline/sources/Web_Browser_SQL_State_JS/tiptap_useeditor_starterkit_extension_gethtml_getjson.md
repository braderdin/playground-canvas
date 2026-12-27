# tiptap — useEditor StarterKit Extension getHTML getJSON

- Category: Web_Browser_SQL_State_JS
- Library ID: /ueberdosis/tiptap-docs
- Source: Context7 MCP

### getHTML()

Source: https://github.com/ueberdosis/tiptap-docs/blob/main/content/docs/editor/api/editor.mdx

Returns the current editor document as HTML. This method is useful for retrieving the content in HTML format.

```APIDOC
## getHTML()

### Description
Returns the current editor document as HTML.

### Method
getHTML()

### Parameters
None

### Returns
string - The HTML representation of the editor content.

### Example
```js
editor.getHTML()
```
```

--------------------------------

### Get editor content as HTML, JSON, or plain text

Source: https://github.com/ueberdosis/tiptap-docs/blob/main/content/docs/editor/core-concepts/persistence.mdx

Use these methods to read the current editor content in different formats. getJSON() is recommended for persistence, getHTML() for rendering, and getText() for plain-text needs.

```javascript
editor.getHTML() // the content as an HTML string
editor.getJSON() // the content as a ProseMirror JSON document
editor.getText() // the content as plain text, with all formatting stripped
```

--------------------------------

### getJSON()

Source: https://github.com/ueberdosis/tiptap-docs/blob/main/content/docs/editor/api/editor.mdx

Returns the current editor document as JSON. This method is useful for retrieving the content in a structured JSON format.

```APIDOC
## getJSON()

### Description
Returns the current editor document as JSON.

### Method
getJSON()

### Parameters
None

### Returns
object - The JSON representation of the editor content.

### Example
```js
editor.getJSON()
```
```

--------------------------------

### Methods > getJSON()

Source: https://github.com/ueberdosis/tiptap-docs/blob/main/content/docs/editor/api/editor.mdx

Returns the current editor document as JSON.

--------------------------------

### Methods > getHTML()

Source: https://github.com/ueberdosis/tiptap-docs/blob/main/content/docs/editor/api/editor.mdx

Returns the current editor document as HTML
