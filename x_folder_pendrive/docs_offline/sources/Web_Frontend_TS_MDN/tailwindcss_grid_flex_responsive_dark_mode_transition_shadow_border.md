# tailwindcss — grid flex responsive dark mode transition shadow border

- Category: Web_Frontend_TS_MDN
- Library ID: /tailwindlabs/tailwindcss.com
- Source: Context7 MCP

### Targeting dark mode

Source: https://github.com/tailwindlabs/tailwindcss.com/blob/main/src/docs/styling-with-utility-classes.mdx

Styling an element in dark mode is just a matter of adding the `dark:` prefix to any utility you want to apply when dark mode is active:

Just like with hover states or media queries, the important thing to understand is that a single utility class will never include _both_ the light and dark styles — you style things in dark mode by using multiple classes, one for the light mode styles and another for the dark mode styles.

Learn more in the [dark mode](/docs/dark-mode) documentation.

--------------------------------

### Adjust box shadow opacity

Source: https://github.com/tailwindlabs/tailwindcss.com/blob/main/src/docs/box-shadow.mdx

Use opacity modifiers on shadow utilities to change shadow transparency. Increasing the opacity makes box shadows more pronounced.

```html
<!-- [!code classes:shadow-xl,shadow-xl/20,shadow-xl/30] -->
<div class="shadow-xl ..."></div>
<div class="shadow-xl/20 ..."></div>
<div class="shadow-xl/30 ..."></div>
```

--------------------------------

### Targeting dark mode

Source: https://github.com/tailwindlabs/tailwindcss.com/blob/main/src/docs/colors.mdx

Use the `dark` variant to write classes like `dark:bg-gray-800` that only apply a color when dark mode is active:

Learn more about styling for dark mode in the [dark mode documentation](/docs/dark-mode).

--------------------------------

### Combine responsive breakpoints with dark variant

Source: https://github.com/tailwindlabs/tailwindcss.com/blob/main/src/blog/tailwindcss-v2/index.mdx

Combines responsive prefixes such as `lg:` with `dark:` to apply dark mode styles at specific breakpoints.

```html
<div class="lg:bg-white lg:dark:bg-black ...">
  <!-- ... -->
</div>
```

--------------------------------

### Apply dark variant classes to elements

Source: https://github.com/tailwindlabs/tailwindcss.com/blob/main/src/blog/tailwindcss-v2/index.mdx

Prefixes utility classes with `dark:` to apply styles conditionally when dark mode is active.

```html
<div class="bg-white dark:bg-black">
  <h1 class="text-gray-900 dark:text-white">Dark mode</h1>
  <p class="text-gray-500 dark:text-gray-300">The feature you've all been waiting for.</p>
</div>
```
