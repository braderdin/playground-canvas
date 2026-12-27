# mdn-web-docs — dom queryselector createelement classlist event delegation

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### Implement event delegation using event.target

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/event/target/index.md

Demonstrates using event.target to identify the specific child element clicked within a parent container.

```javascript
// Make a list
const ul = document.createElement("ul");
document.body.appendChild(ul);

const li1 = document.createElement("li");
const li2 = document.createElement("li");
ul.appendChild(li1);
ul.appendChild(li2);

function hide(evt) {
  // evt.target refers to the clicked <li> element
  // This is different from evt.currentTarget, which would refer to the parent <ul> in this context
  evt.target.style.visibility = "hidden";
}

// Attach the listener to the list
// It will fire when each <li> is clicked
ul.addEventListener("click", hide);
```

--------------------------------

### Element.prototype.classList

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/element/classlist/index.md

The read-only classList property returns a live DOMTokenList collection of the class attributes of the element. It allows inspecting and modifying the classes assigned to an element.

```APIDOC
## Element.prototype.classList

### Description
The read-only `classList` property of the `Element` interface contains a live `DOMTokenList` collection representing the `class` attribute of the element. It can be used to read and manipulate the element's classes.

### Property Value
- **Type**: `DOMTokenList`
- **Description**: A live `DOMTokenList` object representing the contents of the element's `class` attribute. If the attribute is unset or empty, an empty `DOMTokenList` with `length` equal to `0` is returned.

### Notes
- While the property reference itself is read-only, assigning directly to `element.classList` forwards the assignment to `DOMTokenList.value`.
- Provides methods such as `add()`, `remove()`, `replace()`, `toggle()`, and `contains()` to manipulate classes.

### Example
```js
const div = document.createElement("div");
div.classList = "foo"; // forwarded to classList.value

// Add and remove classes
div.classList.remove("foo");
div.classList.add("another-class");

// Toggle class presence
div.classList.toggle("visible");
div.classList.toggle("visible", i < 10);

// Check if a class exists
console.log(div.classList.contains("foo"));

// Add or remove multiple classes
div.classList.add("foo", "bar", "baz");
div.classList.remove("foo", "bar", "baz");

// Replace class "foo" with "bar"
div.classList.replace("foo", "bar");
```
```

--------------------------------

### Manipulate element classes with classList

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/element/classlist/index.md

Modify an element's classes using classList assignment and DOMTokenList methods like add(), remove(), toggle(), contains(), and replace().

```javascript
const div = document.createElement("div");
div.classList = "foo"; // forwarded to classList.value

// our starting state: <div class="foo"></div>
console.log(div.outerHTML);

// use the classList API to remove and add classes
div.classList.remove("foo");
div.classList.add("another-class");

// <div class="another-class"></div>
console.log(div.outerHTML);

// if visible is set remove it, otherwise add it
div.classList.toggle("visible");

// add/remove visible, depending on test conditional, i less than 10
div.classList.toggle("visible", i < 10);

// false
console.log(div.classList.contains("foo"));

// add or remove multiple classes
div.classList.add("foo", "bar", "baz");
div.classList.remove("foo", "bar", "baz");

// add or remove multiple classes using spread syntax
const cls = ["foo", "bar"];
div.classList.add(...cls);
div.classList.remove(...cls);

// replace class "foo" with class "bar"
div.classList.replace("foo", "bar");
```

--------------------------------

### Element: classList property

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/element/classlist/index.md

The read-only **`classList`** property of the {{domxref("Element")}} interface contains a live {{domxref("DOMTokenList")}} collection representing the `class` attribute of the element. This can then be used to manipulate the class list.

Using `classList` is a convenient alternative to accessing an element's list of classes as a space-delimited string via {{domxref("element.className")}}.

--------------------------------

### querySelector(selectors)

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/element/queryselector/index.md

Returns the first descendant element of the element on which it is invoked that matches the specified group of CSS selectors. If no matches are found, returns null.

```APIDOC
## querySelector(selectors)

### Description
Returns the first element that is a descendant of the element on which it is invoked that matches the specified group of selectors.

### Syntax
```js
querySelector(selectors)
```

### Parameters
- **selectors** (string) - Required. A string containing one or more valid CSS selectors to match.

### Return Value
- **Element | null** - The first descendant element matching the specified group of selectors, or `null` if no match is found.

### Exceptions
- **SyntaxError** (`DOMException`) - Thrown if the specified `selectors` string is not a valid CSS selector string.
```
