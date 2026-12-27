# slack-sdk — WebClient chat_postMessage SocketModeClient events

- Category: Messaging_Bots_MQTT_IoT
- Library ID: /slackapi/python-slack-sdk
- Source: Context7 MCP

### Initialize SocketModeClient and handle events

Source: https://github.com/slackapi/python-slack-sdk/blob/main/docs/english/socket-mode.md

Sets up a SocketModeClient with an app-level token and WebClient, then defines a process function to handle events_api and interactive requests. It acknowledges requests, adds a reaction to new messages, and opens a modal for the hello-shortcut callback. Finally, it appends the listener and connects.

```python
import os
from slack_sdk.web import WebClient
from slack_sdk.socket_mode import SocketModeClient

# Initialize SocketModeClient with an app-level token + WebClient
client = SocketModeClient(
    # This app-level token will be used only for establishing a connection
    app_token=os.environ.get("SLACK_APP_TOKEN"),  # xapp-A111-222-xyz
    # You will be using this WebClient for performing Web API calls in listeners
    web_client=WebClient(token=os.environ.get("SLACK_BOT_TOKEN"))  # xoxb-111-222-xyz
)

from slack_sdk.socket_mode.response import SocketModeResponse
from slack_sdk.socket_mode.request import SocketModeRequest

def process(client: SocketModeClient, req: SocketModeRequest):
    if req.type == "events_api":
        # Acknowledge the request anyway
        response = SocketModeResponse(envelope_id=req.envelope_id)
        client.send_socket_mode_response(response)

        # Add a reaction to the message if it's a new message
        if req.payload["event"]["type"] == "message" \
            and req.payload["event"].get("subtype") is None:
            client.web_client.reactions_add(
                name="eyes",
                channel=req.payload["event"]["channel"],
                timestamp=req.payload["event"]["ts"],
            )
    if req.type == "interactive" \
        and req.payload.get("type") == "shortcut":
        if req.payload["callback_id"] == "hello-shortcut":
            # Acknowledge the request
            response = SocketModeResponse(envelope_id=req.envelope_id)
            client.send_socket_mode_response(response)
            # Open a welcome modal
            client.web_client.views_open(
                trigger_id=req.payload["trigger_id"],
                view={
                    "type": "modal",
                    "callback_id": "hello-modal",
                    "title": {
                        "type": "plain_text",
                        "text": "Greetings!"
                    },
                    "submit": {
                        "type": "plain_text",
                        "text": "Good Bye"
                    },
                    "blocks": [
                        {
                            "type": "section",
                            "text": {
                                "type": "mrkdwn",
                                "text": "Hello!"
                            }
                        }
                    ]
                }
            )

    if req.type == "interactive" \
        and req.payload.get("type") == "view_submission":
        if req.payload["view"]["callback_id"] == "hello-modal":
            # Acknowledge the request and close the modal
            response = SocketModeResponse(envelope_id=req.envelope_id)
            client.send_socket_mode_response(response)

# Add a new listener to receive messages from Slack
# You can add more listeners like this
client.socket_mode_request_listeners.append(process)
# Establish a WebSocket connection to the Socket Mode servers
client.connect()
# Just not to stop this process
from threading import Event
Event().wait()
```

--------------------------------

### chat_postMessage

Source: https://github.com/slackapi/python-slack-sdk/blob/main/docs/reference/web/legacy_client.html

Sends a message to a channel. This method is part of the Slack WebClient and calls the chat.postMessage API.

```APIDOC
## chat_postMessage

### Description
Sends a message to a channel. This method is part of the Slack WebClient and calls the chat.postMessage API.

### Method
POST

### Endpoint
chat.postMessage

### Parameters
#### Request Body
- **channel** (string) - Required - The channel to send the message to.
- **text** (string) - Optional - The text of the message.
- **as_user** (boolean) - Optional - Whether to send the message as the authenticated user.
- **attachments** (array/string) - Optional - Attachments to include.
- **blocks** (array/string) - Optional - Blocks to include.
- **thread_ts** (string) - Optional - The thread timestamp.
- **reply_broadcast** (boolean) - Optional - Whether to broadcast the reply.
- **unfurl_links** (boolean) - Optional - Whether to unfurl links.
- **unfurl_media** (boolean) - Optional - Whether to unfurl media.
- **container_id** (string) - Optional - The container ID.
- **icon_emoji** (string) - Optional - Emoji to use as the icon.
- **icon_url** (string) - Optional - URL to use as the icon.
- **mrkdwn** (boolean) - Optional - Whether to use markdown.
- **link_names** (boolean) - Optional - Whether to link names.
- **username** (string) - Optional - The username to use.
- **parse** (string) - Optional - Parsing mode.
- **metadata** (object) - Optional - Metadata to include.
- **markdown_text** (string) - Optional - Markdown text.

### Response
#### Success Response (200)
- **ok** (boolean) - Indicates success.
- **message** (object) - The message object.

```

--------------------------------

### Recommended usage: chat_postMessage

Source: https://github.com/slackapi/python-slack-sdk/blob/main/docs/reference/index.html

Shows the recommended way to instantiate a WebClient with a token from the environment and send a message using the chat_postMessage method. Asserts the response is OK and the message text matches.

```python
    import os
    from slack_sdk import WebClient

    client = WebClient(token=os.environ['SLACK_API_TOKEN'])
    response = client.chat_postMessage(
        channel='#random',
        text="Hello world!")
    assert response["ok"]
    assert response["message"]["text"] == "Hello world!"
```

--------------------------------

### chat_postMessage

Source: https://github.com/slackapi/python-slack-sdk/blob/main/docs/reference/web/client.html

Sends a message to a Slack channel. This method posts a message to a public channel, private channel, or direct message conversation.

```APIDOC
## chat_postMessage

### Description
Sends a message to a Slack channel. This method posts a message to a public channel, private channel, or direct message conversation.

### Method
POST

### Endpoint
chat.postMessage

### Parameters
#### Request Body
- **channel** (string) - Required - Channel, private group, or IM channel to send message to. Can be an encoded ID, or a name.
- **text** (string) - Optional - The text of your message. See below for an explanation of formatting.
- **as_user** (boolean) - Optional - Pass true to post the message as the authed user, instead of as a bot.
- **attachments** (array) - Optional - A JSON-based array of structured attachments, presented as a URL-encoded string.
- **blocks** (array) - Optional - A JSON-based array of structured blocks, presented as a URL-encoded string.
- **thread_ts** (string) - Optional - Provide another message's ts value to make this message a reply.
- **reply_broadcast** (boolean) - Optional - Used in conjunction with thread_ts and indicates whether reply should be made visible to everyone in the channel or conversation.
- **unfurl_links** (boolean) - Optional - Pass false to disable unfurling of links.
- **unfurl_media** (boolean) - Optional - Pass false to disable unfurling of media content.
- **container_id** (string) - Optional - Container ID for the message.
- **icon_emoji** (string) - Optional - Emoji to use as the icon for this message.
- **icon_url** (string) - Optional - URL to an image to use as the icon for this message.
- **mrkdwn** (boolean) - Optional - Disable or enable markdown parsing.
- **link_names** (boolean) - Optional - Find and link channel names and usernames.
- **username** (string) - Optional - Set your bot's user name.
- **parse** (string) - Optional - Change how messages are treated.
- **metadata** (object) - Optional - JSON object with event_type and event_payload fields.
- **markdown_text** (string) - Optional - Markdown text for the message.

### Response
#### Success Response (200)
- **ok** (boolean) - Indicates success.
- **channel** (string) - Channel ID.
- **ts** (string) - Message timestamp.
- **message** (object) - Message object.

```

--------------------------------

### Async SocketModeClient with AsyncWebClient

Source: https://github.com/slackapi/python-slack-sdk/blob/main/docs/english/socket-mode.md

Complete example of using SocketModeClient with AsyncWebClient in an asyncio app. It initializes the client with app and bot tokens, adds a listener for events and interactions, and runs the main loop. Requires asyncio-compatible code and async listeners.

```python
import asyncio
import os
from slack_sdk.web.async_client import AsyncWebClient
from slack_sdk.socket_mode.aiohttp import SocketModeClient

# Use async method
async def main():
    from slack_sdk.socket_mode.response import SocketModeResponse
    from slack_sdk.socket_mode.request import SocketModeRequest

    # Initialize SocketModeClient with an app-level token + AsyncWebClient
    client = SocketModeClient(
        # This app-level token will be used only for establishing a connection
        app_token=os.environ.get("SLACK_APP_TOKEN"),  # xapp-A111-222-xyz
        # You will be using this AsyncWebClient for performing Web API calls in listeners
        web_client=AsyncWebClient(token=os.environ.get("SLACK_BOT_TOKEN"))  # xoxb-111-222-xyz
    )

    # Use async method
    async def process(client: SocketModeClient, req: SocketModeRequest):
        if req.type == "events_api":
            # Acknowledge the request anyway
            response = SocketModeResponse(envelope_id=req.envelope_id)
            # Don't forget having await for method calls
            await client.send_socket_mode_response(response)

            # Add a reaction to the message if it's a new message
            if req.payload["event"]["type"] == "message" \
                and req.payload["event"].get("subtype") is None:
                await client.web_client.reactions_add(
                    name="eyes",
                    channel=req.payload["event"]["channel"],
                    timestamp=req.payload["event"]["ts"],
                )
        if req.type == "interactive" \
            and req.payload.get("type") == "shortcut":
            if req.payload["callback_id"] == "hello-shortcut":
                # Acknowledge the request
                response = SocketModeResponse(envelope_id=req.envelope_id)
                await client.send_socket_mode_response(response)
                # Open a welcome modal
                await client.web_client.views_open(
                    trigger_id=req.payload["trigger_id"],
                    view={
                        "type": "modal",
                        "callback_id": "hello-modal",
                        "title": {
                            "type": "plain_text",
                            "text": "Greetings!"
                        },
                        "submit": {
                            "type": "plain_text",
                            "text": "Good Bye"
                        },
                        "blocks": [
                            {
                                "type": "section",
                                "text": {
                                    "type": "mrkdwn",
                                    "text": "Hello!"
                                }
                            }
                        ]
                    }
                )

        if req.type == "interactive" \
            and req.payload.get("type") == "view_submission":
            if req.payload["view"]["callback_id"] == "hello-modal":
                # Acknowledge the request and close the modal
                response = SocketModeResponse(envelope_id=req.envelope_id)
                await client.send_socket_mode_response(response)

    # Add a new listener to receive messages from Slack
    # You can add more listeners like this
    client.socket_mode_request_listeners.append(process)
    # Establish a WebSocket connection to the Socket Mode servers
    await client.connect()
    # Just not to stop this process
    await asyncio.sleep(float("inf"))

# You can go with other way to run it. This is just for easiness to try it out.
asyncio.run(main())
```
