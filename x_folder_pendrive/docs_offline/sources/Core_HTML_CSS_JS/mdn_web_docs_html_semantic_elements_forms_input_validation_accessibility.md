# mdn-web-docs — html semantic elements forms input validation accessibility

- Category: Core_HTML_CSS_JS
- Library ID: /mdn/content
- Source: Context7 MCP

### Link form labels to inputs with the label element

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/core/accessibility/css_and_javascript/index.md

Use the label element's for attribute to associate a label with an input's id, ensuring screen readers announce the label with the input. This is a prerequisite for accessible form validation.

```html
<label for="name">Enter your name:</label>
<input type="text" name="name" id="name" />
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

### Define form HTML structure with novalidate attribute

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/extensions/forms/form_validation/index.md

Disables native browser validation popups using the novalidate attribute on the form element while providing required and minlength constraints on the input.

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

### An aside on accessibility

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/core/structuring_content/html_forms/index.md

We've already talked about the importance of form labels for accessibility, but we also wanted to include some commentary on the general importance of using the correct semantic elements to create forms (for example, use a `<button>` to submit your form, and not a `<div>` programmed to behave like a `<button>`.) It is perfectly possible to use a combination of CSS and JavaScript to make pretty much any HTML element look and behave like a form element. Developers usually do this for design reasons — some form controls are hard to style.

However, when you do this, you are making life harder for yourself and your users. The browser provides several `<button>` and form control features by default, with no JavaScript or other extra code required, to make forms more usable for all users.

For example:

- Semantic elements are understood by assistive technology such as screen readers, which communicate their meaning to users who cannot see them.
- Form controls and buttons are keyboard-accessible by default. In the previous example, try moving forward and backward between the form elements using <kbd>Tab</kbd> and <kbd>Shift</kbd> + <kbd>Tab</kbd> (called "tabbing").
- Notice also how tabbing between the form elements causes the focused element to be highlighted using a blue outline (called the **focus outline**). This is an important feature for keyboard users to know where they currently are in the form.

If you don't use the correct semantic elements to implement your forms, your form elements will not behave as users expect and will seem broken. You'll have to re-implement all of this functionality yourself, which all adds up.

--------------------------------

### ARIA: aria-required attribute > Description

Source: https://github.com/mdn/content/blob/main/files/en-us/web/accessibility/aria/reference/attributes/aria-required/index.md

When a semantic HTML {{htmlelement("input")}}, {{htmlelement("select")}}, or {{htmlelement("textarea")}} must have a value, it should have the [`required`](/en-US/docs/Web/HTML/Reference/Elements/input#required) attribute applied to it. The HTML `required` attribute disables submitting the form unless the required form controls have valid values, while ensuring those navigating with the aid of assistive technologies understand which semantic form controls need valid content.
