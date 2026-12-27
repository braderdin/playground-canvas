# pico-css — semantic layout grid modal forms dark theme variables

- Category: Frontend_NoBuild_HTMX_Alpine
- Library ID: /websites/picocss
- Source: Context7 MCP

### Dark color scheme variables (auto and forced)

Source: https://picocss.com/docs/css-variables

Define dark mode variables twice: once inside a @media (prefers-color-scheme: dark) block for automatic dark mode, and once inside [data-theme="dark"] for forced dark mode.

```css
/* Dark color scheme (Auto) */
/* Automatically enabled if user has Dark mode enabled */
 @media only screen and (prefers-color-scheme: dark) {
  :root:not([data-theme]) {
    ...
  }
}

/* Dark color scheme (Forced) */
/* Enabled if forced with data-theme="dark" */
[data-theme="dark"] {
  ...
}
```

--------------------------------

### Customization > CSS variables > CSS variables for color schemes

Source: https://picocss.com/docs/css-variables

To add or edit CSS variables for dark mode, you need to define them twice.

The first inclusion is in the `@media`query that checks if the user has dark mode enabled through their device settings with `prefers-color-scheme: dark`. In this case, the dark mode styling is applied to the `:root` element if there is no explicit `data-theme` attribute set.

The second inclusion is when you force the dark mode with `data-theme="dark"`. This allows you to manually toggle between the light and dark themes regardless of the user’s device settings.

 Copy code 

```css
/* Dark color scheme (Auto) */
/* Automatically enabled if user has Dark mode enabled */
 @media only screen and (prefers-color-scheme: dark) {
  :root:not([data-theme]) {
    ...
  }
}

/* Dark color scheme (Forced) */
/* Enabled if forced with data-theme="dark" */
[data-theme="dark"] {
  ...
}
```

--------------------------------

### Layout > Grid

Source: https://picocss.com/docs/grid

Create minimal responsive layouts with `.grid` to enable auto-layout columns.

Columns intentionally collapse on small devices (`<768px`).

`.grid` is not available in the class‑less version.

--------------------------------

### Light color scheme variables

Source: https://picocss.com/docs/css-variables

Define CSS variables for light mode (default) inside the [data-theme="light"] or :root:not([data-theme="dark"]) selector. This applies globally when no dark theme is forced.

```css
/* Light color scheme (Default) */
/* Can be forced with data-theme="light" */
[data-theme="light"],
:root:not([data-theme="dark"]) {
 ...
}
```

--------------------------------

### Customization > CSS variables > CSS variables for color schemes

Source: https://picocss.com/docs/css-variables

To add or edit CSS variables for light mode only (the default mode), define them inside:

 Copy code 

```css
/* Light color scheme (Default) */
/* Can be forced with data-theme="light" */
[data-theme="light"],
:root:not([data-theme="dark"]) {
 ...
}
```
