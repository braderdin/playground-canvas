# htmx — hx-get hx-post hx-target hx-swap hx-trigger attributes

- Category: Modern_Web_JS_Runners
- Library ID: /bigskysoftware/htmx
- Source: Context7 MCP

### Main page: Load initial tab with hx-get and hx-trigger

Source: https://github.com/bigskysoftware/htmx/blob/master/www/content/examples/tabs-hateoas.md

This HTML snippet is placed on the main page to load the initial tab content into the #tabs div. It uses hx-get to fetch /tab1, hx-trigger with 'load delay:100ms' to delay the request, hx-target to target the #tabs element, and hx-swap to replace its innerHTML.

```html
<div id="tabs" hx-get="/tab1" hx-trigger="load delay:100ms" hx-target="#tabs" hx-swap="innerHTML"></div>
```

--------------------------------

### Target a div with hx-target

Source: https://github.com/bigskysoftware/htmx/blob/master/www/content/attributes/hx-target.md

Targets a div with id 'response-div' for swapping. The response from the /register URL will be appended to that div using hx-swap='beforeend'.

```html
<div>
    <div id="response-div"></div>
    <button hx-post="/register" hx-target="#response-div" hx-swap="beforeend">
        Register!
    </button>
</div>
```

--------------------------------

### hx-target: resolving the element to swap response content into

Source: https://github.com/bigskysoftware/htmx/blob/master/src/htmx.js

getTarget resolves the closest hx-target attribute value to an actual target element: the value 'this' resolves to the element carrying the attribute, any other value is used as an extended CSS selector (via querySelectorExt), and with no attribute the element itself is the target unless it is boosted (then the body). This implements the hx-target attribute and is used by issueAjaxRequest when issuing requests.

```javascript
  /**
   * @param {Element} elt
   * @returns {Node|Window|null}
   */
  function getTarget(elt) {
    const targetStr = getClosestAttributeValue(elt, 'hx-target')
    if (targetStr) {
      if (targetStr === 'this') {
        return findThisElement(elt, 'hx-target')
      } else {
        return querySelectorExt(elt, targetStr)
      }
    } else {
      const data = getInternalData(elt)
      if (data.boosted) {
        return getDocument().body
      } else {
        return elt
      }
    }
  }
```

--------------------------------

### POST request with hx-post

Source: https://github.com/bigskysoftware/htmx/blob/master/www/content/attributes/hx-post.md

Causes the button to issue a POST to /account/enable and swap the returned HTML into the innerHTML of the body. Use hx-target to control the target and hx-swap to control the swap strategy.

```html
<button hx-post="/account/enable" hx-target="body">
  Enable Your Account
</button>
```

--------------------------------

### Quick start: load htmx and use hx-post with hx-swap

Source: https://github.com/bigskysoftware/htmx/blob/master/README.md

Load htmx from a CDN and use the hx-post and hx-swap attributes to make a button issue an AJAX POST request to /clicked and replace the entire button with the response.

```html
<script src="https://cdn.jsdelivr.net/npm/htmx.org@2.0.11/dist/htmx.min.js"    
        integrity="sha384-2OatzQy1H+Zd/IIrjr1TcuDGqLXeHhbooAyJY1KdQMKnr4LZ22k31GBLdYKHmVjg" 
        crossorigin="anonymous"></script>
<!-- have a button POST a click via AJAX -->
<button hx-post="/clicked" hx-swap="outerHTML">
  Click Me
</button>
```
