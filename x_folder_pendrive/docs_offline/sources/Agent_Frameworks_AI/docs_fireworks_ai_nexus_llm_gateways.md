# Reference: docs_fireworks_ai_nexus_llm_gateways
> Source: https://docs.fireworks.ai/nexus/llm-gateways.md | Category: Agent_Frameworks_AI

---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://docs.fireworks.ai/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.fireworks.ai/llms.txt
> Use this file to discover all available pages before exploring further.

# LLM Gateways

> Connect Fireworks to LiteLLM, Portkey, Vercel AI Gateway, Helicone, Keywords AI, AISIX, Requesty, OpenRouter, or Cloudflare AI Gateway

Gateways integrate with Fireworks in two ways. Some connect to your Fireworks account and preserve Fireworks model IDs. Others expose selected Fireworks models through a gateway-managed catalog.

## Check whether your gateway can use Nexus Auto

To call `auto`, your gateway must:

1. Connect to your Fireworks account.
2. Send the `auto` model ID unchanged.
3. Send your Fireworks API key.
4. Provide an Anthropic or OpenAI credential if you want one of those models.

A gateway-managed catalog can use Nexus Auto only when that catalog lists `auto`. Fireworks serving some of the catalog's models does not make `auto` available.

## Connect your Fireworks account

These gateways connect to your Fireworks account and keep Fireworks model IDs: [LiteLLM](https://docs.litellm.ai/docs/providers/fireworks_ai), [Portkey](https://docs.portkey.ai/docs/integrations/llms/fireworks), [Keywords AI](https://keywordsai.mintlify.app/integration/providers/fireworks), [AISIX / API7](https://docs.api7.ai/ai-gateway/providers/fireworks-ai), [Helicone](https://docs.helicone.ai/getting-started/integration-method/fireworks), and [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/configuration/custom-providers/).

| Gateway | Fireworks integration | Model naming |
| - | - | - |
| LiteLLM | Native `fireworks_ai` provider | Add `fireworks_ai/` before the full Fireworks path, such as `fireworks_ai/accounts/fireworks/routers/auto` |
| Portkey | Native Fireworks provider with bring your own key (BYOK) | Use the configured provider name, such as `@fireworks-ai/...` |
| Keywords AI | Native Fireworks provider with BYOK | Use Fireworks models through stored or per-request credentials |
| AISIX / API7 | Native `fireworks-ai` provider with OpenAI adapter | Map a gateway alias to a Fireworks model ID |
| Helicone | Fireworks proxy and provider integration | Direct proxy calls preserve Fireworks model IDs |
| Cloudflare AI Gateway | Custom provider, not a native Fireworks provider | Configure the Fireworks inference base URL and a `custom-` provider slug |

## Use a gateway-managed model catalog

[Vercel AI Gateway](https://vercel.com/docs/ai-gateway/models-and-providers/provider-options), [OpenRouter](https://openrouter.ai/provider/fireworks), [Requesty](https://docs.requesty.ai/integrations/opencode), and [Helicone AI Gateway](https://docs.helicone.ai/gateway/overview) expose their own model catalogs. Fireworks may serve a request, but you can call only the models the gateway lists.

| Gateway | Fireworks support |
| - | - |
| Vercel AI Gateway | Native provider slug `fireworks`, including bring your own key for catalog models |
| OpenRouter | Fireworks is an upstream provider for selected OpenRouter models |
| Requesty | Fireworks-prefixed catalog models; newer models may need custom provider configuration |
| Helicone AI Gateway | Fireworks appears in the unified gateway model registry |

## LiteLLM Proxy

Use LiteLLM as a shared gateway for Fireworks serverless models, Nexus Auto, and deployments. Developers call one OpenAI-compatible **chat completions** API, and LiteLLM manages the Fireworks connection and client access.

Closed-model credentials can come from Provider Keys (when enabled for the account), the LiteLLM config, or forwarded client headers. See [Provide closed-model credentials](#provide-closed-model-credentials).

**1. Install LiteLLM Proxy**

You need a [Nexus API key](https://nexus.fireworks.ai/settings/api-keys) (`fw_...`).

```bash wrap theme={null}
pip install "litellm[proxy]"
```

**2. Configure a Fireworks model**

Add each model to `config.yaml`. Keep `model_name` short, and use `fireworks_ai/` plus the full Fireworks path in `litellm_params.model`:

```yaml config.yaml theme={null}
model_list:
  - model_name: glm-latest
    litellm_params:
      model: fireworks_ai/accounts/fireworks/routers/glm-latest
      api_key: os.environ/FIREWORKS_API_KEY
      api_base: https://api.fireworks.ai/inference/v1
```

A short router ID such as `fireworks_ai/auto` returns `404 Model not found`. Use the full path.

Use LiteLLM v1.108.30 (LTS), v1.113.2 (stable), or later. Older versions such as v1.101.4 reject `tool_choice` for `fireworks_ai` with `UnsupportedParamsError`, which breaks tool calls from Codex and other Chat Completions clients. If you can't upgrade yet, add `allowed_openai_params` to each Fireworks model:

```yaml config.yaml theme={null}
model_list:
  - model_name: auto
    litellm_params:
      model: fireworks_ai/accounts/fireworks/routers/auto
      api_key: os.environ/FIREWORKS_API_KEY
      api_base: https://api.fireworks.ai/inference/v1
      allowed_openai_params: ["tool_choice"]
```

| Model | `litellm_params.model` |
| - | - |
| `auto` and `-latest` aliases, such as `glm-latest` | `fireworks_ai/accounts/fireworks/routers/<id>` |
| Pinned models, such as `glm-5p3` | `fireworks_ai/accounts/fireworks/models/<id>` |

Recent LiteLLM versions expand a short ID to `accounts/fireworks/models/<id>`, which is why a short router ID fails. The full path works on every version. See the [LiteLLM Fireworks AI provider docs](https://docs.litellm.ai/docs/providers/fireworks_ai) for dedicated deployments and other options.

**3. Start the proxy**

```bash wrap theme={null}
litellm --config config.yaml
```

**4. Call a model**

If [LiteLLM virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys) are configured, clients authenticate with a virtual key:

```bash wrap theme={null}
curl http://localhost:4000/chat/completions \
  -H "Authorization: Bearer $LITELLM_VIRTUAL_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "glm-latest",
    "messages": [{"role": "user", "content": "Say pong in one word."}]
  }'
```

API key layout:

| Key | Who holds it | Used for |
| - | - | - |
| Fireworks API key (`fw_...`) | LiteLLM server (env or secret store) | Upstream Fireworks inference |
| LiteLLM virtual key (if configured) | Each developer or service | Proxy authentication and spend tracking |

## Use Nexus Auto through a gateway

The gateway sends the `auto` model ID and your Fireworks API key to Fireworks. Nexus CLI is not required. For LiteLLM entries, the Portkey model format, and a test request, see [Nexus Auto](https://docs.fireworks.ai/nexus/auto.md#llm-gateway).

For supported models, see [Nexus Auto](https://docs.fireworks.ai/nexus/auto.md#supported-models).

### Provide closed-model credentials

`auto` [chooses from the models your credentials allow](https://docs.fireworks.ai/nexus/auto.md#which-models-auto-can-use):

* With an Anthropic credential, it can also use Anthropic models.
* With an OpenAI credential, it can also use OpenAI models.
* With neither, every turn uses Fireworks open models.

An [Amazon Bedrock](https://docs.fireworks.ai/nexus/provider-keys/bedrock.md) Provider Key covers a closed model you mapped there.

Provider keys can be stored once in the gateway or connected as Provider Keys, so clients and harnesses don't have to send them:

| Setup | Where the provider key lives | Clients send |
| - | - | - |
| **Provider Keys** | Your Fireworks account | Only their gateway key |
| **Keys in the gateway config** | The gateway's config or secret store | Only their gateway key |
| **Keys from each client** | Each client or harness | Their gateway key and a provider-key header |

> [tab] Provider Keys
>
> An account admin connects the required [Provider Keys](https://docs.fireworks.ai/nexus/provider-keys.md)
> once from [Settings](https://nexus.fireworks.ai/settings/provider-keys). The
> gateway stores only the Fireworks key. No provider credential passes
> through the gateway.
>
> Every Nexus plan includes Provider Keys. You can also use your own key: save it with `nexus auto`, or send it as a request header.
>
> ```bash wrap theme={null}
> curl http://localhost:4000/chat/completions \
>   -H "Authorization: Bearer $LITELLM_VIRTUAL_KEY" \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "auto",
>     "messages": [{"role": "user", "content": "Say pong in one word."}]
>   }'
> ```

> [tab] Keys in the gateway config
>
> Use this option when Provider Keys isn't turned on for your account. The
> gateway adds the provider-key headers to every request for Nexus Auto, so
> clients and harnesses send only their gateway key.
>
> In LiteLLM, add `extra_headers` to the `auto` entry. `os.environ/` reads
> the key from the proxy's environment:
>
> ```yaml config.yaml theme={null}
> model_list:
>   - model_name: auto
>     litellm_params:
>       model: fireworks_ai/accounts/fireworks/routers/auto
>       api_key: os.environ/FIREWORKS_API_KEY
>       api_base: https://api.fireworks.ai/inference/v1
>       extra_headers:
>         x-anthropic-api-key: os.environ/ANTHROPIC_API_KEY
> ```
>
> To give Nexus Auto an OpenAI key too, add
> `x-openai-api-key: os.environ/OPENAI_API_KEY` under `extra_headers`.
>
> For Portkey and other gateways, set the same headers as custom headers on the
> Fireworks provider or integration.

> [tab] Keys from each client
>
> Use this option when each team or user should call closed models with
> their own provider key. The client sends `x-anthropic-api-key`,
> `x-openai-api-key`, or both to the gateway.
>
> LiteLLM does not forward client headers by default. Enable
> [header forwarding](https://docs.litellm.ai/docs/proxy/forward_client_headers)
> in `config.yaml`:
>
> ```yaml theme={null}
> general_settings:
>   forward_client_headers_to_llm_api: true
> ```
>
> ```bash wrap theme={null}
> curl http://localhost:4000/chat/completions \
>   -H "Authorization: Bearer $LITELLM_VIRTUAL_KEY" \
>   -H "Content-Type: application/json" \
>   -H "x-anthropic-api-key: $ANTHROPIC_API_KEY" \
>   -d '{
>     "model": "auto",
>     "messages": [{"role": "user", "content": "Say pong in one word."}]
>   }'
> ```

A provider-key header sent with a request takes precedence over a Provider Key connected to the account.

> [!WARNING]
>
> Gateways often log request headers. If provider keys travel as headers,
> check that the gateway redacts them in its logs. This applies whether the
> gateway adds the headers or clients send them. Provider Keys keeps provider
> credentials out of the gateway entirely.

## Track served models and end users

When a gateway sits in front of Nexus Auto, it typically holds one shared Fireworks API key for every developer and rewrites each response's `model` field to its own alias (such as `auto`). Fireworks supports response and request headers so you can track both without a custom gateway script.

### Served model and cost

Every successful routed response, streaming and non-streaming, includes the `x-firerouter-served-model` response header naming the model that served the turn, alongside `x-firerouter-trace-id`. The header is omitted on HTTP error responses.

* **LiteLLM spend logs:** LiteLLM v1.108.30 (LTS), v1.113.2 (stable), v1.114.0-rc.2, and later record the served model and cost for each FireRouter turn with no callback or config change:
  * `model` in SpendLogs is the served model, such as `glm-5p3-flash`. `model_group` keeps your alias, such as `auto`.
  * Spend is the `usage.cost` Fireworks reports for the turn. LiteLLM doesn't apply `cost_discount_config` or `cost_margin_config` on top.
  * A budget set on the router model, such as `auto`, still applies to its calls.
  * Text completions (`/v1/completions`) and Prometheus spend metrics still show the router name.
* **LiteLLM response headers:** LiteLLM rewrites the JSON body's `model` field to your configured `model_name`, but forwards upstream response headers with an `llm_provider-` prefix. Read **`llm_provider-x-firerouter-served-model`** (and **`llm_provider-x-firerouter-trace-id`**) from HTTP response headers, LiteLLM logs, or your observability sink.
* **Other gateways:** Read **`x-firerouter-served-model`** directly from the upstream response headers.
* **Turn cost estimate:** Read `usage.cost` (and `usage.cost_details`) from the response body or final stream event.

To verify routing directly without a gateway, see [Check which model served a turn](https://docs.fireworks.ai/nexus/auto.md#check-which-model-served-a-turn). For direct API calls, see [APIs and SDKs](https://docs.fireworks.ai/nexus/apis-and-sdks.md#credentials).

### Per-user attribution behind a shared key

Pass an end-user header from your gateway so Fireworks can attribute routed requests to individual developers behind a shared Fireworks API key.

> [tab] LiteLLM Proxy
>
> Enable LiteLLM's built-in user headers in `config.yaml`. No custom callback is required:
>
> ```yaml config.yaml theme={null}
> litellm_settings:
>   # Sends the developer's LiteLLM virtual-key identity upstream
>   # (x-litellm-user_api_key_user_id, _team_id, and _alias).
>   add_user_information_to_llm_headers: true
>   # Required so LiteLLM attaches the headers above; scoped to your Nexus Auto model group.
>   model_group_settings:
>     forward_client_headers_to_llm_api:
>       - auto
> ```
>
> If your LiteLLM version does not support `model_group_settings.forward_client_headers_to_llm_api`, set `general_settings.forward_client_headers_to_llm_api: true` instead.
>
> Fireworks reads `x-litellm-user_api_key_user_id` (and `x-litellm-user_api_key_team_id`), falling back to `x-litellm-user_api_key_alias` when a virtual key has no LiteLLM user.
>
> > [!WARNING]
> >
> > Give each developer their own [virtual key](https://docs.litellm.ai/docs/proxy/virtual_keys), or a LiteLLM user on their key. Requests made with the LiteLLM master key send `x-litellm-user_api_key_user_id: default_user_id`, so every developer on it shows up as one user.

> [tab] Bifrost, Portkey, and other gateways
>
> Send the gateway-neutral headers on upstream requests to Fireworks:
>
> | Header | Description |
> | - | - |
> | `x-fireworks-end-user-id` | Opaque identifier for the developer or end user |
> | `x-fireworks-end-user-team-id` | Optional team identifier (recorded only alongside `x-fireworks-end-user-id`) |
>
> For gateways that use a custom-header forwarding prefix (such as Bifrost's `x-bf-eh-`), pass `x-bf-eh-x-fireworks-end-user-id` (and optional `x-bf-eh-x-fireworks-end-user-team-id`) or configure them as provider extra headers.
>
> If your gateway forwards arbitrary client headers, strip incoming `x-litellm-*` and `x-fireworks-end-user-*` headers (both hyphen and underscore spellings) before setting your own.

> [!NOTE]
>
> Use an opaque, non-PII identifier (such as an internal user ID or virtual-key alias rather than an email address). Values over 256 characters or containing control characters are ignored.

Fireworks records the end-user ID with each routed request.

### Session headers

Send a stable session ID on every turn of a conversation so Fireworks can group the turns into one session. Fireworks reads `x-fireworks-session-id`, `session-id`, or `x-session-affinity`. Claude Code's `x-claude-code-session-id` also works.

* **LiteLLM:** with client-header forwarding enabled (see [Per-user attribution behind a shared key](#per-user-attribution-behind-a-shared-key)), LiteLLM forwards `x-fireworks-session-id` and `x-claude-code-session-id`. It forwards a bare `session-id` header only from Codex.
* **OpenCode:** sends `x-session-affinity` by default.
* **Pi:** sends `x-session-affinity` only when the model config sets `compat.sendSessionAffinityHeaders: true`.
* **Other clients:** if a client sends only its own session header, have the gateway copy it to `x-fireworks-session-id`.

## Verify your gateway

Before you roll a gateway out to developers, run these checks through it on each API your clients use: `/v1/messages` (Claude Code), `/responses` (Codex), and `/chat/completions` (OpenCode, Pi, and other clients).

| Check | Pass |
| - | - |
| Routing | A request for `auto` returns 200 and is served by a Fireworks model |
| Served model | The response has `x-firerouter-served-model` (`llm_provider-x-firerouter-served-model` through LiteLLM) |
| Closed models | With [Provider Keys](https://docs.fireworks.ai/nexus/provider-keys.md) or forwarded provider keys, a hard prompt can route to Claude or GPT |
| Streaming | Streamed chunks arrive spread over time, not in one burst at the end. A gateway that buffers responses makes coding agents look frozen |
| Tool calls | A request with `tools` and `tool_choice: "auto"` returns a tool call |
| Large requests | A request over 1 MB succeeds. Proxies with a default body limit, such as nginx (`client_max_body_size 1m`), return `413` |
| Errors | An invalid model or key returns the Fireworks error status and message, not a gateway-generated error |
| Session and end user | The gateway passes the [session headers](#session-headers) and [end-user headers](#per-user-attribution-behind-a-shared-key) through unchanged |

For example, to check routing, the served model, and streaming through LiteLLM:

```bash wrap theme={null}
curl -sN -D - http://localhost:4000/chat/completions \
  -H "Authorization: Bearer $LITELLM_VIRTUAL_KEY" \
  -H "Content-Type: application/json" \
  -H "x-fireworks-session-id: gateway-check-1" \
  -d '{"model": "auto", "stream": true, "messages": [{"role": "user", "content": "Count from 1 to 50."}]}'
```

The headers should include `llm_provider-x-firerouter-served-model`, and the `data:` lines should print as they arrive.
