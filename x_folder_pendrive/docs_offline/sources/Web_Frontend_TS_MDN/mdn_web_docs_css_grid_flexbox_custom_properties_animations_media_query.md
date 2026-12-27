# mdn-web-docs — css grid flexbox custom properties animations media query

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### Animate a custom property with window.CSS.registerProperty

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/css_properties_and_values_api/guide/index.md

Demonstrates registering a custom property `--registered` with `<color>` syntax so that CSS transitions can animate it within a linear gradient on hover or focus.

```html
<button class="registered">Background Registered</button>
<button class="unregistered">Background Not Registered</button>
```

```css
.registered {
  --registered: #c0ffee;
  background-image: linear-gradient(to right, white, var(--registered));
  transition: --registered 1s ease-in-out;
}

.registered:hover,
.registered:focus {
  --registered: #b4d455;
}

.unregistered {
  --unregistered: #c0ffee;
  background-image: linear-gradient(to right, white, var(--unregistered));
  transition: --unregistered 1s ease-in-out;
}

.unregistered:hover,
.unregistered:focus {
  --unregistered: #b4d455;
}

button {
  height: 40vh;
  display: block;
  width: 100%;
  font-size: 3vw;
}
```

```javascript
window.CSS.registerProperty({
  name: "--registered",
  syntax: "<color>",
  inherits: false,
  initialValue: "red",
});
```

--------------------------------

### Responsive two-column layout with CSS Grid and media query

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/core/css_layout/responsive_design/index.md

This example uses a media query to switch to a two-column grid layout when the viewport width is 600px or wider. The columns are sized with `1fr` and `2fr` and have a 5% column gap.

```html
<div class="wrapper">
  <div class="col1">
    <p>
      This layout is responsive. See what happens if you make the browser window
      wider or narrow.
    </p>
  </div>
  <div class="col2">
    <p>
      One November night in the year 1782, so the story runs, two brothers sat
      over their winter fire in the little French town of Annonay, watching the
      grey smoke-wreaths from the hearth curl up the wide chimney. Their names
      were Stephen and Joseph Montgolfier, they were papermakers by trade, and
      were noted as possessing thoughtful minds and a deep interest in all
      scientific knowledge and new discovery.
    </p>
    <p>
      Before that night—a memorable night, as it was to prove—hundreds of
      millions of people had watched the rising smoke-wreaths of their fires
      without drawing any special inspiration from the fact.
    </p>
  </div>
</div>
```

```css
body {
  font: 1.2em / 1.5 sans-serif;
  margin: 20px;
  padding: 0;
  background-color: #eeeeee;
}
.wrapper {
  max-width: 960px;
  margin: 2em auto;
}

.col1,
.col2 {
  background-color: white;
}
```

```css
@media screen and (width >= 600px) {
  .wrapper {
    display: grid;
    grid-template-columns: 1fr 2fr;
    column-gap: 5%;
  }
}
```

--------------------------------

### Responsive grid layout with media query breakpoint and nav

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/grid_layout/common_grid_layouts/index.md

From the CSS grid "Realizing common layouts using grids" guide: a mobile-first grid-template-areas layout in which a @media (width >= 500px) breakpoint redefines the grid to two columns and lays the navigation list out as a flex row, making the navigation responsive.

```css
@media (width >= 500px) {
  .wrapper {
    grid-template-columns: 1fr 3fr;
    grid-template-areas:
      "header  header"
      "nav     nav"
      "sidebar content"
      "ad      footer";
  }
  nav ul {
    display: flex;
    justify-content: space-between;
  }
}
```

--------------------------------

### Responsive flexbox layout with media query

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/core/css_layout/responsive_design/index.md

This example shows a responsive layout using flexbox and a media query. The layout switches from single-column to two-column when the viewport width is at least 600px.

```html
<div class="wrapper">
  <div class="col1">
    <p>
      This layout is responsive. See what happens if you make the browser window
      wider or narrow.
    </p>
  </div>
  <div class="col2">
    <p>
      One November night in the year 1782, so the story runs, two brothers sat
      over their winter fire in the little French town of Annonay, watching the
      grey smoke-wreaths from the hearth curl up the wide chimney. Their names
      were Stephen and Joseph Montgolfier, they were papermakers by trade, and
      were noted as possessing thoughtful minds and a deep interest in all
      scientific knowledge and new discovery.
    </p>
    <p>
      Before that night—a memorable night, as it was to prove—hundreds of
      millions of people had watched the rising smoke-wreaths of their fires
      without drawing any special inspiration from the fact.
    </p>
  </div>
</div>
```

```css
body {
  font: 1.2em / 1.5 sans-serif;
  margin: 20px;
  padding: 0;
  background-color: #eeeeee;
}
.wrapper {
  max-width: 960px;
  margin: 2em auto;
}

.col1,
.col2 {
  background-color: white;
}
```

```css
@media screen and (width >= 600px) {
  .wrapper {
    display: flex;
  }

  .col1 {
    flex: 1;
    margin-right: 5%;
  }

  .col2 {
    flex: 2;
  }
}
```

--------------------------------

### Disable animation with @media (prefers-reduced-motion: reduce)

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/media_queries/using_for_accessibility/index.md

Applies an infinite vibrate animation to .animation, then removes it when the user's system preference is reduce. The media query value is reduce, not none; essential motion may still be kept.

```css
.animation {
  animation: vibrate 0.3s linear infinite both;
}

@media (prefers-reduced-motion: reduce) {
  .animation {
    animation: none;
  }
}
```
