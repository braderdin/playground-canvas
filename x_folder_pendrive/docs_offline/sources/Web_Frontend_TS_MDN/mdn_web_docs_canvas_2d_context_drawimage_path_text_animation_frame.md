# mdn-web-docs — canvas 2d context drawimage path text animation frame

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### Canvas 2D drawImage animation loop with requestAnimationFrame (animated solar system)

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/canvas_api/tutorial/basic_animations/index.md

The draw() function of MDN's basic animations tutorial renders animated frames to a 2D canvas: it clears the canvas, applies transforms, draws image sprites via ctx.drawImage() (earth, moon, sun) at positions computed per frame, and re-schedules itself with window.requestAnimationFrame(draw) to produce a smooth per-frame animation loop.

```javascript
function draw() {
  ctx.globalCompositeOperation = "destination-over";
  ctx.clearRect(0, 0, 300, 300); // clear canvas

  ctx.fillStyle = "rgb(0 0 0 / 40%)";
  ctx.strokeStyle = "rgb(0 153 255 / 40%)";
  ctx.save();
  ctx.translate(150, 150);

  // Earth
  const time = new Date();
  ctx.rotate(
    ((2 * Math.PI) / 60) * time.getSeconds() +
      ((2 * Math.PI) / 60000) * time.getMilliseconds(),
  );
  ctx.translate(105, 0);
  ctx.fillRect(0, -12, 40, 24); // Shadow
  ctx.drawImage(earth, -12, -12);

  // Moon
  ctx.save();
  ctx.rotate(
    ((2 * Math.PI) / 6) * time.getSeconds() +
      ((2 * Math.PI) / 6000) * time.getMilliseconds(),
  );
  ctx.translate(0, 28.5);
  ctx.drawImage(moon, -3.5, -3.5);
  ctx.restore();

  ctx.restore();

  ctx.beginPath();
  ctx.arc(150, 150, 105, 0, Math.PI * 2, false); // Earth orbit
  ctx.stroke();

  ctx.drawImage(sun, 0, 0, 300, 300);

  window.requestAnimationFrame(draw);
}

init();
```

--------------------------------

### CanvasRenderingContext2D.prototype.drawImage()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/canvasrenderingcontext2d/drawimage/index.md

Renders an image onto the canvas destination context. Supports 3-argument, 5-argument, and 9-argument forms to allow drawing at specific coordinates, scaling width and height, or slicing a source sub-rectangle.

```APIDOC
## CanvasRenderingContext2D.prototype.drawImage()

### Description
The `CanvasRenderingContext2D.drawImage()` method provides different ways to draw an image onto the canvas.

### Syntax
```javascript
drawImage(image, dx, dy)
drawImage(image, dx, dy, dWidth, dHeight)
drawImage(image, sx, sy, sWidth, sHeight, dx, dy, dWidth, dHeight)
```

### Parameters
- **image** (CanvasImageSource) - Required - An element to draw into the context (`HTMLImageElement`, `SVGImageElement`, `HTMLVideoElement`, `HTMLCanvasElement`, `ImageBitmap`, `OffscreenCanvas`, or `VideoFrame`).
- **sx** (number) - Optional - The x-axis coordinate of the top left corner of the sub-rectangle of the source `image` to draw into the destination context.
- **sy** (number) - Optional - The y-axis coordinate of the top left corner of the sub-rectangle of the source `image` to draw into the destination context.
- **sWidth** (number) - Optional - The width of the sub-rectangle of the source `image` to draw into the destination context. Defaults to the rest of the image from `sx`.
- **sHeight** (number) - Optional - The height of the sub-rectangle of the source `image` to draw into the destination context. Defaults to the rest of the image from `sy`.
- **dx** (number) - Required - The x-axis coordinate in the destination canvas at which to place the top-left corner of the source `image`.
- **dy** (number) - Required - The y-axis coordinate in the destination canvas at which to place the top-left corner of the source `image`.
- **dWidth** (number) - Optional - The width to draw the `image` in the destination canvas, allowing scaling.
- **dHeight** (number) - Optional - The height to draw the `image` in the destination canvas, allowing scaling.

### Return Value
- `undefined` - None.

### Exceptions
- **InvalidStateError** (`DOMException`) - Thrown when the image has no image data or if the canvas or source rectangle width or height is zero.
- **TypeMismatchError** (`DOMException`) - Thrown when a `null` or `undefined` image is passed as parameter.
```

--------------------------------

### CanvasRenderingContext2D: fillText() method

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/canvasrenderingcontext2d/filltext/index.md

The {{domxref("CanvasRenderingContext2D")}} method
**`fillText()`**, part of the Canvas 2D API, draws a text string
at the specified coordinates, filling the string's characters with the current
{{domxref("CanvasRenderingContext2D.fillStyle", "fillStyle")}}. An optional parameter
allows specifying a maximum width for the rendered text, which the {{Glossary("user agent")}} will achieve by condensing the text or by using a lower font size.

This method draws directly to the canvas without modifying the current path, so any
subsequent {{domxref("CanvasRenderingContext2D.fill()", "fill()")}} or
{{domxref("CanvasRenderingContext2D.stroke()", "stroke()")}} calls will have no effect
on it.

The text is rendered using the font and text layout configuration as defined by the
{{domxref("CanvasRenderingContext2D.font","font")}},
{{domxref("CanvasRenderingContext2D.textAlign","textAlign")}},
{{domxref("CanvasRenderingContext2D.textBaseline","textBaseline")}}, and
{{domxref("CanvasRenderingContext2D.direction","direction")}} properties.

> [!NOTE]
> To draw the outlines of the characters in a string, call the context's
> {{domxref("CanvasRenderingContext2D.strokeText", "strokeText()")}} method.

--------------------------------

### CanvasRenderingContext2D.fillText()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/canvasrenderingcontext2d/index.md

Draws filled text characters onto the canvas at a specified position. Rendering respects text alignment, baseline, and font settings.

```APIDOC
## CanvasRenderingContext2D.fillText()

### Description
Draws (fills) a given text at the given (x, y) position.

### Parameters
- **text** - The text string to render.
- **x** - The x-axis coordinate of the text position.
- **y** - The y-axis coordinate of the text position.
```

--------------------------------

### Pre-render on an offscreen canvas and draw with drawImage()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/canvas_api/tutorial/optimizing_canvas/index.md

Use an offscreen canvas to pre-render static or repeating shapes once, then copy the result to the visible canvas each frame with a single drawImage() call. This avoids repeating the same drawing operations every frame.

```javascript
// Pre-render the object once, on a canvas that isn't added to the page
const spriteCanvas = document.createElement("canvas");
spriteCanvas.width = 64;
spriteCanvas.height = 64;
const spriteCtx = spriteCanvas.getContext("2d");
spriteCtx.fillStyle = "orange";
spriteCtx.beginPath();
spriteCtx.arc(32, 32, 32, 0, 2 * Math.PI);
spriteCtx.fill();

// In each animation frame, copy it to the visible canvas
ctx.drawImage(spriteCanvas, x, y);
```
