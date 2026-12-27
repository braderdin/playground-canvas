# lucide — icons svg createIcons stroke size javascript

- Category: Modern_Web_JS_Runners
- Library ID: /lucide-icons/lucide
- Source: Context7 MCP

### Global styling with attrs in createIcons

Source: https://github.com/lucide-icons/lucide/blob/main/docs/guide/lucide/advanced/global-styling.md

Applies global icon styling by passing `attrs` to `createIcons`, setting `stroke-width` and `stroke` for all icons. The HTML includes a single icon element and loads the JavaScript file.

```html
<!DOCTYPE html>
<html>
  <body>
    <i data-lucide="building"></i>

    <script src="index.js"></script>
  </body>
</html>
```

```js
import "./styles.css";

import { createIcons, Building } from 'lucide/dist/cjs/lucide';

createIcons({
  attrs: {
    'stroke-width': 1,
    stroke: 'lightblue',
  },
  icons: {
    Building,
  }
});
```

--------------------------------

### Getting started > Advanced Usage > Additional Options

Source: https://github.com/lucide-icons/lucide/blob/main/docs/guide/lucide/getting-started.md

In the `createIcons` function you can pass some extra parameters:

- you can pass `nameAttr` to adjust the attribute name to replace icons (default is `data-lucide`).
- you can pass `attrs` to pass additional custom attributes, for instance CSS classes or stroke options.
- you can pass `root` to provide a custom DOM element the icons should be replaced in (useful when manipulating small sections of a large DOM or elements in the shadow DOM)
- you can pass `inTemplates: true` to also replace icons inside `<template>` tags.

Here is a full example:

```js
import { createIcons } from 'lucide';

createIcons({
  attrs: {
    class: ['my-custom-class', 'icon'],
    'stroke-width': 1,
    stroke: '#333'
  },
  nameAttr: 'data-lucide', // attribute for the icon name.
  root: element, // DOM element to replace icons in.
  inTemplates: true // Also replace icons inside <template> tags.
});
```

--------------------------------

### Adjust stroke width with strokeWidth prop

Source: https://github.com/lucide-icons/lucide/blob/main/docs/guide/lucide/basics/stroke-width.md

Sets the stroke-width attribute to 1 on a folder-lock icon. The HTML includes the icon element and loads the JavaScript file. The JavaScript imports createIcons and FolderLock from lucide and initializes the icons.

```html
<!doctype html>
<html>
  <body>
    <i
      data-lucide="folder-lock"
      stroke-width="1"
    ></i>

    <script src="index.js"></script>
  </body>
</html>
```

```javascript
import './styles.css';

import { createIcons, FolderLock } from 'lucide/dist/cjs/lucide';

createIcons({
  icons: {
    FolderLock,
  },
});
```

--------------------------------

### Global styling

Source: https://github.com/lucide-icons/lucide/blob/main/docs/guide/lucide/advanced/global-styling.md

Adjusting icons can be done by using [color](../basics/color.md), [size](../basics/sizing.md) and [stroke width](../basics/stroke-width.md).
To style all icons globally, you can either use CSS, or use the `attrs` option in `createIcons`.

We recommend using CSS for global styling, as it is the most straightforward way to achieve this.
<!-- Local overwrite NOT working -->
<!-- But using CSS prevents you from using props like `size`, `color` and `strokeWidth` on individual icons, since CSS specificity will override these props, to be able to use the props on individual ones you need to adjust the global styles using `attrs` in `createIcons`. -->

This will apply the `color`, `size` and `strokeWidth` props to all icons.

--------------------------------

### Default icon style attributes (weights/styles)

Source: https://github.com/lucide-icons/lucide/blob/main/packages/lucide/src/defaultAttributes.ts

Default SVG attributes applied to every Lucide icon in the core package. Icons are stroke-based (fill: none, stroke: currentColor) with a single default weight defined by stroke-width: 2 and round line caps/joins; these defaults are what give Lucide icons their consistent outline style, and can be overridden per icon via props like strokeWidth.

```typescript
import { SVGProps } from './types';

const defaultAttributes: SVGProps = {
  xmlns: 'http://www.w3.org/2000/svg',
  width: 24,
  height: 24,
  viewBox: '0 0 24 24',
  fill: 'none',
  stroke: 'currentColor',
  'stroke-width': 2,
  'stroke-linecap': 'round',
  'stroke-linejoin': 'round',
};

export default defaultAttributes;
```
