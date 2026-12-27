# tailwindcss — flex grid responsive dark mode spacing

- Category: Web_Frontend_TS_MDN
- Library ID: /tailwindlabs/tailwindcss.com
- Source: Context7 MCP

### gap utility reference

Source: https://github.com/tailwindlabs/tailwindcss.com/blob/main/src/docs/gap.mdx

The gap docs' class→CSS table: `gap-<number>` classes such as `gap-1.5` generate `gap: calc(var(--spacing) * <value>)`, so `gap-1.5` produces `gap: calc(var(--spacing) * 1.5)`.

```mdx
<ApiTable
  rows={[
    ["gap-<number>", "gap: calc(var(--spacing) * <value>);"],
    ["gap-px", "gap: 1px;"],
    ["gap-(<custom-property>)", "gap: var(<custom-property>);"],
    ["gap-[<value>]", "gap: <value>;"],
```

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

### Targeting dark mode

Source: https://github.com/tailwindlabs/tailwindcss.com/blob/main/src/docs/styling-with-utility-classes.mdx

Styling an element in dark mode is just a matter of adding the `dark:` prefix to any utility you want to apply when dark mode is active:

Just like with hover states or media queries, the important thing to understand is that a single utility class will never include _both_ the light and dark styles — you style things in dark mode by using multiple classes, one for the light mode styles and another for the dark mode styles.

Learn more in the [dark mode](/docs/dark-mode) documentation.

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

--------------------------------

### Class-based dark mode configuration (@custom-variant dark)

Source: https://github.com/tailwindlabs/tailwindcss.com/blob/main/src/docs/dark-mode.mdx

Configures dark mode to be driven by a CSS class instead of prefers-color-scheme (the v4 equivalent of v3's darkMode: 'class'): dark:* utilities apply whenever the dark class is present on the html element, which is what the official docs use for manually toggling dark mode.

```css
/* [!code filename:app.css] */
@import "tailwindcss";

/* [!code highlight:2] */
@custom-variant dark (&:where(.dark, .dark *));
```
