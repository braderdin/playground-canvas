# mdn-web-docs — eventsource websocket web workers blob download

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### Download a Blob as a file (object URL + download attribute)

Source: https://github.com/mdn/content/blob/main/files/en-us/web/javascript/guide/resource_management/index.md

Shows how a local file-oriented web app creates a Blob, turns it into an object URL with URL.createObjectURL(), and triggers a browser download by setting link.href, link.download and calling link.click(). It also demonstrates properly releasing the object URL with URL.revokeObjectURL() so the resource does not leak. This directly answers the 'file download Blob' part of the question.

```javascript
const downloadButton = document.getElementById("download-button");
const exampleBlob = new Blob(["example data"]);

downloadButton.addEventListener("click", () => {
  using disposer = new DisposableStack();
  const link = document.createElement("a");
  const url = disposer.adopt(
    URL.createObjectURL(exampleBlob),
    URL.revokeObjectURL,
  );

  link.href = url;
  link.download = "example.txt";
  link.click();
});
```

--------------------------------

### Downloading canvas-generated content via Blob, URL.createObjectURL and a download link

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/mediastream_recording_api/index.md

From the MediaStream Recording API overview. It records a `canvas.captureStream()` stream into chunks, then downloads the result: the chunks are wrapped in a `Blob`, a `URL.createObjectURL(blob)` URL is created, and an `a` element with a `download` attribute is clicked to save the file, followed by `URL.revokeObjectURL()`. This is the direct Blob → object URL → download-link pattern the query asks about.

```javascript
const canvas = document.querySelector("canvas");

// Optional frames per second argument.
const stream = canvas.captureStream(25);
const recordedChunks = [];

console.log(stream);
const options = { mimeType: "video/webm; codecs=vp9" };
const mediaRecorder = new MediaRecorder(stream, options);

mediaRecorder.ondataavailable = handleDataAvailable;
mediaRecorder.start();

function handleDataAvailable(event) {
  console.log("data-available");
  if (event.data.size > 0) {
    recordedChunks.push(event.data);
    console.log(recordedChunks);
    download();
  } else {
    // …
  }
}
function download() {
  const blob = new Blob(recordedChunks, {
    type: "video/webm",
  });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  document.body.appendChild(a);
  a.style = "display: none";
  a.href = url;
  a.download = "test.webm";
  a.click();
  URL.revokeObjectURL(url);
}
```

--------------------------------

### EventSource()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/eventsource/eventsource/index.md

Initializes and returns a newly created EventSource instance connecting to a remote resource. It allows configuring CORS credential settings via optional parameters.

```APIDOC
## EventSource() Constructor

### Description
The `EventSource()` constructor returns a newly-created `EventSource` instance, which represents a connection to a remote resource serving server-sent events.

### Syntax
```javascript
new EventSource(url)
new EventSource(url, options)
```

### Parameters
- **url** (string) - Required. A string representing the location of the remote resource serving the events/messages.
- **options** (object) - Optional. Provides options to configure the new connection.
  - **withCredentials** (boolean) - Optional. Defaults to `false`. Indicates if CORS should be set to `include` credentials.

### Return Value
A newly created `EventSource` object.

### Example
```javascript
const evtSource = new EventSource("sse.php");
const eventList = document.querySelector("ul");

evtSource.onmessage = (e) => {
  const newElement = document.createElement("li");
  newElement.textContent = `message: ${e.data}`;
  eventList.appendChild(newElement);
};
```
```

--------------------------------

### Receive server-sent events using EventSource()

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/eventsource/eventsource/index.md

Creates an EventSource connection to a server-sent events endpoint and handles incoming message events by appending them to a DOM list element.

```javascript
const evtSource = new EventSource("sse.php");
const eventList = document.querySelector("ul");

evtSource.onmessage = (e) => {
  const newElement = document.createElement("li");

  newElement.textContent = `message: ${e.data}`;
  eventList.appendChild(newElement);
};
```

--------------------------------

### Worker() constructor

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/worker/index.md

Creates a dedicated web worker that executes the script at the specified URL or Blob URL.

```APIDOC
## Worker(aURL)

### Description
Creates a dedicated web worker that executes the script at the specified URL. This also works for Blob URLs.

### Syntax
```javascript
new Worker(aURL)
```

### Parameters
- **aURL** (string | URL) - The URL of the script the worker will execute.

### Return Value
- Returns a newly created `Worker` instance.
```
