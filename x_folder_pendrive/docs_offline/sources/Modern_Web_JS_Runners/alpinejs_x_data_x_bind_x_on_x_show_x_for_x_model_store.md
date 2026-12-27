# alpinejs — x-data x-bind x-on x-show x-for x-model store

- Category: Modern_Web_JS_Runners
- Library ID: /alpinejs/alpine
- Source: Context7 MCP

### Search input with x-data, x-model, and x-for

Source: https://github.com/alpinejs/alpine/blob/main/packages/docs/src/en/start-here.md

Complete search input component using Alpine directives: x-data, x-model, x-for, and x-text. The x-data object holds search, items, and a filteredItems getter that filters items based on the search string. The template renders a list filtered by the input value.

```alpine
<div
    x-data="{
        search: '',

        items: ['foo', 'bar', 'baz'],

        get filteredItems() {
            return this.items.filter(
                i => i.startsWith(this.search)
            )
        }
    }"
>
    <input x-model="search" placeholder="Search...">

    <ul>
        <template x-for="item in filteredItems" :key="item">
            <li x-text="item"></li>
        </template>
    </ul>
</div>
```

--------------------------------

### Toggle class with x-bind and x-on

Source: https://github.com/alpinejs/alpine/blob/main/packages/docs/src/en/directives/bind.md

Toggles a 'hidden' class on a div based on the 'open' state, using x-on:click to update the state and :class to bind the class.

```alpine
<div x-data="{ open: false }">
    <button x-on:click="open = ! open">Toggle Dropdown</button>

    <div :class="open ? '' : 'hidden'">
        Dropdown Contents...
    </div>
</div>
```

--------------------------------

### model

Source: https://github.com/alpinejs/alpine/blob/main/packages/docs/src/en/directives/model.md

`x-model` allows you to bind the value of an input element to Alpine data.

Here's a simple example of using `x-model` to bind the value of a text field to a piece of data in Alpine.

```alpine
<div x-data="{ message: '' }">
    <input type="text" x-model="message">

    <span x-text="message"></span>
</div>
```

Now as the user types into the text field, the `message` will be reflected in the `<span>` tag.

`x-model` is two-way bound, meaning it both "sets" and "gets". In addition to changing data, if the data itself changes, the element will reflect the change.

We can use the same example as above but this time, we'll add a button to change the value of the `message` property.

```alpine
<div x-data="{ message: '' }">
    <input type="text" x-model="message">

    <button x-on:click="message = 'changed'">Change Message</button>
</div>
```

Now when the `<button>` is clicked, the input element's value will instantly be updated to "changed".

`x-model` works with the following input elements:

* `<input type="text">`
* `<textarea>`
* `<input type="checkbox">`
* `<input type="radio">`
* `<select>`
* `<input type="range">`

--------------------------------

### x-bind > Binding classes

Source: https://github.com/alpinejs/alpine/blob/main/packages/docs/src/en/directives/bind.md

`x-bind` is most often useful for setting specific classes on an element based on your Alpine state.

Here's a simple example of a simple dropdown toggle, but instead of using `x-show`, we'll use a "hidden" class to toggle an element.

```alpine
<div x-data="{ open: false }">
    <button x-on:click="open = ! open">Toggle Dropdown</button>

    <div :class="open ? '' : 'hidden'">
        Dropdown Contents...
    </div>
</div>
```

Now, when `open` is `false`, the "hidden" class will be added to the dropdown.

--------------------------------

### Use :key with x-for for unique keys

Source: https://github.com/alpinejs/alpine/blob/main/packages/docs/src/en/directives/for.md

Specify unique keys for each x-for iteration using the :key binding. This is important when re-ordering items to avoid odd side-effects.

```alpine
<ul x-data="{ colors: [
    { id: 1, label: 'Red' },
    { id: 2, label: 'Orange' },
    { id: 3, label: 'Yellow' },
]}">
    <template x-for="color in colors" :key="color.id">
        <li x-text="color.label"></li>
    </template>
</ul>
```
