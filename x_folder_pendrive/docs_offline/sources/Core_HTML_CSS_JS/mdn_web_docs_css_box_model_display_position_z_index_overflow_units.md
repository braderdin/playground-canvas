# mdn-web-docs — css box model display position z-index overflow units

- Category: Core_HTML_CSS_JS
- Library ID: /mdn/content
- Source: Context7 MCP

### `z-index` CSS property

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/reference/properties/z-index/index.md

The **`z-index`** [CSS](/en-US/docs/Web/CSS) property sets the z-order of a [positioned](/en-US/docs/Web/CSS/Reference/Properties/position) element and its descendants or flex and grid items. Overlapping elements with a larger z-index cover those with a smaller one.

For a positioned box (that is, one with any `position` other than `static`), the `z-index` property specifies:

1. The stack level of the box in the current [stacking context](/en-US/docs/Web/CSS/Guides/Positioned_layout/Stacking_context).
2. Whether the box establishes a local stacking context.

--------------------------------

### The overflow property

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/core/styling_basics/overflow/index.md

The {{cssxref("overflow")}} property allows you to specify how the browser should handle overflowing content. Its default value is `visible`, which means you can see content when it overflows.

The following two `overflow` values provide the behavior you will need to fix the majority of overflow problems:

- `overflow: clip` cuts the overflowing content off, so it is never seen.
- `overflow: auto` displays scrollbars only when needed, allowing the user to scroll boxes to read overflowing content.

The next two sections look at how to use these values. After that, we will look at other `overflow` values and explain how to control the x and y axes' overflow separately.

--------------------------------

### Visually layering elements using z-index

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/reference/properties/z-index/index.md

Layers overlapping positioned boxes above each other using different z-index values.

```html
<div class="wrapper">
  <div class="dashed-box">Dashed box</div>
  <div class="gold-box">Gold box</div>
  <div class="green-box">Green box</div>
</div>
```

```css
.wrapper {
  position: relative;
}

.dashed-box {
  position: relative;
  z-index: 1;
  border: dashed;
  height: 8em;
  margin-bottom: 1em;
  margin-top: 2em;
}
.gold-box {
  position: absolute;
  z-index: 3; /* put .gold-box above .green-box and .dashed-box */
  background: gold;
  width: 80%;
  left: 60px;
  top: 3em;
}
.green-box {
  position: absolute;
  z-index: 2; /* put .green-box above .dashed-box */
  background: lightgreen;
  width: 20%;
  left: 65%;
  top: -25px;
  height: 7em;
  opacity: 0.9;
}
```

--------------------------------

### Rearrange stacking order using z-index

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/positioned_layout/using_z-index/index.md

Applies custom z-index values to absolute, relative, and statically positioned elements. The z-index property rearranges the stacking order of positioned elements, while non-positioned elements (such as DIV #5) ignore it.

```html
<div id="abs1">
  <strong>DIV #1</strong>
  <br />position: absolute; <br />z-index: 5;
</div>

<div id="rel1">
  <strong>DIV #2</strong>
  <br />position: relative; <br />z-index: 3;
</div>

<div id="rel2">
  <strong>DIV #3</strong>
  <br />position: relative; <br />z-index: 2;
</div>

<div id="abs2">
  <strong>DIV #4</strong>
  <br />position: absolute; <br />z-index: 1;
</div>

<div id="sta1">
  <strong>DIV #5</strong>
  <br />no positioning <br />z-index: 8;
</div>
```

```css
div {
  padding: 10px;
  opacity: 0.7;
  text-align: center;
}

strong {
  font-family: sans-serif;
}

#abs1 {
  z-index: 5;
  position: absolute;
  width: 150px;
  height: 350px;
  top: 10px;
  left: 10px;
  border: 1px dashed #990000;
  background-color: #ffdddd;
}

#rel1 {
  z-index: 3;
  height: 100px;
  position: relative;
  top: 30px;
  border: 1px dashed #669966;
  background-color: #ccffcc;
  margin: 0px 50px;
}

#rel2 {
  z-index: 2;
  height: 100px;
  position: relative;
  top: 15px;
  left: 20px;
  border: 1px dashed #669966;
  background-color: #ccffcc;
  margin: 0px 50px;
}

#abs2 {
  z-index: 1;
  position: absolute;
  width: 150px;
  height: 350px;
  top: 10px;
  right: 10px;
  border: 1px dashed #990000;
  background-color: #ffdddd;
}

#sta1 {
  z-index: 8;
  height: 70px;
  border: 1px dashed #999966;
  background-color: #ffffcc;
  margin: 0px 50px;
}
```

--------------------------------

### Set overflow: scroll to always show scrollbars and clip content

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/reference/properties/overflow/index.md

Content is clipped at the padding box and can be scrolled into view. Scroll bars are always displayed in both directions, even when not needed, and the element is always a scroll container.

```css
div {
  overflow: scroll;
}
```

```html
<div>
  <h2>overflow: scroll;</h2>
</div>
<div>
  <p>
    The <code>overflow</code> property in this example is set to
    <code>scroll</code>. A scroll container is created; a scrollbar is always
    visible, even if not needed.
  </p>
</div>
```
