# mdn-web-docs — css has is where clamp min max fluid typography

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### Responsive sizing with min(), max(), and clamp()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/reference/values/clamp/index.md

HTML and CSS for a page that uses min(), max(), and clamp() to set responsive line length, paragraph font size, and heading font size. The body width is capped at 1000px, paragraph font size has a minimum of 1.2rem, and heading font size is clamped between 1.8rem and 2.8rem.

```html
<h1>Basic responsive test</h1>
<p>
  Lorem ipsum dolor sit amet, consectetur adipiscing elit. In orci orci,
  eleifend id risus nec, mattis rutrum velit. Suspendisse fringilla egestas erat
  eu convallis. Phasellus eu velit ut magna dapibus elementum cursus at ligula.
  Ut tempus varius nibh, nec auctor sapien iaculis sit amet. Fusce iaculis,
  libero quis elementum viverra, nulla ante accumsan lectus, sit amet convallis
  lacus ipsum vel est. Curabitur et urna non est consectetur pulvinar vel id
  risus. Ut vestibulum, sem in semper aliquet, felis arcu euismod sapien, ac
  imperdiet massa nisl quis sem. Vestibulum ac elementum felis, in tempor velit.
  Pellentesque purus ex, mattis at ornare quis, porta condimentum mi. Donec
  vestibulum ligula vel nulla blandit, quis euismod nulla vestibulum.
  Suspendisse potenti. Nunc neque mauris, tempor sed facilisis at, ultrices eget
  nulla. Pellentesque convallis ante nec augue porttitor, id tempus ante luctus.
</p>

<p>
  Integer rutrum sollicitudin tellus, quis cursus nulla scelerisque nec. Nunc eu
  facilisis lorem. Maecenas faucibus sapien eleifend, semper tellus at, pharetra
  quam. Cras feugiat vulputate tortor at rhoncus. Class aptent taciti sociosqu
  ad litora torquent per conubia nostra, per inceptos himenaeos. Nam non felis
  quis sem lobortis sodales vel id libero. Phasellus sit amet placerat lorem.
</p>
```

```css
html {
  font-family: sans-serif;
}

body {
  margin: 0 auto;
  width: min(1000px, calc(70% + 100px));
}

h1 {
  letter-spacing: 2px;
  font-size: clamp(1.8rem, 2.5vw, 2.8rem);
}

p {
  line-height: 1.5;
  font-size: max(1.2rem, 1.2vw);
}
```

--------------------------------

### clamp() CSS function

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/reference/values/clamp/index.md

Note that using `clamp()` for font sizes, as in these examples, allows you to set a font-size that grows with the size of the viewport, but doesn't go below a minimum font-size or above a maximum font-size. It has the same effect as the code in [Fluid Typography](https://css-tricks.com/snippets/css/fluid-typography/) but in one line, and without the use of media queries.

--------------------------------

### Examples > min(), max(), and clamp() comparison

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/reference/values/clamp/index.md

### min(), max(), and clamp() comparison

In this example we have a web page that uses {{cssxref("min()")}}, {{cssxref("max()")}}, and `clamp()` to set sizes responsively.

The example adjusts the sizes of page elements in three ways:

- the lengths of the lines of text
- the font size of paragraph text
- the font size of heading text

In all three cases, the page uses a combination of a viewport-relative units ([`vw`](/en-US/docs/Web/CSS/Reference/Values/length#vw) and {{cssxref("percentage")}}), to set a size that varies with the viewport width, and a value that is not viewport relative ([`rem`](/en-US/docs/Web/CSS/Reference/Values/length#rem) and [`px`](/en-US/docs/Web/CSS/Reference/Values/length#px)) to implement minimum and/or maximum sizes.

The example is at <https://mdn.github.io/css-examples/min-max-clamp/>. Open it in a new window and try adjusting the window width.

--------------------------------

### Examples > min(), max(), and clamp() comparison

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/reference/values/clamp/index.md

The **size of the heading text**, controlled by the {{cssxref("font-size")}} of the [`<h1>`](/en-US/docs/Web/HTML/Reference/Elements/Heading_Elements) element, has a viewport-relative value with both a maximum and a minimum threshold. To achieve this we use `clamp(1.8rem, 2.5vw, 2.8rem)`. The viewport-relative value is `2.5vw` but it is clamped between `1.8rem` and `2.8rem`, so:

- if the calculated value of `2.5vw` is less than `1.8rem`, then `1.8rem` will be used
- if the calculated value of `2.5vw` is greater than `2.8rem`, then `2.8rem` will be used.

This prevents the heading text from getting too small in a very narrow window, or too big in a very wide window.

--------------------------------

### Use clamp() for accessible text sizing

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/reference/values/clamp/index.md

When clamp() controls text size, set the maximum to a relative length unit at least twice the minimum. This ensures text can scale to at least 200% when the page is zoomed.

```css
font-size: clamp(1rem, 2.5vw, 2rem);
```
