# gradio — streaming api client deployment

- Category: Cloud_HF_Spaces_Gradio
- Library ID: /gradio-app/gradio
- Source: Context7 MCP

### Server mode > A Minimal Example

Source: https://github.com/gradio-app/gradio/blob/main/guides/09_gradio-clients-and-lite/08_server-mode.md

Here's the simplest possible Server mode app — a single API endpoint with no UI:

```python
from gradio import Server

app = Server()

@app.api(name="hello")
def hello(name: str) -> str:
    return f"Hello, {name}!"

app.launch()
```

That's it. When you run this script, you get:

- A Gradio API endpoint at `/gradio_api/call/hello` with queuing and SSE streaming
- Auto-generated API docs at `/gradio_api/info`
- A Python and JavaScript client that can call `/hello` by name

You can test it with the Gradio Python client:

```python
from gradio_client import Client

client = Client("http://localhost:7860")
result = client.predict("World", api_name="/hello")
print(result)  # "Hello, World!"
```

--------------------------------

### Gradio Client Streaming with submit()

Source: https://github.com/gradio-app/gradio/blob/main/client/js/index.html

Connects to a Gradio app and submits a message to the '/chat' endpoint. Iterates over the response stream, logging each data chunk. Two concurrent submissions are made with different messages.

```JavaScript
import { Client } from "./dist/index.js";
console.log(Client);
const client = await Client.connect("pngwn/chatinterface_streaming_echo");
async function run(message, n) {
  // console.log(client);
  const req = client.submit("/chat", { message });
  console.log("start");
  for await (const c of req) {
    if (c.type === "data") {
      console.log(`${n}: ${c.data[0]}`);
    }
  }
  console.log("end");
  return "hi";
}
run("My name is frank", 1);
run("Hello there", 2);
console.log("boo");
```

--------------------------------

### The /call REST API for named endpoints: POST queues the job and returns an event_id, GET streams the result

Source: https://github.com/gradio-app/gradio/blob/main/gradio/routes.py

These FastAPI routes implement the /call HTTP API used to invoke named API endpoints on queued jobs. POST /call/{api_name} resolves the named endpoint and calls queue_join_helper, which pushes the job onto the queue (blocks._queue.push(...)) and returns {"event_id": ...} (a 503/422/400 with the error detail if the queue is full, validation fails, or another error occurs). GET /call/{api_name}/{event_id} then looks up the queued event by its event_id and streams the job output as server-sent events (event: complete / generating / error / heartbeat).

```python
        @router.post("/call/{api_name}", dependencies=[Depends(login_check)])
        @router.post("/call/{api_name}/", dependencies=[Depends(login_check)])
        async def simple_predict_post(
            api_name: str,
            body: SimplePredictBody,
            request: fastapi.Request,
            username: str = Depends(get_current_user),
        ):
            full_body = PredictBody(**body.model_dump(), simple_format=True)  # type: ignore
            fn = route_utils.get_fn(
                blocks=app.get_blocks(), api_name=api_name, body=full_body
            )
            prepare_simple_api_data(full_body, fn)
            full_body.fn_index = fn._id
            return await queue_join_helper(full_body, request, username)

        # ...
        async def queue_join_helper(
            body: PredictBody,
            request: fastapi.Request,
            username: str,
        ):
            blocks = app.get_blocks()

            if blocks._queue.server_app is None:
                blocks._queue.set_server_app(app)

            if blocks._queue.stopped:
                raise HTTPException(
                    status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                    detail="Queue is stopped.",
                )
            body = PredictBodyInternal(**body.model_dump(), request=request)  # type: ignore
            success, event_id, state = await blocks._queue.push(
                body=body, request=request, username=username
            )
            error_map = {
                "queue_full": status.HTTP_503_SERVICE_UNAVAILABLE,
                "validator_error": status.HTTP_422_UNPROCESSABLE_CONTENT,
                "error": status.HTTP_400_BAD_REQUEST,
                "success": status.HTTP_200_OK,
            }

            if not success:
                status_code = error_map[state]
                raise HTTPException(status_code=status_code, detail=event_id)
            return {"event_id": event_id}

        # ...
        @router.get(
            "/call/v2/{api_name}/{event_id}", dependencies=[Depends(login_check)]
        )
        @router.get("/call/{api_name}/{event_id}", dependencies=[Depends(login_check)])
        async def simple_predict_get(
            request: fastapi.Request,
            event_id: str,
        ):
            def process_msg(message: EventMessage) -> str | None:
                msg = message.model_dump()
                if isinstance(message, ProcessCompletedMessage):
                    event = "complete" if message.success else "error"
                    data = (
                        msg["output"].get("data") if message.success else msg["output"]
                    )
                elif isinstance(message, ProcessGeneratingMessage):
                    event = "generating" if message.success else "error"
                    data = (
                        msg["output"].get("data") if message.success else msg["output"]
                    )
                elif isinstance(message, HeartbeatMessage):
                    event = "heartbeat"
                    data = None
                elif isinstance(message, UnexpectedErrorMessage):
                    event = "error"
                    data = message.message
                else:
                    return None
                return f"event: {event}\ndata: {json.dumps(data)}\n\n"

            queue = app.get_blocks()._queue
            event = queue.event_ids_to_events.get(event_id)
            if event is not None:
                session_hash = event.session_hash
            else:
                # A finished event is no longer held, but this route is normally
                # called after it finishes. `pending_event_ids_session` keeps the
                # id until the completion message is delivered, which is exactly
                # this window. Falling back to the event id only works for a
                # caller who sent no session hash of their own, since `Event`
                # defaults `session_hash` to its own id.
                session_hash = next(
                    (
                        s
                        for s, ids in queue.pending_event_ids_session.items()
                        if event_id in ids
                    ),
                    event_id,
                )
            return await queue_data_helper(request, session_hash, process_msg)
```

--------------------------------

### Iterate submission events for data and status

Source: https://github.com/gradio-app/gradio/blob/main/client/js/README.md

Iterate over the submission async iterator to handle "data" and "status" events. "data" events fire when the API computes a value and may fire multiple times if the endpoint supports streaming. "status" events fire when the request status changes.

```ts
import { Client } from "@gradio/client";

const app = await Client.connect("user/space-name");
const submission = app
	.submit("/predict", { name: "Chewbacca" })

	for await (const msg of submission) {
		if (msg.type === "data") {
			console.log(msg.data);
		}

		if (msg.type === "status") {
			console.log(msg);
		}
	}
```

--------------------------------

### SSE stream for an initiated request (event frames + text/event-stream response)

Source: https://github.com/gradio-app/gradio/blob/main/gradio/routes.py

GET /gradio_api/call/{api_name}/{event_id} formats queued messages into Server-Sent Events (event: generating / complete / error / heartbeat with data: JSON payloads) and returns a StreamingResponse with media_type="text/event-stream". Together with the POST endpoint this is exactly the REST named-endpoint call + SSE flow usable without any Gradio client library.

```python
        @router.get(
            "/call/v2/{api_name}/{event_id}", dependencies=[Depends(login_check)]
        )
        @router.get("/call/{api_name}/{event_id}", dependencies=[Depends(login_check)])
        async def simple_predict_get(
            request: fastapi.Request,
            event_id: str,
        ):
            def process_msg(message: EventMessage) -> str | None:
                msg = message.model_dump()
                if isinstance(message, ProcessCompletedMessage):
                    event = "complete" if message.success else "error"
                    data = (
                        msg["output"].get("data") if message.success else msg["output"]
                    )
                elif isinstance(message, ProcessGeneratingMessage):
                    event = "generating" if message.success else "error"
                    data = (
                        msg["output"].get("data") if message.success else msg["output"]
                    )
                elif isinstance(message, HeartbeatMessage):
                    event = "heartbeat"
                    data = None
                elif isinstance(message, UnexpectedErrorMessage):
                    event = "error"
                    data = message.message
                else:
                    return None
                return f"event: {event}\ndata: {json.dumps(data)}\n\n"

...
            return StreamingResponse(
                sse_stream(request),
                media_type="text/event-stream",
            )
```
