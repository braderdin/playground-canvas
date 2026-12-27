# dompurify — sanitize allowed tags attributes xss protection

- Category: Modern_Web_JS_Runners
- Library ID: /cure53/dompurify
- Source: Context7 MCP

### DOMPurify sanitize with ALLOWED_TAGS and KEEP_CONTENT config

Source: https://github.com/cure53/dompurify/blob/main/demos/config-demo.html

Use this snippet to sanitize HTML with a custom configuration that only allows <p> tags and text nodes, and removes content of disallowed tags (KEEP_CONTENT: false). The dirty HTML includes a style tag with an expression-based XSS attempt and an iframe with a JavaScript URL, which are removed. The sanitized output is set as innerHTML of an element with id 'sanitized'.

```javascript
'use strict'; // Assuming DOMPurify is globally available // import DOMPurify from 'dompurify'; // Uncomment if using ES6 modules // Specify dirty HTML const dirty = ` <p>HELLO</p><style>*{x:expression(alert(1))}</style> <iframe/\/src=JavScript:alert&lpar;1)></ifrAMe><br>goodbye</p><h1>not me!</h1> `; // Specify a configuration directive, only <P> elements allowed // Note: We want to also keep <p>'s text content, so we add #text too const config = { ALLOWED_TAGS: ['p', '#text'], KEEP_CONTENT: false }; // Clean HTML string and write into our DIV const clean = DOMPurify.sanitize(dirty, config); document.getElementById('sanitized').innerHTML = clean;
```

--------------------------------

### DOMPurify advanced config example

Source: https://github.com/cure53/dompurify/blob/main/demos/advanced-config-demo.html

Demonstrates DOMPurify's advanced configuration options: ALLOWED_TAGS, KEEP_CONTENT, ADD_ATTR, ADD_TAGS, and RETURN_DOM. The dirty HTML includes a style with an expression() XSS attempt and a malformed iframe, and the config allows only <p> and text nodes, removes content from non-allow-listed nodes, permits the kitty-litter attribute and custom tags ying/yang, and returns a DOM object. The sanitized result is written into the element with id 'sanitized'.

```javascript
// Use strict mode
'use strict';

// Import DOMPurify if you're using modules, otherwise assume it's globally available
// import DOMPurify from 'dompurify'; // Uncomment if using ES6 modules

// Specify dirty HTML
const dirty = `
<p kitty-litter="yes" french-fries="no">HELLO</p>
<style>*{x:expression(alert(1))}</style>
<ying><yang><bang>123456</bang></ying></yang>
<iframe/\/src=JavScript:alert&lpar;1)></ifrAMe><br>goodbye</p><h1>not me!</h1>
`;

// Specify a configuration directive
const config = {
  ALLOWED_TAGS: ['p', '#text'], // only <P> and text nodes
  KEEP_CONTENT: false, // remove content from non-allow-listed nodes too
  ADD_ATTR: ['kitty-litter'], // permit kitty-litter attributes
  ADD_TAGS: ['ying', 'yang'], // permit additional custom tags
  RETURN_DOM: true // return a document object instead of a string
};

// Clean HTML string and write into our DIV
const clean = DOMPurify.sanitize(dirty, config);

// Grab innerHTML from returned clean body node
document.getElementById('sanitized').innerHTML = clean.innerHTML;
```

--------------------------------

### Tight allow-list for comments or Markdown

Source: https://github.com/cure53/dompurify/wiki/Security-Goals-&-Threat-Model

Permits only a handful of formatting tags and attributes. Safe because it only narrows, never uses ADD_*. URL attributes are still validated, so dangerous hrefs are removed.

```javascript
const clean = DOMPurify.sanitize(dirty, {
  ALLOWED_TAGS: ['b', 'i', 'em', 'strong', 'a', 'p', 'ul', 'ol', 'li',
                 'code', 'pre', 'br', 'blockquote'],
  ALLOWED_ATTR: ['href', 'title']
});
element.innerHTML = clean;
```

--------------------------------

### Attributes

Source: https://github.com/cure53/dompurify/wiki/Security-Goals-&-Threat-Model

| Attribute(s) | Default | Why it's dangerous | Guidance |
|---|---|---|---|
| `on*` (every event handler) | forbidden | Direct script execution. | Never allow-list these. |
| `href`, `src`, `action`, `cite`, `poster`, `background`, `srcset`, `xlink:href` | allowed (URI-validated) | URL sinks (`javascript:`, `data:`, ...), but DOMPurify keeps them and checks the value against `ALLOWED_URI_REGEXP`. The risk is removing that check, not the attribute itself. | Don't weaken the URL check: avoid `ALLOW_UNKNOWN_PROTOCOLS`, a loosened `ALLOWED_URI_REGEXP`, or adding these to `ADD_URI_SAFE_ATTR`. |
| `formaction`, `data`, `ping`, `imagesrcset` | forbidden | URL / navigation sinks that are **not** in the default list. | If you add them, make sure they still pass URI validation - never via `ADD_URI_SAFE_ATTR`. |
| `srcdoc` (on `iframe`) | forbidden | **Landmine - "people think it's safe because it's just an attribute."** Its value is a complete HTML document parsed in a nested context, and DOMPurify does **not** recurse into it. With `iframe`+`srcdoc` allowed, `<iframe srcdoc="<img src=x onerror=alert(1)>">` executes. (`SAFE_FOR_XML` only incidentally catches `srcdoc` values with rawtext closers like `</script>`; `onerror`/`onload` payloads pass.) | Don't add it. If you truly must, sanitize the inner document yourself, separately, before composing it. |
| `style` | allowed | DOMPurify keeps inline CSS but does **not** sanitize it - CSS-based exfiltration (attribute-selector + resource URLs) is out of scope, as is legacy `expression()`. | `FORBID_ATTR: ['style']` if you don't need inline CSS. |
| `id`, `name` | allowed | DOM clobbering; `name` on form children clobbers form properties. | Enable `SANITIZE_NAMED_PROPS` (prefixes them `user-content-`) and keep `SANITIZE_DOM` on. |
| custom `data-*` | allowed | DOMPurify can't know your app later reads `data-target` as a URL or HTML - if it does, you've made a sink DOMPurify never validated. | Don't read user-controlled `data-*` as URLs/HTML without your own validation; `ALLOW_DATA_ATTR: false` drops them all. |
| `xmlns` (namespace declarations) | allowed | Needed for SVG/MathML; misuse is foreign-content / namespace confusion, which the per-node namespace check exists to contain. | Leave the namespace check on; don't set an unusual `NAMESPACE` / `PARSER_MEDIA_TYPE` without reason. |
| `is` | forbidden | Turns a benign built-in into a customized built-in element with attached behavior. | Avoid unless your `CUSTOM_ELEMENT_HANDLING` policy is narrow. |
| `for` | allowed on `<label>`/`<output>` only | Legit on `<label>`/`<output>`; on any other element it is the [declarative partial updates](https://github.com/WICG/declarative-partial-updates) patch-target wiring that teleports/removes DOM ranges *after* sanitization. DOMPurify keeps it on `<label>`/`<output>` and drops it elsewhere, gated on `SAFE_FOR_XML`. | Don't re-add it via an after-hook; don't disable `SAFE_FOR_XML`. |
| `patchsrc` | forbidden | Declarative-partial-updates remote-fetch directive: pulls remote markup and applies it as a patch (script-loading for CSP). Dropped outright, gated on `SAFE_FOR_XML`. | Don't add it via `ADD_ATTR`; don't disable `SAFE_FOR_XML`. |
| `autofocus` (with a handler / `tabindex`) | forbidden | Auto-triggers focus, which can fire an `onfocus` handler with no user interaction - an *execution amplifier* (this shape appeared in the CVE-2026-41238 default-config bypass). | Don't add it alongside handler attributes. |
| `target` | forbidden | If added, `target=_blank` enables reverse-tabnabbing via `window.opener`; `<base target>` redirects navigation. | If you add it, enforce `rel="noopener"` semantics downstream. |
| `dirname` | forbidden | Smuggles extra form-field values on submit. | Avoid on form controls. |

--------------------------------

### DOMPurify Configuration with ALLOWED_TAGS and KEEP_CONTENT

Source: https://github.com/cure53/dompurify/blob/main/demos/README.md

Configures DOMPurify to only allow <p> and #text, removing content from non-allowed nodes.

```javascript
// Specify a configuration directive, only <P> elements allowed
// Note: We want to also keep <p>'s text content, so we add #text too
const config = { ALLOWED_TAGS: ['p', '#text'], KEEP_CONTENT: false };

// Clean HTML string and write into our DIV
const clean = DOMPurify.sanitize(dirty, config);
```
