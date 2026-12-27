# mdn-web-docs — fetch api abortcontroller readable stream sse

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### Cancel fetch iteration using AbortSignal

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/streams_api/using_readable_streams/index.md

Cancels a streaming fetch operation using an AbortController signal passed to fetch(). Aborting cancels stream consumption during async iteration.

```javascript
const aborter = new AbortController();
button.addEventListener("click", () => aborter.abort());
logChunks("http://example.com/somefile.txt", { signal: aborter.signal });

async function logChunks(url, { signal }) {
  const response = await fetch(url, { signal });
  for await (const chunk of response.body) {
    // Do something with the chunk
  }
}
```

--------------------------------

### Consuming a fetch() using asynchronous iteration

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/streams_api/using_readable_streams/index.md

If you want to stop iterating the stream you can cancel the `fetch()` operation using an [`AbortController`](/en-US/docs/Web/API/AbortController) and its associated [`AbortSignal`](/en-US/docs/Web/API/AbortSignal):

Alternatively, you can exit the loop using `break`, as shown in the code below.
Note that code in the loop is only run when the stream has new data to process, so there may be some delay between the signal being aborted and `break` being called.

--------------------------------

### Consume a ReadableStream using async iteration and AbortController

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/streams_api/using_readable_streams/index.md

Reads stream chunks sequentially from response.body using a for await...of loop. Handles cancellation via AbortSignal and catches TypeErrors if the browser lacks async iteration support.

```javascript
let bytes = 0;

const aborter = new AbortController();
button.addEventListener("click", () => aborter.abort());
logChunks("http://example.com/somefile.txt", { signal: aborter.signal });

async function logChunks(url, { signal }) {
  try {
    const response = await fetch(url, signal);
    for await (const chunk of response.body) {
      if (signal.aborted) throw signal.reason;
      bytes += chunk.length;
      logConsumer(`Chunk: ${chunk}. Read ${bytes} characters.`);
    }
  } catch (e) {
    if (e instanceof TypeError) {
      console.log(e);
      logConsumer("TypeError: Browser may not support async iteration");
    } else {
      logConsumer(`Error in async iterator: ${e}.`);
    }
  }
}
```

--------------------------------

### AbortController.prototype.abort()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/abortcontroller/index.md

Aborts an asynchronous operation before it has completed, such as fetch requests, body consumption, and streams.

```APIDOC
### Method

`controller.abort()`

### Description
Aborts an asynchronous operation before it has completed. This is able to abort fetch requests, consumption of any response bodies, and streams.
```

--------------------------------

### AbortController: abort() method

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/abortcontroller/abort/index.md

The **`abort()`** method of the {{domxref("AbortController")}} interface aborts an asynchronous operation before it has completed.
This is able to abort [fetch requests](/en-US/docs/Web/API/Window/fetch), the consumption of any response bodies, or streams.
