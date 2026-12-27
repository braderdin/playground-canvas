# mdn-web-docs — intersectionobserver mutationobserver resizeobserver

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### new ResizeObserver(callback)

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/resizeobserver/resizeobserver/index.md

Constructs a new ResizeObserver object to monitor and report changes to an Element's content or border box, or an SVGElement's bounding box.

```APIDOC
## new ResizeObserver(callback)

### Description
The `ResizeObserver` constructor creates a new `ResizeObserver` object, which can be used to report changes to the content or border box of an `Element` or the bounding box of an `SVGElement`.

### Syntax
```js
new ResizeObserver(callback)
```

### Parameters
- **callback** (`function`) - The function called whenever an observed resize occurs. It receives the following arguments:
  - **entries** (`ResizeObserverEntry[]`) - An array of `ResizeObserverEntry` objects that can be used to access the new dimensions of the element after each change.
  - **observer** (`ResizeObserver`) - A reference to the `ResizeObserver` itself.

### Return Value
A new `ResizeObserver` instance.

### Example
```js
const resizeObserver = new ResizeObserver((entries) => {
  for (const entry of entries) {
    if (entry.contentBoxSize) {
      if (entry.contentBoxSize[0]) {
        h1Elem.style.fontSize = `${Math.max(1.5, entry.contentBoxSize[0].inlineSize / 200)}rem`;
        pElem.style.fontSize = `${Math.max(1, entry.contentBoxSize[0].inlineSize / 600)}rem`;
      } else {
        h1Elem.style.fontSize = `${Math.max(1.5, entry.contentBoxSize.inlineSize / 200)}rem`;
        pElem.style.fontSize = `${Math.max(1, entry.contentBoxSize.inlineSize / 600)}rem`;
      }
    } else {
      h1Elem.style.fontSize = `${Math.max(1.5, entry.contentRect.width / 200)}rem`;
      pElem.style.fontSize = `${Math.max(1, entry.contentRect.width / 600)}rem`;
    }
  }
  console.log("Size changed");
});

resizeObserver.observe(divElem);
```
```

--------------------------------

### Configure basic MutationObserver observing childList and subtree

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/mutationobserver/observe/index.md

Instantiate a MutationObserver with a callback and call observe() with target element and options specifying subtree and childList monitoring.

```javascript
// create a new instance of `MutationObserver` named `observer`,
// passing it a callback function
const observer = new MutationObserver(() => {
  console.log("callback that runs when observer is triggered");
});

// call `observe()`, passing it the element to observe, and the options object
observer.observe(document.querySelector("#element-to-observe"), {
  subtree: true,
  childList: true,
});
```

--------------------------------

### IntersectionObserver()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/intersectionobserver/intersectionobserver/index.md

Creates and returns a new IntersectionObserver instance to monitor target visibility. Call its observe() method to start observing target elements.

```APIDOC
## IntersectionObserver()

### Description
Creates a new `IntersectionObserver` object which can be used to watch for the visibility of a target element within the specified `root` crossing through any of the specified visibility `threshold`s.

### Return Value
A new `IntersectionObserver` instance.

### Exceptions
- **SyntaxError** (`DOMException`): The specified `rootMargin` or `scrollMargin` is invalid.
- **RangeError**: One or more of the values in `threshold` is outside the range 0.0 to 1.0.

### Examples
```js
let observer = new IntersectionObserver(myObserverCallback, { threshold: 0.1 });
```
```

--------------------------------

### Track resize and intersection events for image loading

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/htmlimageelement/sizes/index.md

Uses ResizeObserver and IntersectionObserver to display container width updates and log image entry and load status.

```javascript
// Logging
const images = document.querySelectorAll(".img-square img");
const widthLabel = document.getElementById("width-label");

function updateWidthLabel() {
  widthLabel.textContent = `${document.getElementById("resizable").offsetWidth}px`;
}

updateWidthLabel();
new ResizeObserver(updateWidthLabel).observe(
  document.getElementById("resizable"),
);

images.forEach((img) => {
  if (img.complete) {
    log(`Already cached: ${img.currentSrc} (${img.offsetWidth}px)`);
  }
  img.addEventListener("load", () => {
    log(`Loaded: ${img.currentSrc} (${img.offsetWidth}px container)`);
  });
});

const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        const img = entry.target;
        log(`Entered viewport: ${img.alt}`);
        observer.unobserve(img);
      }
    });
  },
  {
    root: document.getElementById("scroll-container"),
    rootMargin: "0px",
    threshold: 0.1,
  },
);

images.forEach((img) => observer.observe(img));
```

--------------------------------

### Observing child elements with MutationObserver

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/mutationobserver/mutationobserver/index.md

Sets up a MutationObserver to log additions and removals of li child elements in a list, disconnecting the observer once the container becomes empty.

```html
<button id="add">Add child</button>
<button id="remove">Remove child</button>
<button id="reset">Reset example</button>

<ul id="container"></ul>

<pre id="log"></pre>
```

```css
#container,
#log {
  height: 150px;
  overflow: scroll;
}

#container li {
  background-color: paleturquoise;
  margin: 0.5rem;
}
```

```js
const add = document.querySelector("#add");
const remove = document.querySelector("#remove");
const reset = document.querySelector("#reset");
const container = document.querySelector("#container");
const log = document.querySelector("#log");

let namePrefix = 0;

add.addEventListener("click", () => {
  const newItem = document.createElement("li");
  newItem.textContent = `item ${namePrefix}`;
  container.appendChild(newItem);
  namePrefix++;
});

remove.addEventListener("click", () => {
  const itemToRemove = document.querySelector("li");
  if (itemToRemove) {
    itemToRemove.parentNode.removeChild(itemToRemove);
  }
});

reset.addEventListener("click", () => {
  document.location.reload();
});

function logChanges(records, observer) {
  for (const record of records) {
    for (const addedNode of record.addedNodes) {
      log.textContent = `Added: ${addedNode.textContent}\n${log.textContent}`;
    }
    for (const removedNode of record.removedNodes) {
      log.textContent = `Removed: ${removedNode.textContent}\n${log.textContent}`;
    }
    if (record.target.childNodes.length === 0) {
      log.textContent = `Disconnected\n${log.textContent}`;
      observer.disconnect();
    }
    console.log(record.target.childNodes.length);
  }
}

const observerOptions = {
  childList: true,
  subtree: true,
};

const observer = new MutationObserver(logChanges);
observer.observe(container, observerOptions);
```
