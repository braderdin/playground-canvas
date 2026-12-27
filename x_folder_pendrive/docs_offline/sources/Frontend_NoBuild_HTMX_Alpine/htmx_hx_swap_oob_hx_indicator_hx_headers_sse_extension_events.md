# htmx — hx-swap-oob hx-indicator hx-headers sse extension events

- Category: Frontend_NoBuild_HTMX_Alpine
- Library ID: /bigskysoftware/htmx
- Source: Context7 MCP

### Listening to events dispatched by this extension > htmx:sseBeforeMessage

Source: https://github.com/bigskysoftware/htmx/blob/master/www/content/extensions/sse.md

#### `htmx:sseBeforeMessage`

This event is dispatched just before the SSE event data is swapped into the DOM. If you don't want to swap
call `preventDefault()` on the event. Additionally the `detail` field is
a [MessageEvent](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/message_event) - this is the event created
by [EventSource](https://developer.mozilla.org/en-US/docs/Web/API/EventSource) when it receives an SSE message.

##### Details

* `detail.elt` - The swap target.

--------------------------------

### Listening to events dispatched by this extension > htmx:sseMessage

Source: https://github.com/bigskysoftware/htmx/blob/master/www/content/extensions/sse.md

#### `htmx:sseMessage`

This event is dispatched after the SSE event data has been swapped into the DOM. The `detail` field is
a [MessageEvent](https://developer.mozilla.org/en-US/docs/Web/API/EventSource/message_event) - this is the event created
by [EventSource](https://developer.mozilla.org/en-US/docs/Web/API/EventSource) when it receives an SSE message.

--------------------------------

### Listening to events dispatched by this extension

Source: https://github.com/bigskysoftware/htmx/blob/master/www/content/extensions/sse.md

This extension dispatches several events. You can listen for these events like so:

```javascript
document.body.addEventListener('htmx:sseBeforeMessage', function (e) {
    // do something before the event data is swapped in
})
```

Each event object has a `detail` field that contains details of the event.

--------------------------------

### Listen for htmx:sseBeforeMessage event

Source: https://github.com/bigskysoftware/htmx/blob/master/www/content/extensions/sse.md

Add an event listener for the htmx:sseBeforeMessage event to perform actions before SSE event data is swapped into the DOM. The event object has a detail field containing details of the event.

```javascript
document.body.addEventListener('htmx:sseBeforeMessage', function (e) {
    // do something before the event data is swapped in
})
```

--------------------------------

### Out-of-Band Swap with hx-swap-oob

Source: https://github.com/bigskysoftware/htmx/blob/master/www/content/docs.md

This HTML response demonstrates an out-of-band swap using hx-swap-oob. The element with id "message" is swapped directly into the DOM, while additional text is swapped into the target normally. This technique allows piggy-backing updates on other requests.

```html
<div id="message" hx-swap-oob="true">Swap me directly!</div>
Additional Content
```
