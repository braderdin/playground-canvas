# mdn-web-docs — web workers postmessage offscreencanvas performance api

- Category: Vanilla_JS_Browser_APIs
- Library ID: /mdn/content
- Source: Context7 MCP

### Transfer control to an OffscreenCanvas on a worker

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/htmlcanvaselement/transfercontroltooffscreen/index.md

Transfers canvas control to an OffscreenCanvas and passes it as a transferable object to a Web Worker via postMessage().

```javascript
const offscreen = document.querySelector("canvas").transferControlToOffscreen();
const worker = new Worker("my-worker-url.js");
worker.postMessage({ canvas: offscreen }, [offscreen]);
```

--------------------------------

### Animate an OffscreenCanvas in a dedicated worker

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/dedicatedworkerglobalscope/requestanimationframe/index.md

Transfers canvas control from the main thread to a dedicated worker and runs an animation loop using requestAnimationFrame(). The main thread controls the animation lifecycle via postMessage.

```html
<canvas width="100" height="100"></canvas>
```

```javascript
const worker = new Worker("worker.js");

// Transfer canvas control to the worker
const offscreenCanvas = document
  .querySelector("canvas")
  .transferControlToOffscreen();

// Start the animation
worker.postMessage(
  {
    type: "start",
    canvas: offscreenCanvas,
  },
  [offscreenCanvas],
);

// Stop the animation after 5 seconds
setTimeout(() => {
  worker.postMessage({
    type: "stop",
  });
}, 5000);
```

```javascript
let ctx;
let pos = 0;
let animationId;
let isRunning = false;
let lastTime = 0;

function draw(currentTime) {
  if (!isRunning) return;

  // Calculate delta time for smooth animation
  if (lastTime === 0) lastTime = currentTime;
  const deltaTime = (currentTime - lastTime) / 1000;
  lastTime = currentTime;

  // Clear and draw the moving rectangle
  ctx.clearRect(0, 0, 100, 100);
  ctx.fillRect(pos, 0, 10, 10);
  pos += 50 * deltaTime; // Move 50 pixels per second

  // Loop the animation
  if (pos > 100) pos = -10;

  animationId = self.requestAnimationFrame(draw);
}

self.addEventListener("message", (e) => {
  if (e.data.type === "start") {
    const transferredCanvas = e.data.canvas;
    ctx = transferredCanvas.getContext("2d");
    isRunning = true;
    lastTime = 0;
    animationId = self.requestAnimationFrame(draw);
  }
  if (e.data.type === "stop") {
    isRunning = false;
    if (animationId) {
      self.cancelAnimationFrame(animationId);
    }
  }
});
```

--------------------------------

### Examples > Asynchronous display of frames produced by an `OffscreenCanvas`

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/offscreencanvas/index.md

Another way to use the `OffscreenCanvas` API, is to call {{domxref("HTMLCanvasElement.transferControlToOffscreen", "transferControlToOffscreen()")}} on a {{HTMLElement("canvas")}} element, either on a [worker](/en-US/docs/Web/API/Web_Workers_API) or the main thread, which will return an `OffscreenCanvas` object from an {{domxref("HTMLCanvasElement")}} object from the main thread. Calling {{domxref("OffscreenCanvas.getContext", "getContext()")}} will then obtain a rendering context from that `OffscreenCanvas`.

The `main.js` script (main thread) may look like this:

While the `offscreen-canvas.js` script (worker thread) can look like this:

It's also possible to use {{domxref("Window.requestAnimationFrame", "requestAnimationFrame()")}} in workers:

For a full example, see the [OffscreenCanvas example source](https://github.com/mdn/dom-examples/tree/main/web-workers/offscreen-canvas-worker) on GitHub or run the [OffscreenCanvas example live](https://mdn.github.io/dom-examples/web-workers/offscreen-canvas-worker/).

--------------------------------

### Draw to OffscreenCanvasRenderingContext2D in a worker

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/offscreencanvasrenderingcontext2d/index.md

In the worker thread, retrieves the transferred OffscreenCanvas from the message event and gets its 2D context to draw a red rectangle. Use this after the main thread posts the OffscreenCanvas to the worker.

```javascript
onmessage = (event) => {
  const canvas = event.data.canvas;
  const offCtx = canvas.getContext("2d");
  // draw to the offscreen canvas context
  offCtx.fillStyle = "red";
  offCtx.fillRect(0, 0, 100, 100);
};
```

--------------------------------

### postMessage(message, transfer)

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/dedicatedworkerglobalscope/postmessage/index.md

Sends a message from a dedicated worker to the main thread that spawned it. Supports sending structured cloneable data and transferring ownership of transferable objects.

```APIDOC
## postMessage

### Description
Sends a message to the main thread that spawned the dedicated worker. Data passed to the method is copied via the structured clone algorithm, or ownership of transferable objects can be transferred.

### Syntax
```javascript
postMessage(message)
postMessage(message, transfer)
postMessage(message, options)
```

### Parameters
- **message** (any) - Required - The object to deliver to the main thread; delivered in the `data` property of the `message` event. May be any value or JavaScript object handled by the structured clone algorithm.
- **transfer** (Array) - Optional - An optional array of transferable objects to transfer ownership of to the main thread. Transferred objects are no longer usable on the sending side.
- **options** (Object) - Optional - An optional configuration object containing:
  - **transfer** (Array) - Optional - Has the same meaning as the `transfer` parameter.

### Return Value
- **undefined** - None.

### Example
```javascript
onmessage = (e) => {
  console.log("Message received from main script");
  const workerResult = `Result: ${e.data[0] * e.data[1]}`;
  console.log("Posting message back to main script");
  postMessage(workerResult);
};
```
```
