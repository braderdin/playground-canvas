# mdn-web-docs — broadcastchannel messagechannel cross tab communication

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### BroadcastChannel communication across tabs

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/broadcast_channel_api/index.md

From the Broadcast Channel API overview: creating/joining a named channel, posting a message to every other same-origin tab via bc.postMessage(), and receiving messages in other tabs through the onmessage handler. This directly answers the 'BroadcastChannel across tabs' part of the question.

```javascript
// Connection to a broadcast channel
const bc = new BroadcastChannel("test_channel");
// ...
// Example of sending of a very simple message
bc.postMessage("This is a test message.");
// ...
// A handler that only logs the event to the console:
bc.onmessage = (event) => {
  console.log(event);
};
```

--------------------------------

### BroadcastChannel real-time cross-context sync (connect, send, receive, close)

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/broadcast_channel_api/index.md

Shows how the Broadcast Channel API provides real-time communication between browsing contexts on the same origin: joining a named channel with `new BroadcastChannel("test_channel")`, broadcasting arbitrary (structured-cloneable) data with `postMessage()`, receiving messages via the `message` event (`onmessage`), and leaving the channel with `close()`. This is the canonical MDN code for BroadcastChannel-based real-time sync between tabs/frames/workers of the same origin.

```javascript
// Connection to a broadcast channel
const bc = new BroadcastChannel("test_channel");
// ...
// Example of sending of a very simple message
bc.postMessage("This is a test message.");
// ...
// A handler that only logs the event to the console:
bc.onmessage = (event) => {
  console.log(event);
};
// ...
// Disconnect the channel
bc.close();
```

--------------------------------

### BroadcastChannel

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/broadcastchannel/index.md

The **`BroadcastChannel`** interface represents a named channel that any {{glossary("browsing context")}} of a given {{glossary("origin")}} can subscribe to. It allows communication between different documents (in different windows, tabs, frames or iframes) of the same origin. Messages are broadcasted via a {{domxref("BroadcastChannel/message_event", "message")}} event fired at all `BroadcastChannel` objects listening to the channel, except the object that sent the message.

--------------------------------

### Broadcast Channel API

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/broadcast_channel_api/index.md

The **Broadcast Channel API** allows basic communication between {{glossary("browsing context", "browsing contexts")}} (that is, _windows_, _tabs_, _frames_, or _iframes_) and workers on the same {{glossary("origin")}}.

> [!NOTE]
> To be exact, communication is allowed between browsing contexts using the same [storage partition](/en-US/docs/Web/Privacy/Guides/State_Partitioning). Storage is first partitioned according to top-level sites—so for example, if you have one opened page at `a.com` that embeds an iframe from `b.com`, and another page opened to `b.com`, then the iframe cannot communicate with the second page despite them being technically same-origin. However, if the first page is also on `b.com`, then the iframe can communicate with the second page.

By creating a {{domxref("BroadcastChannel")}} object, you can receive any messages that are posted to it. You don't have to maintain a reference to the frames or workers you wish to communicate with: they can "subscribe" to a particular channel by constructing their own {{domxref("BroadcastChannel")}} with the same name, and have bi-directional communication between all of them.

--------------------------------

### Receiving BroadcastChannel messages in a same-origin page

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/broadcastchannel/message_event/index.md

A receiver page subscribes to the BroadcastChannel and listens for the message event (also available via the onmessage property) to receive broadcast data sent from other same-origin browsing contexts.

```javascript
const channel = new BroadcastChannel("example-channel");
channel.addEventListener("message", (event) => {
  received.textContent = event.data;
});
```
