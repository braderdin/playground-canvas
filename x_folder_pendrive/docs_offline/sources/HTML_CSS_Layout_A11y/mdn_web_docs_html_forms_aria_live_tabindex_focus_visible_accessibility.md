# mdn-web-docs — html forms aria-live tabindex focus-visible accessibility

- Category: HTML_CSS_Layout_A11y
- Library ID: /mdn/content
- Source: Context7 MCP

### Accessible form field with label and validation error region

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/extensions/forms/form_validation/index.md

From the client-side form validation guide: the <label> wraps the input, and an aria-live="polite" span inside the label announces custom validation errors to screen reader users, making validation messages accessible; novalidate disables native bubbles so custom errors are shown.

```html
<form novalidate>
  <p>
    <label for="mail">
      <span>Please enter an email address *:</span>
      <input type="email" id="mail" name="mail" required minlength="8" />
      <span class="error" aria-live="polite"></span>
    </label>
  </p>
  <button>Submit</button>
</form>
```

--------------------------------

### Global attributes accesskey and tabindex (valid values)

Source: https://github.com/mdn/content/blob/main/files/en-us/web/html/reference/global_attributes/index.md

Entries from the "List of global attributes" section of the MDN global attributes page. They cover the accesskey and tabindex attributes explicitly named in the query, including their valid values: accesskey is a space-separated list of characters, and tabindex takes negative, zero, or positive integer values with distinct focus behavior. These global attributes apply to the `<a>` element as well as all HTML elements.

```markdown
- [`accesskey`](/en-US/docs/Web/HTML/Reference/Global_attributes/accesskey)
  - : Provides a hint for generating a keyboard shortcut for the current element. This attribute consists of a space-separated list of characters. The browser should use the first one that exists on the computer keyboard layout.
<!-- ... -->
- [`tabindex`](/en-US/docs/Web/HTML/Reference/Global_attributes/tabindex)
  - : An integer attribute indicating if the element can take input focus (is _focusable_), if it should participate to sequential keyboard navigation, and if so, at what position. It can take several values:
    - a _negative value_ means that the element should be focusable, but should not be reachable via sequential keyboard navigation;
    - `0` means that the element should be focusable and reachable via sequential keyboard navigation, but its relative order is defined by the platform convention;
    - a _positive value_ means that the element should be focusable and reachable via sequential keyboard navigation; the order in which the elements are focused is the increasing value of the [`tabindex`](/en-US/docs/Web/HTML/Reference/Global_attributes/tabindex). If several elements share the same tabindex, their relative order follows their relative positions in the document.
```

--------------------------------

### Define accessible HTML markup and CSS for custom validation

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/extensions/forms/form_validation/index.md

Uses the novalidate attribute on the form to disable default browser error bubbles while preserving the Constraint Validation API and CSS pseudo-classes. Includes an aria-live span for screen-reader accessible error messages.

```html
<form novalidate>
  <p>
    <label for="mail">
      <span>Please enter an email address *:</span>
      <input type="email" id="mail" name="mail" required minlength="8" />
      <span class="error" aria-live="polite"></span>
    </label>
  </p>
  <button>Submit</button>
</form>
```

```css
body {
  font: 1em sans-serif;
  width: 200px;
  padding: 0;
  margin: 0 auto;
}

p * {
  display: block;
}

input[type="email"] {
  appearance: none;

  width: 100%;
  border: 1px solid #333333;
  margin: 0;

  font-family: inherit;
  font-size: 90%;

  box-sizing: border-box;
}

/* invalid fields */
input:invalid {
  border-color: #990000;
  background-color: #ffdddd;
}

input:focus:invalid {
  outline: none;
}

/* error message styles */
.error {
  width: 100%;
  padding: 0;

  font-size: 80%;
  color: white;
  background-color: #990000;
  border-radius: 0 0 5px 5px;

  box-sizing: border-box;
}

.error.active {
  padding: 0.3em;
}
```

--------------------------------

### Programmatic focus with and without focusVisible

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/htmlelement/focus/index.md

Demonstrates HTMLElement.focus() on programmatic focus: the first handler calls focus() with no options (browsers typically do not show a visible focus ring on buttons when focus is set programmatically), while the second handler calls focus({ focusVisible: true }) to force visible focus indication. This directly shows the focus-visible option controlling whether the focused element gets focus-visible styling.

```javascript
document.getElementById("focusButton").addEventListener("click", () => {
  document.getElementById("myButton").focus();
});

document
  .getElementById("focusButtonVisibleIndication")
  .addEventListener("click", () => {
    document.getElementById("myButton").focus({ focusVisible: true });
  });
```

--------------------------------

### Enhancing keyboard accessibility

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/core/accessibility/wai-aria_basics/index.md

As discussed in a few other places in the module, one of the key strengths of HTML with respect to accessibility is the built-in keyboard accessibility of features such as buttons, form controls, and links. Generally, you can use the tab key to move between controls, the Enter/Return key to select or activate controls, and occasionally other controls as needed (for example the up and down cursor to move between options in a `<select>` box).

However, sometimes you will end up having to write code that either uses non-semantic elements as buttons (or other types of control), or uses focusable controls for not quite the right purpose. You might be trying to fix some bad code you've inherited, or you might be building some kind of complex widget that requires it.

In terms of making non-focusable code focusable, WAI-ARIA extends the `tabindex` attribute with some new values:

- `tabindex="0"` — as indicated above, this value allows elements that are not normally tabbable to become tabbable. This is the most useful value of `tabindex`.
- `tabindex="-1"` — this allows not normally tabbable elements to receive focus programmatically, e.g., via JavaScript, or as the target of links.

We discussed this in more detail and showed a typical implementation back in our HTML accessibility article — see [Building keyboard accessibility back in](/en-US/docs/Learn_web_development/Core/Accessibility/HTML#building_keyboard_accessibility_back_in).
