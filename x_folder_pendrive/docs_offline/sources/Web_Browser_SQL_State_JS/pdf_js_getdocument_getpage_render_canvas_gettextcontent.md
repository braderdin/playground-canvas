# pdf.js — getDocument getPage render canvas getTextContent

- Category: Web_Browser_SQL_State_JS
- Library ID: /mozilla/pdf.js
- Source: Context7 MCP

### Render PDF first page to canvas with pdf.js

Source: https://github.com/mozilla/pdf.js/blob/master/examples/learning/helloworld.html

Loads a PDF from a relative URL, renders its first page onto a canvas, and handles HiDPI screens by scaling the canvas dimensions. Requires setting the workerSrc property to the pdf.worker.mjs file and configuring CORS if using a remote URL.

```javascript
// If absolute URL from the remote server is provided, configure the CORS
// header on that server.
const url = "./helloworld.pdf";

// The workerSrc property shall be specified.
pdfjsLib.GlobalWorkerOptions.workerSrc = "../../node_modules/pdfjs-dist/build/pdf.worker.mjs";

// Asynchronous download PDF
const loadingTask = pdfjsLib.getDocument({ url });
const pdf = await loadingTask.promise;

// Fetch the first page
const page = await pdf.getPage(1);
const scale = 1.5;
const viewport = page.getViewport({ scale });

// Support HiDPI-screens.
const outputScale = window.devicePixelRatio || 1;

// Prepare canvas using PDF page dimensions
const canvas = document.getElementById("the-canvas");
const context = canvas.getContext("2d");
canvas.width = Math.floor(viewport.width * outputScale);
canvas.height = Math.floor(viewport.height * outputScale);
canvas.style.width = Math.floor(viewport.width) + "px";
canvas.style.height = Math.floor(viewport.height) + "px";
const transform = outputScale !== 1 ? [outputScale, 0, 0, outputScale, 0, 0] : null;

// Render PDF page into canvas context
const renderContext = {
  canvasContext: context,
  transform,
  viewport,
};
page.render(renderContext);
```

--------------------------------

### PDFPageProxy.render(): drawing a page onto a canvas

Source: https://github.com/mozilla/pdf.js/blob/master/src/display/api.js

Documents the RenderParameters accepted by PDFPageProxy.render() — `canvas` is the DOM Canvas the page is drawn onto, defaulting to the canvas of the `canvasContext` — and shows the render() method signature with its canvas/canvasContext/viewport parameters.

```javascript
/**
 * Page render parameters.
 * @typedef {object} RenderParameters
 * @property {HTMLCanvasElement|null} canvas - A DOM Canvas object. The default
 *   value is the canvas associated with the `canvasContext` parameter if no
 *   value is provided explicitly.
// ...
  /**
   * Begins the process of rendering a page to the desired context.
   * @param {RenderParameters} params - Page render parameters.
   * @returns {RenderTask} An object that contains a promise that is
   *   resolved when the page finishes rendering.
   */
  render({
    canvasContext,
    canvas = canvasContext.canvas,
    viewport,
    intent = "display",
    annotationMode = AnnotationMode.ENABLE,
    transform = null,
    background = null,
    optionalContentConfigPromise = null,
    annotationCanvasMap = null,
    pageColors = null,
    printAnnotationStorage = null,
    isEditing = false,
    recordImages = false,
    recordOperations = false,
    partialFrames = false,
    operationsFilter = null,
  }) {
```

--------------------------------

### Examples > Hello World Walkthrough > Document

Source: https://github.com/mozilla/pdf.js/blob/master/docs/contents/examples/index.md

The object structure of PDF.js loosely follows the structure of an actual PDF. At the top level there is a document object. From the document, more information and individual pages can be fetched. To get the document:

```js
pdfjsLib.getDocument({ url: "helloworld.pdf" })
```

Remember though that PDF.js uses promises, and the above will return a `PDFDocumentLoadingTask` instance that has a `promise` property which is resolved with the document object.

```js
var loadingTask = pdfjsLib.getDocument({ url: "helloworld.pdf" });
loadingTask.promise.then(function(pdf) {
  // you can now use *pdf* here
});
```

--------------------------------

### Get a page from PDF document

Source: https://github.com/mozilla/pdf.js/blob/master/docs/contents/examples/index.md

Shows how to fetch a specific page (page 1) from the loaded PDF document using pdf.getPage, which returns a promise.

```javascript
pdf.getPage(1).then(function(page) {
  // you can now use *page* here
});
```

--------------------------------

### Render a PDF page to a PNG in Node

Source: https://github.com/mozilla/pdf.js/blob/master/examples/node/pdf2png/pdf2png.mjs

Imports getDocument from pdfjs-dist's legacy build, creates a Node canvas via the document's canvasFactory, renders the page into the canvas context with page.render, and converts the canvas to a PNG buffer with canvas.toBuffer("image/png").

```javascript
import { getDocument } from "pdfjs-dist/legacy/build/pdf.mjs";
// ...
  const canvasFactory = pdfDocument.canvasFactory;
  const viewport = page.getViewport({ scale: 1.0 });
  const canvasAndContext = canvasFactory.create(
    viewport.width,
    viewport.height
  );
  const renderContext = {
    canvasContext: canvasAndContext.context,
    viewport,
  };

  const renderTask = page.render(renderContext);
  await renderTask.promise;
  // Convert the canvas to an image buffer.
  const image = canvasAndContext.canvas.toBuffer("image/png");
```
