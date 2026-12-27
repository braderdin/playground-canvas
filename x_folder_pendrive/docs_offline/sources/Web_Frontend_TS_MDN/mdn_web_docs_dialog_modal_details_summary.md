# mdn-web-docs — dialog modal details summary

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### HTMLDialogElement.prototype.showModal()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/htmldialogelement/showmodal/index.md

Displays the dialog as a modal dialog over the top of any other dialogs or elements that might be visible. It places the dialog in the top layer with a ::backdrop pseudo-element and makes the rest of the containing document inert.

```APIDOC
## HTMLDialogElement.prototype.showModal()

### Description
Displays the dialog as a modal dialog, rendered in the top layer along with a `::backdrop` pseudo-element. Elements in the same document (outside the dialog and its descendants) become inert.

### Syntax
```javascript
showModal()
```

### Parameters
None.

### Return Value
- `undefined`

### Exceptions
- **InvalidStateError** (`DOMException`): Thrown if the dialog is already open and non-modal (for example, if previously opened via `show()`).

### Example
```javascript
const dialog = document.getElementById("dialog");
const openButton = document.getElementById("open");

openButton.addEventListener("click", () => {
  dialog.showModal();
});
```
```

--------------------------------

### HTMLDialogElement.showModal()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/htmldialogelement/index.md

Displays the dialog as a modal over any other dialogs, making content outside the dialog inert and blocking external interactions.

```APIDOC
## HTMLDialogElement.showModal()

### Description
Displays the dialog as a modal, over the top of any other dialogs that might be present. Everything outside the dialog is inert with interactions outside the dialog being blocked.

### Syntax
```javascript
dialogElement.showModal()
```

### Parameters
None.
```

--------------------------------

### Open and close a modal dialog with showModal() and close()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/htmldialogelement/showmodal/index.md

Core HTMLDialogElement usage: clicking the open button displays the dialog modally via showModal(), and clicking the close button dismisses it with close(). Everything outside the dialog is inert while it is open. This directly answers the 'HTMLDialogElement showModal close' part of the query. The repo contains no code that combines dialogs with range inputs or localStorage, so those terms have no answer here.

```javascript
const dialog = document.getElementById("dialog");
const openButton = document.getElementById("open");
const closeButton = document.getElementById("close");
const alertButton = document.getElementById("alert");

// Open button opens a modal dialog
openButton.addEventListener("click", () => {
  dialog.showModal();
});

// Alert button triggers an alert
alertButton.addEventListener("click", () => {
  alert("you clicked me!");
});

// Close button closes the dialog box
closeButton.addEventListener("click", () => {
  dialog.close();
});
```

--------------------------------

### Basic <summary> inside <details>

Source: https://github.com/mdn/content/blob/main/files/en-us/web/html/reference/elements/summary/index.md

Shows a basic <summary> used as the label for a <details> element. The details element is open by default.

```html
<details open>
  <summary>Overview</summary>
  <ol>
    <li>Cash on hand: $500.00</li>
    <li>Current invoice: $75.30</li>
    <li>Due date: 5/6/19</li>
  </ol>
</details>
```

--------------------------------

### Accessible modal dialog with autofocus, showModal() and close()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/html/reference/elements/dialog/index.md

From the <dialog> element reference ('Creating a modal dialog' example). Opens a native modal dialog with showModal() when a button is clicked and closes it with close(); the accompanying HTML of this same example places autofocus on the Close button so initial focus is set correctly when the modal opens, per the page's accessibility guidance.

```javascript
const dialog = document.querySelector("dialog");
const showButton = document.querySelector("dialog + button");
const closeButton = document.querySelector("dialog button");

// "Show the dialog" button opens the dialog modally
showButton.addEventListener("click", () => {
  dialog.showModal();
});

// "Close" button closes the dialog
closeButton.addEventListener("click", () => {
  dialog.close();
});
```
