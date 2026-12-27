# mdn-web-docs — css transitions keyframes view transitions api

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### CSS keyframes for slide and flip animations

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/viewtransition/types/index.md

Defines keyframes for slide-out-to-left, slide-in-from-right, flip-out, and flip-in, and sets animation-duration on all view transition groups.

```css
@keyframes slide-out-to-left {
  to {
    translate: -100vw 0;
  }
}
@keyframes slide-in-from-right {
  from {
    translate: 100vw 0;
  }
}

@keyframes flip-out {
  to {
    rotate: x 90deg;
  }
}
@keyframes flip-in {
  from {
    rotate: x -90deg;
  }
}

::view-transition-group(*) {
  animation-duration: 0.6s;
}
```

--------------------------------

### Define custom keyframes for a swipe-up view transition

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/view_transition_api/using/index.md

Replaces default cross-fade animations with a swipe-up effect using custom @keyframes applied to ::view-transition-old(root) and ::view-transition-new(root).

```css
/* Create a custom animation */

@keyframes move-out {
  from {
    transform: translateY(0%);
  }

  to {
    transform: translateY(-100%);
  }
}

@keyframes move-in {
  from {
    transform: translateY(100%);
  }

  to {
    transform: translateY(0%);
  }
}

/* Apply the custom animation to the old and new page states */

::view-transition-old(root) {
  animation: 0.4s ease-in both move-out;
}

::view-transition-new(root) {
  animation: 0.4s ease-in both move-in;
}
```

--------------------------------

### Apply custom animation to transition pseudo-elements

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/view_transition_api/using/index.md

Defines custom keyframe animations and applies them directly to the old and new view snapshot pseudo-elements.

```css
@keyframes grow-x {
  from {
    transform: scaleX(0);
  }
  to {
    transform: scaleX(1);
  }
}

@keyframes shrink-x {
  from {
    transform: scaleX(1);
  }
  to {
    transform: scaleX(0);
  }
}

::view-transition-group(figure-caption) {
  height: auto;
  right: 0;
  left: auto;
  transform-origin: right center;
}

::view-transition-old(figure-caption) {
  animation: 0.25s linear both shrink-x;
}

::view-transition-new(figure-caption) {
  animation: 0.25s 0.25s linear both grow-x;
}
```

--------------------------------

### Animate view transition pseudo-elements for a named element

Source: https://github.com/mdn/content/blob/main/files/en-us/web/css/reference/properties/view-transition-name/index.md

Use ::view-transition-old() and ::view-transition-new() to define custom animations for the before and after snapshots of an element with a specific view-transition-name.

```css
::view-transition-old(figure-caption) {
  animation: 0.25s linear both shrink-x;
}

::view-transition-new(figure-caption) {
  animation: 0.25s 0.25s linear both grow-x;
}
```

--------------------------------

### Style view transition pseudo-elements with custom animations

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/view_transition_api/using_element-scoped/index.md

Applies rotation animations to universal transition pseudo-elements while assigning fade animations specifically to the wrapper transition pseudo-elements.

```css
::view-transition-old(*) {
  animation: rotate-out 0.3s 1 both linear;
}

::view-transition-new(*) {
  animation: rotate-in 0.3s 0.3s 1 both linear;
}

::view-transition-old(wrapper) {
  animation: fade-out 0.3s 1 both linear;
}

::view-transition-new(wrapper) {
  animation: fade-in 0.3s 0.3s 1 both linear;
}
```
