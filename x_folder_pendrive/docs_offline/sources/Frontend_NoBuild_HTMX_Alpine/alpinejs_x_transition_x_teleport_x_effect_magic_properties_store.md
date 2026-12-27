# alpinejs — x-transition x-teleport x-effect magic properties store

- Category: Frontend_NoBuild_HTMX_Alpine
- Library ID: /websites/alpinejs_dev
- Source: Context7 MCP

### x-effect

Source: https://alpinejs.dev/directives/effect

`x-effect` is a useful directive for re-evaluating an expression when one of its dependencies change. You can think of it as a watcher where you don't have to specify what property to watch, it will watch all properties used within it.

If this definition is confusing for you, that's ok. It's better explained through an example:

```
<div x-data="{ label: 'Hello' }" x-effect="console.log(label)">
    <button @click="label += ' World!'">Change Message</button>
</div>

<div x-data="{ label: 'Hello' }" x-effect="console.log(label)">
    <button @click="label += ' World!'">Change Message</button>
</div>
```

When this component is loaded, the `x-effect` expression will be run and "Hello" will be logged into the console.

Because Alpine knows about any property references contained within `x-effect`, when the button is clicked and `label` is changed, the effect will be re-triggered and "Hello World!" will be logged to the console.

--------------------------------

### x-effect to react to state changes

Source: https://alpinejs.dev/essentials/lifecycle

x-effect runs the provided code immediately and re-runs it whenever any Alpine data used inside changes. Unlike $watch, it does not provide the previous value.

```html
<div x-data="{ open: false }" x-effect="console.log(open)">

<div x-data="{ open: false }" x-effect="console.log(open)">
```

--------------------------------

### x-transition:enter and x-transition:leave with different durations

Source: https://alpinejs.dev/essentials/templating

Specifies different durations for enter (500ms) and leave (1000ms) transitions using x-transition:enter and x-transition:leave.

```html
<div
    x-show="open"
    x-transition:enter.duration.500ms
    x-transition:leave.duration.1000ms
>

<div
    x-show="open"
    x-transition:enter.duration.500ms
    x-transition:leave.duration.1000ms
>
```

--------------------------------

### Teleport modal to body with x-teleport

Source: https://alpinejs.dev/directives/teleport

Use x-teleport on a <template> element to append its contents to a selector like 'body'. The selector can be any valid CSS selector passed to document.querySelector. In this contrived modal example, the modal content is teleported to the end of the body, so it appears after other content placed after the modal markup.

```html
<body>
    <div x-data="{ open: false }">
        <button @click="open = ! open">Toggle Modal</button>
 
        <template x-teleport="body">
            <div x-show="open">
                Modal contents...
            </div>
        </template>
    </div>
 
    <div>Some other content placed AFTER the modal markup.</div>
 
    ...
 
</body>
```

```html
<body>
    <div x-data="{ open: false }">
        <button @click="open = ! open">Toggle Modal</button>

        <template x-teleport="body">
            <div x-show="open">
                Modal contents...
            </div>
        </template>
    </div>

    <div>Some other content placed AFTER the modal markup.</div>

    ...

</body>
```

--------------------------------

### Basic x-transition with x-show

Source: https://alpinejs.dev/directives/transition

Adds x-transition to an element with x-show to fade and scale it when toggled. Requires a parent with x-data.

```html
<div x-data="{ open: false }">
    <button @click="open = ! open">Toggle</button>
 
    <div x-show="open" x-transition>
        Hello 👋
    </div>
</div>
```

```html
<div x-data="{ open: false }">
    <button @click="open = ! open">Toggle</button>

    <div x-show="open" x-transition>
        Hello 👋
    </div>
</div>
```
