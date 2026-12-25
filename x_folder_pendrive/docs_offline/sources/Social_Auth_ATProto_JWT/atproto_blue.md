# Reference: atproto_blue
> Source: https://atproto.blue/ | Category: Social_Auth_ATProto_JWT

AT Protocol SDK for Python: Bluesky API client, feeds, bots, servers

 Skip to content

    Markdown    ChatGPT    Claude

# The AT Protocol SDK for Python

Build bots, feeds, labelers, servers and apps for Bluesky and the rest of the Atmosphere.

Clients for every method of the protocol, OAuth, real-time streams, and servers for your own lexicons. Typed, documented, sync and async.

```
pip install atproto

```

   Sync

```
from atproto import Client, client_utils

client = Client()
profile = client.login('my-handle', 'my-password')
print('Welcome,', profile.display_name)

text = client_utils.TextBuilder().text('Hello World from ').link('Python SDK', 'https://atproto.blue')
post = client.send_post(text)
client.like(post.uri, post.cid)

```

     Async

```
import asyncio

from atproto import AsyncClient, client_utils

async def main():
    client = AsyncClient()
    profile = await client.login('my-handle', 'my-password')
    print('Welcome,', profile.display_name)

    text = client_utils.TextBuilder().text('Hello World from ').link('Python SDK', 'https://atproto.blue')
    post = await client.send_post(text)
    await client.like(post.uri, post.cid)

asyncio.run(main())

```

     Stream

```
from atproto import JetstreamClient, models

client = JetstreamClient(params={'collections': [models.ids.AppBskyFeedPost], 'kinds': ['commit']})

def on_message(event):
    if isinstance(event, models.NetworkBskyJetstreamSubscribeEvents.Commit) and event.operation == 'create':
        print(event.did, event.record.text)

client.start(on_message)

```

     Server

```
from atproto import models
from atproto_server import Context, XrpcServer

server = XrpcServer()

@server.query(models.ComAtprotoIdentityResolveHandle)
def resolve_handle(
    params: models.ComAtprotoIdentityResolveHandle.ServerParams, ctx: Context
) -> models.ComAtprotoIdentityResolveHandle.Response:
    return models.ComAtprotoIdentityResolveHandle.Response(did='did:plc:abc')

```

Log in with an app password, not with the password of your account. See Authentication.

Warning

Until version 1.0.0, a new release can break compatibility. Pin the version you use.

## What you can build

  Bots

Posts with rich text, images and video, replies, likes, notifications and direct messages.  Posting

  Custom feeds

A feed generator from start to end: collect posts, serve the feed, and publish it.  Building a feed generator

  Apps with OAuth

Log users in without their password, from a command line tool or a website.  OAuth

  Indexers

Your own database in step with the network, from the Firehose, Jetstream or Tap.  Building an indexer

  Labelers

Sign and serve labels, stream them, and receive reports.  Building a labeler

  Servers

Any lexicon, on its own or inside of Flask, Django, FastAPI and other frameworks.  Building a server

## Where to start

  Quickstart

Install it, log in, send a post, read a timeline. Five minutes.  Quickstart

  Guides

Posting, reading, streaming, identity and errors, organised by what you are trying to do.  Guides

  Examples

Every runnable example in the repository, ready to copy.  Examples

  Model reference

Every lexicon as a Pydantic model, browsable by NSID.  Lexicons

  Custom lexicons

Typed models and a client from lexicons of your own. No fork required.  Custom lexicons

  For AI agents

`llms.txt`, a Markdown copy of every page, and instructions for your project.  For AI agents

  Atmosphere lexicons

Building on Teal.fm, Tangled, Leaflet or another service? `pip install atproto-lexicons` adds typed models and client methods for third-party lexicons, rebuilt daily from what each service publishes. Search the catalog at lex.atproto.blue.  https://lex.atproto.blue

## Documentation of the protocol

This site documents the Python SDK. For the protocol itself, go to the source:
-

atproto.com: the guides and specifications of the protocol
-

bsky.network/docs: the Bluesky API, rate limits, and the network services
-

Glossary: the canonical definitions

Concepts is a short bridge between that vocabulary and the names in this SDK.

## Getting help

-

Start a discussion to ask a question
-

Open an issue to report a bug or request a feature

🚀 Getting started
- Installation
- Verify it
- What you actually installed
- Pinning
- Optional extras
- Next
- Quickstart
- Create a client
- Log in
- Send a post
- Like what you just posted
- Read a timeline
- All together
- What you just used, and what is underneath it
- Where to go next

📚 Guides
- Guides
- Start here
- Doing things on Bluesky
- Working with the protocol
- Streaming the network
- Configuration and operations
- Building something bigger
- For AI agents
- A Markdown copy of every page
- Instructions for your project

💡 Examples
- Examples

🛠 CLI & code generation
- The atp CLI
- Invoking it
- Ruff is required
- atp new
- atp indexer run
- atp gen
- atp lex
- Generating without the CLI

🎛 Clients
- Client (API)
- Submodules
- Clients
- Namespace
- Utils

📖 Models
- Lexicons
- Core

📡 Firehose & Jetstream
- Firehose (data streaming)
- `AsyncFirehoseSubscribeLabelsClient`
- `AsyncFirehoseSubscribeReposClient`
- `FirehoseSubscribeLabelsClient`
- `FirehoseSubscribeReposClient`
- `parse_subscribe_labels_message()`
- `parse_subscribe_repos_message()`
- Submodules
- Jetstream (data streaming)
- `AsyncJetstreamClient`
- `JetstreamClient`
- `parse_subscribe_events_message()`
- Submodules
- Subscription
- `AsyncSubscriptionClient`
- `AsyncWebsocketClient`
- `ErrorFrame`
- `ErrorFrameBody`
- `ErrorFrameHeader`
- `Frame`
- `FrameDecodingError`
- `FrameType`
- `MessageFrame`
- `MessageFrameHeader`
- `SubscriptionClient`
- `SubscriptionError`
- `WebsocketClient`
- `WebsocketClientBase`
- `build_websocket_uri()`
- `parse_frame()`
- `parse_frame_header()`
- Submodules

🧩 Servers & indexers
- Server
- Submodules
- Indexer
- Indexers
- Sources
- Events
- Testing
- Servers
- Accounts
- PDS in memory
- Fixtures for pytest

🧱 Advanced
- Core
- What lives here
- Exceptions
- Submodules
- Identity (DID and Handle resolvers)
- Submodules
- OAuth
- `AsyncOAuthClient`
- `AsyncOAuthResolver`
- `AsyncOAuthSession`
- `AuthMethod`
- `AuthServerMetadata`
- `LoopbackCallbackServer`
- `OAuthCallbackResult`
- `OAuthClient`
- `OAuthResolver`
- `OAuthSession`
- `OAuthSessionData`
- `OAuthStateData`
- `ResolvedIdentity`
- `ResolvedServer`
- `TokenInfo`
- `TokenSet`
- `build_loopback_client_id()`
- Submodules
- Spaces
- `AsyncSpaceClient`
- `AsyncSpaceManager`
- `AsyncSpaceReader`
- `RecordChange`
- `RepoChanges`
- `RepoHead`
- `RepoRecord`
- `RepoSnapshot`
- `SpaceClient`
- `SpaceCredential`
- `SpaceManager`
- `SpaceReader`
- `SpaceRecord`
- `SpaceType`
- Submodules
- Crypto
- Verifying a signature
- did:key and multikeys
- Supported algorithms
- Signing and JWKs
- Set hash and key agreement
- Submodules
- Repository
- Write
- Verify
- Structure
- Submodules
- Lexicon
- Parsing
- Checking data
- What consumes it
- Submodules
- Exceptions
- Core
- Client
- Subscription
- Firehose
- Jetstream
- OAuth
- Spaces
- Identity
- Crypto
- Server
- Lexicon
- Repository
- Indexer

  Installation
