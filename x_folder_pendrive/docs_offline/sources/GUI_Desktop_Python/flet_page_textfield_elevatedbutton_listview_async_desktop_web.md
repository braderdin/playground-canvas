# flet — Page TextField ElevatedButton ListView async desktop web

- Category: GUI_Desktop_Python
- Library ID: /websites/flet_dev
- Source: Context7 MCP

### Large Lists > ListView

Source: https://flet.dev/docs/cookbook/large-lists/

`ListView` could be either vertical (default) or horizontal. ListView items are displayed one after another in the scroll direction.

ListView already implements effective on demand rendering of its children, but scrolling performance could be further improved if you can set the same fixed height or width (for `horizontal` ListView) for all items ("extent"). This could be done by either setting absolute extent with `item_extent` property or making the extent of all children equal to the extent of the first child by setting `first_item_prototype` to `True`.

Let's output a list of 5,000 items using ListView control:

```python
import flet as ft

def main(page: ft.Page):
    lv = ft.ListView(expand=True, spacing=10)
    for i in range(5000):
        lv.controls.append(ft.Text(f"Line {i}"))
    page.add(lv)

ft.run(main, view=ft.AppView.WEB_BROWSER)
```

Now the scrolling is smooth and fast enough to follow mouse movements:

note

We used `expand=True` in ListView constructor. In order to function properly, ListView must have a height (or width if `horizontal`) specified. You could set an absolute size, e.g. `ListView(height=300, spacing=10)`, but in the example above we make ListView to take all available space on the page, i.e. expand. Read more about `Control.expand` property.

--------------------------------

### Implement improved chat layout

Source: https://flet.dev/docs/tutorials/chat/

Use a ListView for scrollable messages, a Container with border, a TextField for input, and an IconButton for sending. The expand property makes controls fill available space. This layout replaces the previous Column and Button.

```python
    # Chat messages
    chat = ft.ListView(
        expand=True,
        spacing=10,
        auto_scroll=True,
    )

    # A new message entry form
    new_message = ft.TextField(
        hint_text="Write a message...",
        autofocus=True,
        shift_enter=True,
        min_lines=1,
        max_lines=5,
        filled=True,
        expand=True,
        on_submit=send_message_click,
    )

    # Add everything to the page
    page.add(
        ft.Container(
            content=chat,
            border=ft.Border.all(1, ft.Colors.OUTLINE),
            border_radius=5,
            padding=10,
            expand=True,
        ),
        ft.Row(
            [
                new_message,
                ft.IconButton(
                    icon=ft.Icons.SEND_ROUNDED,
                    tooltip="Send message",
                    on_click=send_message_click,
                ),
            ]
        ),
    )
```

--------------------------------

### Flet control refs example with TextField and Column

Source: https://flet.dev/docs/cookbook/control-refs/

Shows how to keep references to Flet controls (TextField, Column) in variables and use them in an async on_click handler to append greeting text, clear fields, and focus the first field. Demonstrates the standard pattern of creating controls at the start of main() and adding them via page.add().

```python
import flet as ft

def main(page):
    first_name = ft.TextField(label="First name", autofocus=True)
    last_name = ft.TextField(label="Last name")
    greetings = ft.Column()

    async def btn_click(e):
        greetings.controls.append(ft.Text(f"Hello, {first_name.value} {last_name.value}!"))
        first_name.value = ""
        last_name.value = ""
        page.update()
        await first_name.focus()

    page.add(
        first_name,
        last_name,
        ft.Button("Say hello!", on_click=btn_click),
        greetings,
    )

ft.run(main)
```

--------------------------------

### Publish web app as dynamic website > Sync and async handlers

Source: https://flet.dev/docs/publish/web/dynamic-website/

In a Flet web app you can mix sync and async handlers.

For example, you can write an app like this:

```python
import flet as ft
import time
import asyncio

def main(page: ft.Page):

    def handler(e):
        time.sleep(3)
        page.add(ft.Text("Handler clicked"))

    async def handler_async(e):
        await asyncio.sleep(3)
        page.add(ft.Text("Async handler clicked"))

    page.add(
        ft.Button("Call handler", on_click=handler),
        ft.Button("Call async handler", on_click=handler_async)
    )

ft.run(main)
```

In the example, a click on one button is handled by a blocking handler while a click on the second button calls an async handler. The first handler runs in a `threading.Thread`, while the second runs as an `asyncio.Task`.

In web apps, threads are a finite resource. A thread pool is usually used and can become a bottleneck as the number of users grows.

If your app is mostly doing I/O (database, web API) and you can use async-ready libraries, prefer async handlers.

Check FastAPI's article about async/await to better understand the differences between concurrency and parallelism.

--------------------------------

### ListView

Source: https://flet.dev/docs/controls/listview/

A scrollable list of controls arranged linearly. It displays its children one after another in the scroll direction, and in the cross axis the children are required to fill the ListView.

```APIDOC
## ListView

### Description
A scrollable list of controls arranged linearly. It displays its children one after another in the scroll direction. In the cross axis, the children are required to fill the ListView.

### Properties
- `build_controls_on_demand` - Whether the `controls` should be built lazily/on-demand, i.e.
- `cache_extent` - The viewport has an area before and after the visible area to cache items that are about to become visible when the user scrolls.
- `clip_behavior` - Defines how to clip the `controls`.
- `controls` - A list of `Control`s to display inside ListView.
- `divider_thickness` - If greater than `0` then `Divider` is used as a spacing between list view items.
- `first_item_prototype` - Whether the dimensions of the first item should be used as a "prototype" for all other items.
- `horizontal` - Whether the `controls` should be laid out horizontally.
- `item_extent` - A fixed height or width (when `horizontal` is `True`) of an item to optimize rendering.
- `padding` - The amount of space by which to inset the `controls`.
- `prototype_item` - A control to be used as a "prototype" for all items, i.e.
- `reverse` - Whether the scroll view scrolls in the reading direction.
- `semantic_child_count` - The number of children that will contribute semantic information.
- `spacing` - The height of divider between the `controls`.

### Request Example
```python
ft.ListView(
    controls=[ft.Text(f"Item {i}") for i in range(1, 6)],
)
```
```
