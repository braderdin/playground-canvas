# mdn-web-docs — css container queries at-layer cascade specificity

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### Overriding third-party styles with cascade layers via @import

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/cascade/specificity/index.md

Imports external stylesheets into an anonymous cascade layer to give normal author styles precedence. Unlayered styles always take precedence over layered styles from the same origin, regardless of selector specificity.

```css
@import "TW.css" layer();
p,
p * {
  font-size: 1rem;
}
```

--------------------------------

### Cascade layers

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/core/styling_basics/cascade_layers/index.md

Often, as the complexity of a site increases, the number of stylesheets increases, which makes the source order of the stylesheets both more important and more complex. Cascade layers simplify maintaining stylesheets across such code bases. Cascade layers are explicit specificity containers providing simpler and greater control over the CSS declarations that ultimately get applied, enabling web developers to prioritize sections of CSS without having to fight specificity.

--------------------------------

### Create an anonymous cascade layer with a @layer block

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/reference/at-rules/@layer/index.md

Creates an unnamed cascade layer containing CSS rules. Anonymous layers follow declaration order for priority, but additional rules cannot be assigned to them later.

```css
@layer {
  p {
    margin-block: 1rem;
  }
}
```

--------------------------------

### Importing CSS into a cascade layer with layer()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/reference/at-rules/@import/layer_function/index.md

Use the layer() function with the @import at-rule to import stylesheets into a specified named or nested cascade layer.

```css
@import url layer(layer-name);
@import "dark.css" layer(framework.themes.dark);
```

--------------------------------

### Cascade specificity resolving font-size declarations

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/cascade/property_value_processing/index.md

Both `font-size` declarations match `<p class="large">CSS is fun!</p>`, but the second declaration wins because its selector has higher specificity (`0-1-1` vs `0-0-1`).

```css
p {
  font-size: 1em;
}

p.large {
  font-size: 1.5em;
}
```
