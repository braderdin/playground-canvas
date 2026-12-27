# mdn-web-docs — css subgrid minmax auto-fit aspect-ratio container queries

- Category: HTML_CSS_Layout_A11y
- Library ID: /mdn/content
- Source: Context7 MCP

### Creating dynamic flexible tracks with repeat(), auto-fit, and minmax()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/grid_layout/relationship_with_other_layout_methods/index.md

Combines auto-fit with minmax(200px, 1fr) to ensure tracks have a minimum width of 200px while expanding flexibly to distribute remaining container space.

```css
* {
  box-sizing: border-box;
}

.wrapper {
  border: 2px solid #f76707;
  border-radius: 5px;
  background-color: #fff4e6;
}

.wrapper > div {
  border: 2px solid #ffa94d;
  border-radius: 5px;
  background-color: #ffd8a8;
  padding: 1em;
  color: #d9480f;
}
```

```html
<div class="wrapper">
  <div>One</div>
  <div>Two</div>
  <div>Three</div>
</div>
```

```css
.wrapper {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
}
```

--------------------------------

### Define a subgrid in both dimensions

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/grid_layout/subgrid/index.md

Defines subgrid for both grid-template-columns and grid-template-rows on a child grid item, tying its tracks directly to the parent grid's tracks in both dimensions.

```html
<div class="grid">
  <div class="item">
    <div class="subitem"></div>
  </div>
</div>
```

```css
* {
  box-sizing: border-box;
}

.grid {
  border: 2px solid #f76707;
  border-radius: 5px;
  background-color: #fff4e6;
}

.item {
  border: 2px solid #ffa94d;
  border-radius: 5px;
  background-color: #ffd8a8;
  color: #d9480f;
}

.subitem {
  background-color: rgb(40 240 83);
}
```

```css
.grid {
  display: grid;
  grid-template-columns: repeat(9, 1fr);
  grid-template-rows: repeat(4, minmax(100px, auto));
}

.item {
  display: grid;
  grid-column: 2 / 7;
  grid-row: 2 / 4;
  grid-template-columns: subgrid;
  grid-template-rows: subgrid;
}

.subitem {
  grid-column: 3 / 6;
  grid-row: 1 / 3;
}
```

--------------------------------

### Track sizing and minmax

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/grid_layout/basic_concepts/index.md

When setting up an explicit grid or defining the sizing for automatically created rows or columns we may want to give tracks a minimum size, but also ensure they expand to fit any content that is added. For example, we may want our rows to never collapse smaller than 100 pixels, but if our content stretches to 300 pixels in height, then we would like the row to stretch to that height. This is solved by the {{cssxref("minmax()")}} function.

In this example, we use `minmax()` within the `grid-auto-rows` property value. By setting `grid-auto-rows: minmax(100px, auto);`, automatically created rows will be a minimum of `100px` tall, and have a maximum of `auto`. Setting `auto` as the maximum value allows the track to grow to accommodate its content (up to its `max-content` size) while also sharing any available free space within the grid container.

--------------------------------

### Apply subgrid layout styles using @supports

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/extensions/testing/feature_detection/index.md

Applies layout styles only when the browser supports the subgrid value for grid-template-columns. Note that the declaration inside the condition must omit the trailing semicolon.

```css
@supports (grid-template-columns: subgrid) {
  main {
    display: grid;
    grid-template-columns: repeat(9, 1fr);
    grid-template-rows: repeat(4, minmax(100px, auto));
  }

  .item {
    display: grid;
    grid-column: 2 / 7;
    grid-row: 2 / 4;
    grid-template-columns: subgrid;
    grid-template-rows: repeat(3, 80px);
  }

  .subitem {
    grid-column: 3 / 6;
    grid-row: 1 / 3;
  }
}
```

--------------------------------

### Creating square grid items with aspect-ratio

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/box_sizing/aspect_ratios/index.md

Sets up auto-fill responsive grid columns with a minimum width and forces each item to remain square regardless of container width.

```css
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(95px, 1fr));
}

.item {
  aspect-ratio: 1;
}
```
