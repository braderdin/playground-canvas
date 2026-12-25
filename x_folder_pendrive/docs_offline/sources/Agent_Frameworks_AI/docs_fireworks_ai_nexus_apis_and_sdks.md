# Reference: docs_fireworks_ai_nexus_apis_and_sdks
> Source: https://docs.fireworks.ai/nexus/apis-and-sdks.md | Category: Agent_Frameworks_AI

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

# APIs and SDKs

> Call Fireworks from custom agents, background runners, services, HTTP APIs, and SDKs

The same model ID works on every supported API.

## Compatible APIs

Choose the endpoint your SDK or client already uses:

| API | Base URL to configure | Full endpoint | Typical clients |
| - | - | - | - |
| Anthropic Messages | `https://api.fireworks.ai/inference` | `https://api.fireworks.ai/inference/v1/messages` | Anthropic SDK, Claude Code |
| OpenAI Chat Completions | `https://api.fireworks.ai/inference/v1` | `https://api.fireworks.ai/inference/v1/chat/completions` | OpenAI SDK, Fireworks SDK, most gateways and harnesses |
| OpenAI Responses | `https://api.fireworks.ai/inference/v1` | `https://api.fireworks.ai/inference/v1/responses` | OpenAI SDK, Codex |

Anthropic-style clients add `/v1/messages` to the base URL themselves, so their base URL ends at `/inference`.

For client setup, see [OpenAI compatibility](https://docs.fireworks.ai/tools-sdks/openai-compatibility.md), [Anthropic compatibility](https://docs.fireworks.ai/tools-sdks/anthropic-compatibility.md), or the [Responses API](https://docs.fireworks.ai/guides/response-api.md).

## Call the API

Send your Fireworks key and any model ID:

```bash wrap theme={null}
curl https://api.fireworks.ai/inference/v1/chat/completions \
  -H "Authorization: Bearer $FIREWORKS_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "glm-latest",
    "messages": [{"role": "user", "content": "Say pong in one word."}]
  }'
```

`auto` works the same way on all three APIs. For Nexus Auto examples in cURL and the OpenAI, Anthropic, and Fireworks SDKs, see [Nexus Auto](https://docs.fireworks.ai/nexus/auto.md#api-and-sdk).

For a Nexus Auto request, the response `model` field [names the model that served the turn](https://docs.fireworks.ai/nexus/auto.md#check-which-model-served-a-turn), such as `glm-5p3` or `claude-opus-5-5`, not `auto`.

The linked Nexus Auto examples cover Chat Completions, Responses, and Messages, with provider-key headers.

## Credentials

| Credential | How to provide it | When |
| - | - | - |
| Fireworks API key (`fw_...`) | `Authorization` bearer token or `X-Fireworks-Api-Key` header | Every request; bills open-model traffic to your Fireworks account |
| Anthropic | Connect an Anthropic [Provider Key](https://docs.fireworks.ai/nexus/provider-keys.md) if enabled, or send `x-anthropic-api-key` | You want `auto` to be able to use Anthropic models |
| OpenAI | Connect an OpenAI [Provider Key](https://docs.fireworks.ai/nexus/provider-keys.md) if enabled, or send `x-openai-api-key` | You want `auto` to be able to use OpenAI models |
| Amazon Bedrock | [Amazon Bedrock](https://docs.fireworks.ai/nexus/provider-keys/bedrock.md) Provider Key | You want `auto` to use a model you mapped there. Usage bills to your AWS account. |

In every SDK, `api_key` is the Fireworks key. Pass provider keys as extra headers, as shown in [Nexus Auto](https://docs.fireworks.ai/nexus/auto.md#api-and-sdk).

* An Anthropic or OpenAI key in a request header applies only to that request. A key connected through Provider Keys is available at the account level, so clients and gateways do not need to send it with every call.
* With both credentials, `auto` [can use Anthropic and OpenAI models](https://docs.fireworks.ai/nexus/auto.md#which-models-auto-can-use) and decides per turn. You can combine an account-level key for one provider with a request header for the other.
* Fireworks also accepts Anthropic credentials in `x-api-key` or `Authorization: Bearer`. One `Authorization` header cannot carry both the Fireworks and Anthropic keys. If it carries the Anthropic key, send the Fireworks key in `X-Fireworks-Api-Key`. Prefer `x-anthropic-api-key` for new integrations.

## Limitations

* With [Inference and Dedicated Training Location](https://docs.fireworks.ai/accounts/inference-and-dedicated-training-location.md) set to US, send requests to `us.api.fireworks.ai`. Send `auto`, which is mapped to a US twin for you, or name a [US-only model ID](https://docs.fireworks.ai/serverless/us-only-serverless.md#available-models) such as `glm-5p3-us`. Other Fireworks model IDs are rejected. Anthropic, OpenAI, and Amazon Bedrock calls follow the region you configured with that provider, not this setting. US is the only region Nexus supports; other regions must pin a model served in that region.
* Without an [Anthropic or OpenAI credential](https://docs.fireworks.ai/nexus/auto.md#provide-anthropic-and-openai-credentials), `auto` uses Fireworks open models.

## Troubleshooting

* **`401`:** the Fireworks key is missing or invalid. Send a valid `fw_...` key with `Authorization: Bearer` or `X-Fireworks-Api-Key`.
* **`404` `Model id not found`:** the model ID is unknown, or the account can't use this router. Check the model ID and your account's access.
* **`400` `no_credential`:** the closed model you named has no provider key. Connect [Provider Keys](https://docs.fireworks.ai/nexus/provider-keys.md) where available. For Anthropic or OpenAI, you can instead send the provider header.

| Response | Cause | Fix |
| - | - | - |
| Request rejected by the location setting | The account's region isn't US, or the request didn't use the region's endpoint | Use `us.api.fireworks.ai` for US. For other regions, pin a model served in that region |
| `403` `region_unavailable` | Nexus can't serve the model you named within the account's residency region, such as a Bedrock model whose route is outside the US | Send `auto`, or move the Bedrock route to a `us-*` endpoint |
| `400` `invalid_request` mentioning `inference_geo` | The request's own `inference_geo: "us"` rules out the model you named | Remove `inference_geo`, set it to `"global"`, or choose a model with US serving |
| Upstream provider authentication failure | The provider credential is wrong, revoked, or lacks permission | Check the Anthropic, OpenAI, or Amazon Bedrock credential and its permissions. The status and message come from that provider |

## See also

* [Nexus Auto](https://docs.fireworks.ai/nexus/auto.md)
* [Signals API](https://docs.fireworks.ai/nexus/signals.md): send feedback about Nexus sessions
* [Provider Keys](https://docs.fireworks.ai/nexus/provider-keys.md)
* [Effort](https://docs.fireworks.ai/nexus/orchestration-preferences.md)
* [Routers](https://docs.fireworks.ai/deployments/routers.md) load-balance traffic across your own Fireworks deployments. They are separate from `auto`, the Nexus Auto model ID.
