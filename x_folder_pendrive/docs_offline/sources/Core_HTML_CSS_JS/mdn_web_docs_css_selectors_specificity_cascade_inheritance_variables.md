# mdn-web-docs — css selectors specificity cascade inheritance variables

- Category: Core_HTML_CSS_JS
- Library ID: /mdn/content
- Source: Context7 MCP

### Compare selector specificity weights across ID, class, and type components

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/cascade/specificity/index.md

Demonstrates how selector specificity is evaluated from left to right across ID, CLASS, and TYPE components. Even if a selector has many TYPE components, any selector containing an ID component takes precedence.

```css
#myElement input.myClass {
  color: red;
} /* 1-1-1 */
input[type="password"]:required {
  color: blue;
} /* 0-2-1 */
html body main input {
  color: green;
} /* 0-0-4 */
```

--------------------------------

### Additional notes

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/cascade/specificity/index.md

A few things to remember about specificity:

1. Specificity only applies when the same element is targeted by multiple declarations in the same cascade layer or origin. Specificity only matters for declarations of the same importance and same origin and [cascade layer](/en-US/docs/Web/CSS/Reference/At-rules/@layer). If matching selectors are in different origins, the [cascade](/en-US/docs/Web/CSS/Guides/Cascade/Introduction) determines which declaration takes precedence.

2. When two selectors in the same cascade layer and origin have the same specificity, scoping proximity is then calculated; the ruleset with the lowest scoping proximity wins. See [How `@scope` conflicts are resolved](/en-US/docs/Web/CSS/Reference/At-rules/@scope#how_scope_conflicts_are_resolved) for more details and an example.

3. If scope proximity is also the same for both selectors, source order then comes into play. When all else is equal, the last selector wins.

4. As per CSS rules, [directly targeted elements](#directly_targeted_elements_vs._inherited_styles) will always take precedence over rules which an element inherits from its ancestor.

5. [Proximity of elements](#tree_proximity_ignorance) in the document tree has no effect on the specificity.

--------------------------------

### Specificity

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/cascade/specificity/index.md

**Specificity** is the weight that browsers use in the cascade algorithm to determine the [CSS declaration](/en-US/docs/Learn_web_development/Core/Styling_basics/What_is_CSS#css_syntax_basics) that is the most relevant to an element, which in turn, determines the property value to apply to the element. The specificity algorithm calculates this weight from a [CSS selector](/en-US/docs/Web/CSS/Reference#selectors), and compares the resulting values to decide which rule, from competing CSS declarations within the same origin and layer, gets applied to an element.

> [!NOTE]
> Browsers consider specificity **after** determining [cascade origin and importance](/en-US/docs/Web/CSS/Guides/Cascade/Introduction). In other words, for competing property declarations, specificity is relevant and compared only between selectors from the one [cascade origin and layer](/en-US/docs/Web/CSS/Reference/At-rules/@layer) that has precedence for the property. [Scoping proximity](/en-US/docs/Web/CSS/Reference/At-rules/@scope#how_scope_conflicts_are_resolved) and order of appearance become relevant when the selector specificities of the competing declarations in the cascade layer with precedence are equal.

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

--------------------------------

### Resolve equal specificity selectors using source order

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/guides/cascade/specificity/index.md

Shows that converting an ID selector to an attribute selector reduces its weight to a class-equivalent component (0-2-1). When multiple matching selectors have identical specificity, the last declaration in source order applies.

```css
[id="myElement"] input.myClass {
  color: red;
} /* 0-2-1 */
input[type="password"]:required {
  color: blue;
} /* 0-2-1 */
```
