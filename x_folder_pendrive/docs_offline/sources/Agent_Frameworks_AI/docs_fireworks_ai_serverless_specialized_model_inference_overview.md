# Reference: docs_fireworks_ai_serverless_specialized_model_inference_overview
> Source: https://docs.fireworks.ai/serverless/specialized-model-inference/overview.md | Category: Agent_Frameworks_AI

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

# Specialized Model Inference on Serverless

> Serve your LoRA adapters on shared serverless GPUs, pay per token, and go from a dataset to a live adapter in three steps.

## How it works

Specialized Model Inference runs your LoRA adapters on Fireworks' shared serverless pool. You don't create or pay for a deployment. You load an adapter, call it like any serverless model, and pay per token at the base model's price.

```mermaid theme={null}
flowchart LR
  T["Train or import a LoRA adapter<br/>Use the Fireworks Training API"]
  L["Load<br/>About 1 min<br/>Wait until loaded before making a request"]
  F["First request<br/>Up to 10 s to first token<br/>Usage keeps the LoRA in cache"]
  S["Subsequent requests<br/>Approximately base-model latency"]
  T --> L --> F --> S
```

## Supported models and limits

Adapters must be trained on a supported base model:

| Base model | Model ID | Max LoRA rank | Max adapters loaded at a time |
| - | - | - | - |
| DeepSeek V4.1 Flash 1017 | `accounts/fireworks/models/deepseek-v4p1-flash-1017` | 64 | 3 |
| DeepSeek V4.1 Flash 1214 | `accounts/fireworks/models/deepseek-v4p1-flash-1214` | 64 | 3 |
| GLM 5.3 Flash | `accounts/fireworks/models/glm-5p3-flash` | 64 | 3 |
| Inkling 2 Small | `accounts/fireworks/models/inkling-2-small` | 64 | 3 |
| Kimi K3 | `accounts/fireworks/models/kimi-k3` | 64 | 3 |
| Muse Glimmer 30B | `accounts/fireworks/models/muse-glimmer-30b` | 64 | 3 |
| Qwen 3.8 27B | `accounts/fireworks/models/qwen3p8-27b` | 64 | 3 |

You can load any compatible adapter, whether you trained it on Fireworks or elsewhere and [imported it](#step-1-train-a-lora-adapter-on-a-supported-model).

We plan to support more base models over time. Adapters trained on any other base model can't be loaded onto serverless - please use a [dedicated deployment](https://docs.fireworks.ai/fine-tuning/deploying-loras.md).

Each account can load up to 3 LoRA adapters per base model at a time. The limit applies to each base model separately, so you can have 3 loaded on each supported base model at once. Loading a fourth on the same base model returns `ResourceExhausted`. Unload an adapter to free up a slot. If you need more slots, contact [support@fireworks.ai](mailto:support@fireworks.ai) or your account team.

## Get started

Go from a dataset to a live adapter in three steps. You need firectl 1.8.15 or later.

> [accordion] Setup: install firectl, sign in and set your variables
>
> **1. Install or upgrade firectl**
>
> ```bash theme={null}
> firectl upgrade
> firectl version
> ```
>
> **2. Sign in**
>
> ```bash theme={null}
> firectl signin
> ```
>
> firectl acts on the account you sign in to. If you belong to more than one account, pass `-a <ACCOUNT_ID>` on each command, or check which account is active before loading anything.
>
> **3. Set your variables**
>
> Fill these in once. Every command below reads them.
>
> ```bash theme={null}
> export FIREWORKS_API_KEY="fw_..."        # an API key from the account that owns the adapter
> export ACCOUNT_ID="your-account-id"      # the account that owns the adapter
> ```
>
> The examples name the adapter `my-lora` and train it on GLM 5.3 Flash (`accounts/fireworks/models/glm-5p3-flash`). Replace `my-lora` with your adapter's ID wherever it appears.

### Step 1. Train a LoRA adapter on a supported model

Skip this step if you already have an adapter in the `READY` state on a [supported base model](#supported-models-and-limits).

> [tab] Serverless Training API
>
> Train on Fireworks' shared serverless trainer pool with the [Serverless Training API](https://docs.fireworks.ai/fine-tuning/training-api/serverless.md). You pay per token and don't provision a trainer.
>
> **1. Install the cookbook**
>
> ```bash theme={null}
> git clone https://github.com/fw-ai-external/cookbook
> pip install -e ./cookbook/training
> cd cookbook
> ```
>
> **2. Run serverless SFT**
>
> Save this as `train_my_lora.py` in the `cookbook` folder. To try it first, `dataset` points at the cookbook's support ticket sample (72 rows, about 25,000 training tokens over 3 epochs). To train on your own data, point it at a chat-format JSONL file. `serverless=True` runs the job on the serverless trainer pool. `lora_rank` must be 64 or lower. When training finishes, `output_model_id` saves the adapter to your account as `my-lora`.
>
> ```python theme={null}
> from training.recipes import sft_loop
>
> if __name__ == "__main__":
>     sft_loop.main(sft_loop.Config(
>         serverless=True,
>         base_model="accounts/fireworks/models/glm-5p3-flash",
>         tokenizer_model="zai-org/GLM-5.3-Flash",
>         renderer_name="glm53_flash",
>         dataset="./training/examples/sft/data/support_triage_train.jsonl",
>         lora_rank=16,
>         max_seq_len=4096,
>         epochs=3,
>         log_path="./my-lora-run",
>         output_model_id="my-lora",
>     ))
> ```
>
> ```bash theme={null}
> python train_my_lora.py
> ```
>
> **3. Check the adapter**
>
> ```bash theme={null}
> firectl model get my-lora
> ```
>
> The adapter is ready to load when its state is `READY`.

> [tab] Import an adapter
>
> If you trained an adapter elsewhere, import it as a Hugging Face PEFT folder. The folder needs `adapter_config.json` and `adapter_model.safetensors`, and the rank must be between 4 and 64.
>
> On GLM 5.3 Flash and Kimi K3, an imported adapter can reach `READY` and still fail to load. LoRA weights on the routed experts can cause this. On Kimi K3, so can LoRA weights on the dense MLP layer. See [What loads on SMI](https://docs.fireworks.ai/models/serving-compatibility.md#what-loads-on-smi).
>
> ```bash theme={null}
> firectl model create my-lora ./my_adapter/ \
>   --base-model accounts/fireworks/models/glm-5p3-flash
> ```

### Step 2. Deploy it on serverless

> [tab] firectl
>
> ```bash theme={null}
> firectl model load-lora my-lora --serverless --wait
> ```
>
> Loading takes about a minute. firectl waits for the adapter to deploy, then for the serving pods to pick it up, and prints `LoRA model loaded successfully` when it's done:
>
> ![firectl model load-lora my-lora --serverless --wait, showing both waits done and "LoRA model loaded successfully; the first request downloads the adapter and may be slower"](https://mintcdn.com/fireworksai/IocmNqIs7a7wqJ4d/images/serverless/specialized-model-inference/firectl-load-lora.png?fit=max\&auto=format\&n=IocmNqIs7a7wqJ4d\&q=85\&s=26d1ac122a9799a224a27b11c2794764)
>
> Check what's loaded, on serverless and on any dedicated deployments:
>
> ```bash theme={null}
> firectl deployed-model list
> ```
>
> ```plain text theme={null}
> NAME                                                 MODEL                               SERVERLESS  STATE      DEFAULT
> accounts/my-account/deployedModels/my-lora-hnywzke6  accounts/my-account/models/my-lora  true        DEPLOYED   true
> ```
>
> `firectl model get my-lora` shows the same copies under **Deployed Model Refs**. A trained adapter with no refs is `READY` but not loaded, and calls to it return `404`.
>
> A copy moves from `DEPLOYING` to `DEPLOYED` on its own; it doesn't need a request to finish loading. `--wait` returns only after the copy is `DEPLOYED`.

> [tab] Console
>
> Open the adapter in [Custom Models](https://app.fireworks.ai/dashboard/models), click **Deploy**, and choose **Deploy to SMI**.
>
> ![The Deploy menu on a custom model's page, with Deploy to SMI at the top](https://mintcdn.com/fireworksai/IocmNqIs7a7wqJ4d/images/serverless/specialized-model-inference/deploy-to-smi-menu.png?fit=max\&auto=format\&n=IocmNqIs7a7wqJ4d\&q=85\&s=a0bd4777feab9ac4ec94739324f73456)
>
> A progress card shows each step: checking the model, loading it onto the base model's servers, warming up, and ready to call. Loading takes about a minute, and you can leave the page while it runs. The badge next to the model's name reads **Deploying to SMI** until it's done.
>
> ![The Deploying my-lora to SMI progress card at the Warming up step, with a Deploying to SMI badge next to the model's name](https://mintcdn.com/fireworksai/IocmNqIs7a7wqJ4d/images/serverless/specialized-model-inference/deploy-to-smi-loading.png?fit=max\&auto=format\&n=IocmNqIs7a7wqJ4d\&q=85\&s=ad4ca98e5ea22e94cb1317895d9d3f72)
>
> When loading finishes, the badge changes to **On SMI** and the page shows the code to call your model.
>
> ![A Deployed, my-lora is running on SMI banner and an On SMI badge, above the Call your model code sample](https://mintcdn.com/fireworksai/IocmNqIs7a7wqJ4d/images/serverless/specialized-model-inference/deploy-to-smi-deployed.png?fit=max\&auto=format\&n=IocmNqIs7a7wqJ4d\&q=85\&s=56bd75ed355008bf5001f7370743ca31)

> [tab] REST
>
> ```bash theme={null}
> curl -X POST "https://api.fireworks.ai/v1/accounts/$ACCOUNT_ID/deployedModels" \
>   -H "Authorization: Bearer $FIREWORKS_API_KEY" \
>   -H "Content-Type: application/json" \
>   -d "{\"model\": \"accounts/$ACCOUNT_ID/models/my-lora\", \"serverless\": true}"
> ```
>
> The response includes the deployed model's ID. Save it, because you need it to unload over REST.
>
> Poll the deployed model until its `state` is `DEPLOYED` (see [Wait until the adapter is ready](https://docs.fireworks.ai/api-reference/specialized-model-inference/get.md#wait-until-the-adapter-is-ready)). Calls can still return `404` for a short time after that, usually under a minute, while the adapter reaches every serving replica. Wait a minute before the first call, and retry `404`s with backoff. `firectl model load-lora --wait` waits for this for you.

> [tab] Python SDK
>
> Install the SDK with `pip install --upgrade fireworks-ai`. `client.lora.load` sends the same request as the REST tab and returns right away, while the copy is still `DEPLOYING`, so poll it yourself. This waits the way `firectl model load-lora --wait` does: until the copy is `DEPLOYED`, then one more minute for the adapter to reach every serving replica.
>
> ```python theme={null}
> import os
> import time
>
> from fireworks import Fireworks
>
> client = Fireworks(account_id=os.environ["ACCOUNT_ID"])
>
> deployed_model = client.lora.load(
>     model=f"accounts/{client.account_id}/models/my-lora",
>     serverless=True,
> )
> deployed_model_id = deployed_model.name.split("/")[-1]  # save it to unload over REST
> print(deployed_model.state, deployed_model_id)  # DEPLOYING
>
> deadline = time.monotonic() + 10 * 60
> while client.lora.get(deployed_model_id).state != "DEPLOYED":
>     if time.monotonic() > deadline:
>         raise TimeoutError(f"{deployed_model.name} isn't DEPLOYED after 10 minutes")
>     time.sleep(15)
> time.sleep(60)  # let every serving replica pick up the adapter
> print("ready")
> ```
>
> If a call still returns `404` after that, retry it with backoff. The SDK retries `429` and `5xx` responses on its own, but not `404`.

### Step 3. Call the serverless endpoint

> [!WARNING]
>
> **Expect up to 10 seconds to first token on the first call.** The first request after loading downloads the adapter onto a GPU, so time to first token (TTFT) can be up to 10 seconds. Later requests run at about the base model's speed.
>
> Loading the adapter onto serverless is a separate step that takes about a minute. `load-lora --wait` and the console's **Deploy to SMI** both wait for the adapter to finish loading before they report it ready. If you loaded it over REST or ran `load-lora` without `--wait`, a call made before loading finishes can return `404`. Wait a minute and retry the same request before you troubleshoot. See [Latency](#latency).

Send the same prompt to the base model and to the adapter, and compare the two replies. The example needs [jq](https://jqlang.org).

```bash theme={null}
PROMPT="paste a held-out example from your dataset here"
for MODEL in accounts/fireworks/models/glm-5p3-flash accounts/$ACCOUNT_ID/models/my-lora; do
  echo "== $MODEL"
  curl -sS --fail-with-body https://api.fireworks.ai/inference/v1/chat/completions \
    -H "Authorization: Bearer $FIREWORKS_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$(jq -n --arg m "$MODEL" --arg p "$PROMPT" \
      '{model: $m, messages: [{role: "user", content: $p}], max_tokens: 300, reasoning_effort: "low"}')" \
    | jq -r '.choices[0].message.content // .'
done
```

> [!NOTE]
>
> GLM 5.3 Flash is a reasoning model and thinks at maximum effort unless you set `reasoning_effort`. Without it, a 300-token cap can be used up by the hidden reasoning and `content` comes back empty. Set `reasoning_effort` to `low` for an adapter trained on short answers, or raise `max_tokens`.

#### Which model string to use

There is no `#serverless` suffix. Use one of these:

| `model` string | Goes to |
| - | - |
| `accounts/<ACCOUNT_ID>/models/<LORA_ID>` (or the short form `<ACCOUNT_ID>/<LORA_ID>`) | The default copy. The first copy you load becomes the default, whether it is serverless or dedicated. Change it with `firectl deployed-model update <DEPLOYED_MODEL_ID> --default`. |
| `accounts/<ACCOUNT_ID>/deployedModels/<DEPLOYED_MODEL_ID>` | That specific copy. Use this when the adapter is loaded on both serverless and a dedicated deployment. |
| `accounts/<ACCOUNT_ID>/models/<LORA_ID>#accounts/<ACCOUNT_ID>/deployments/<DEPLOYMENT_ID>` | Always that dedicated deployment. `accounts/<ACCOUNT_ID>/models/<LORA_ID>#<ACCOUNT_ID>/<DEPLOYMENT_ID>` is the short form. |

### Clean up: unload the adapter

Unloading frees one of your account's 3 adapter slots for that base model. firectl takes the adapter ID; REST takes the deployed model ID.

> [tab] firectl
>
> ```bash theme={null}
> firectl model unload-lora my-lora --serverless --wait
> ```
>
> `--wait` returns once the adapter is fully unloaded. Without it, the command returns right away and calls to the adapter can keep succeeding for a short time.

> [tab] REST
>
> REST unloads by the deployed model's ID, not the adapter's ID. If you didn't save it from the load response, look it up (this needs [jq](https://jqlang.org)):
>
> ```bash theme={null}
> DEPLOYED_MODEL_ID=$(curl -s "https://api.fireworks.ai/v1/accounts/$ACCOUNT_ID/deployedModels" \
>   -H "Authorization: Bearer $FIREWORKS_API_KEY" |
>   jq -r --arg m "accounts/$ACCOUNT_ID/models/my-lora" \
>     '.deployedModels[] | select(.model == $m and .serverless == true) | .name | split("/") | last')
> echo "$DEPLOYED_MODEL_ID"
> ```
>
> Then unload it:
>
> ```bash theme={null}
> curl -X DELETE "https://api.fireworks.ai/v1/accounts/$ACCOUNT_ID/deployedModels/$DEPLOYED_MODEL_ID" \
>   -H "Authorization: Bearer $FIREWORKS_API_KEY"
> ```

## Try a public adapter

Fireworks keeps a public adapter loaded on serverless. Any account can call it with an API key, and you don't need to load it. `accounts/fireworks/models/glm5p3-flash-us-caveman-lora` is a rank-64 adapter on GLM 5.3 Flash, trained to answer in as few words as possible.

> [tab] curl
>
> ```bash theme={null}
> PROMPT="Facts: Order #4821 shipped on May 3 via UPS. Expected delivery is May 7. The package weighs 2.4 kg. Question: When will my order arrive?"
> for MODEL in accounts/fireworks/models/glm5p3-flash-us-caveman-lora accounts/fireworks/models/glm-5p3-flash; do
>   echo "== $MODEL"
>   curl -sS --fail-with-body https://api.fireworks.ai/inference/v1/chat/completions \
>     -H "Authorization: Bearer $FIREWORKS_API_KEY" \
>     -H "Content-Type: application/json" \
>     -d "$(jq -n --arg m "$MODEL" --arg p "$PROMPT" \
>       '{model: $m, messages: [{role: "user", content: $p}], max_tokens: 300, reasoning_effort: "low"}')" \
>     | jq -r '.choices[0].message.content // .'
> done
> ```
>
> The example needs [jq](https://jqlang.org).

> [tab] Python (OpenAI client)
>
> ```python theme={null}
> import os
> from openai import OpenAI
>
> client = OpenAI(
>     base_url="https://api.fireworks.ai/inference/v1",
>     api_key=os.environ["FIREWORKS_API_KEY"],
>     timeout=300,
> )
>
> prompt = [{
>     "role": "user",
>     "content": "Facts: Order #4821 shipped on May 3 via UPS. Expected delivery is May 7. "
>     "The package weighs 2.4 kg. Question: When will my order arrive?",
> }]
> for model in (
>     "accounts/fireworks/models/glm5p3-flash-us-caveman-lora",
>     "accounts/fireworks/models/glm-5p3-flash",
> ):
>     response = client.chat.completions.create(
>         model=model,
>         messages=prompt,
>         max_tokens=300,
>         reasoning_effort="low",
>     )
>     print(f"== {model}\n{response.choices[0].message.content}")
> ```

```plain text theme={null}
== accounts/fireworks/models/glm5p3-flash-us-caveman-lora
May 7.
== accounts/fireworks/models/glm-5p3-flash
Your order #4821 is expected to arrive on **May 7**. It shipped on May 3 via UPS.
```

The base model's wording varies from run to run. If the adapter has been idle, its first reply can take a few extra seconds while it loads back onto a GPU.

## Serverless or dedicated?

| Use serverless when | Use a [dedicated deployment](https://docs.fireworks.ai/fine-tuning/deploying-loras.md#multi-lora-deployment) when |
| - | - |
| You're experimenting or traffic is spiky | Traffic is steady and heavy enough that GPU-hour billing is cheaper |
| You have a few adapters | You serve many adapters with constant traffic |
| A slower first request is acceptable | You need consistent latency, isolated GPUs or a specific region |
| Small numeric differences from training are acceptable | You need higher-precision serving. See [Quality](#quality) |

## Pricing

You pay per token for the tokens the adapter processes, at the base model's [serverless price](https://docs.fireworks.ai/serverless/pricing.md). There is no charge for loading an adapter, for keeping it loaded, or for the time it sits idle. Training is billed separately by the training product you used.

In each **Standard** or **Priority** cell, prices are **input / cached input / output** (USD per 1M tokens), in that order. Adapters on every base model support the [Priority tier](https://docs.fireworks.ai/serverless/serverless-modes.md#priority-tier): set `service_tier: "priority"` on the request.

| Model | Standard | Priority |
| - | - | - |
| [DeepSeek V4.1 Flash 1017](https://app.fireworks.ai/models/fireworks/deepseek-v4p1-flash-1017) | \$0.30 / \$0.006 / \$1.20 | \$0.375 / \$0.0075 / \$1.50 |
| [DeepSeek V4.1 Flash 1214](https://app.fireworks.ai/models/fireworks/deepseek-v4p1-flash-1214) | \$0.15 / \$0.003 / \$0.60 | \$0.1875 / \$0.00375 / \$0.75 |
| [GLM 5.3 Flash](https://app.fireworks.ai/models/fireworks/glm-5p3-flash) | \$0.15 / \$0.03 / \$0.50 | \$0.1875 / \$0.0375 / \$0.625 |
| [Inkling 2 Small](https://app.fireworks.ai/models/fireworks/inkling-2-small) | \$0.30 / \$0.03 / \$1.00 | \$0.375 / \$0.0375 / \$1.25 |
| [Kimi K3](https://app.fireworks.ai/models/fireworks/kimi-k3) | \$3.00 / \$0.30 / \$15.00 | \$3.75 / \$0.375 / \$18.75 |
| [Muse Glimmer 30B](https://app.fireworks.ai/models/fireworks/muse-glimmer-30b) | \$0.35 / \$0.04 / \$1.50 | \$0.525 / \$0.06 / \$2.25 |
| [Qwen 3.8 27B](https://app.fireworks.ai/models/fireworks/qwen3p8-27b) | \$0.35 / \$0.04 / \$1.50 | \$0.525 / \$0.06 / \$2.25 |

## Performance

### Latency

* **The first request** after loading a LoRA adapter downloads it onto a GPU, so time to first token (TTFT) can be up to 10 seconds. Set the client timeout to at least 300 seconds.
* **Later requests** have much lower latency, about the base model's speed.

If you need consistent latency, use a [dedicated deployment](https://docs.fireworks.ai/fine-tuning/deploying-loras.md#multi-lora-deployment).

### Rate limits

Adapter traffic has its own rate limit, separate from base-model traffic. All your adapters on the same base model share one limit, with the same quota as that base model's [serverless rate limits](https://docs.fireworks.ai/serverless/rate-limits.md#models-by-tier): DeepSeek V4.1 Flash 1017, DeepSeek V4.1 Flash 1214, GLM 5.3 Flash, Inkling 2 Small, Muse Glimmer 30B and Qwen 3.8 27B are in the Small tier, and Kimi K3 is in the Large tier. When you exceed it, requests return `429`. Retry with exponential backoff.

### Quality

Training is run at a higher numeric precision than serving. On serverless, the model may be quantized to improve performance. Fireworks runs rigorous tests on quality and we also recommend that users evaluate task-level metrics on a sufficiently large held-out set. If you need higher-precision serving, please use a [dedicated deployment](https://docs.fireworks.ai/fine-tuning/deploying-loras.md).

### Observability

You can see traffic split by LoRA adapter on the **Serverless** tab of the [Fireworks dashboard](https://app.fireworks.ai/dashboard/serverless).

![Input usage by adapter on the Serverless dashboard, showing cached and uncached input tokens for each adapter](https://mintcdn.com/fireworksai/SR3JgqZ9rfW22hrW/images/serverless/specialized-model-inference/input-usage-by-adapter.png?fit=max\&auto=format\&n=SR3JgqZ9rfW22hrW\&q=85\&s=5fc703571a6af771b22e289c8ac592c3)

### Access and privacy

* Only the account that owns an adapter can call it. Other accounts get `404`. Public adapters, like the [one above](#try-a-public-adapter), are the exception.
* Your adapters run on GPUs shared with other customers' adapters.
* Model-access policies apply through the base model: allowing a base model allows its adapters, and blocking it blocks them.

## Troubleshooting

| You see | Usual cause | What to do |
| - | - | - |
| `404` within a minute of loading | The adapter is still loading. This happens when you load over REST or run `load-lora` without `--wait` | Wait a minute and retry the same request |
| `404` on a call | The adapter is `READY` but not loaded, the key belongs to another account, or the ID is misspelled | `firectl model get <LORA_ID>` and look for **Deployed Model Refs**; load it if there are none |
| `404` from another account | Only the owning account can call an adapter | Call it from the account that owns it |
| `403` on load | Your account's model-access policy blocks the adapter's base model | Ask an account admin to allow the base model |
| `ResourceExhausted` or `429` on load | Your account already has 3 adapters loaded on that base model | Unload one on that base model, or ask for more slots |
| `429` on a call | Adapter [rate limit](#rate-limits) for the base model | Retry with exponential backoff |
| Client timeout on the first call | The first request downloads the adapter, so time to first token can be up to 10 seconds | Raise the client timeout to 300 s and retry |
| Empty `content` with a normal `usage` | Hidden reasoning used the token budget | Set `reasoning_effort` to `low` or raise `max_tokens` |
| State stays `DEPLOYING` | Loading usually takes about a minute, and sending requests doesn't speed it up | If it's still `DEPLOYING` well after 5 minutes, contact [support@fireworks.ai](mailto:support@fireworks.ai) with the deployed model ID |
| Log probabilities or outputs differ slightly from training or evaluation | Training runs at a higher precision than serving | This is expected. Compare task-level metrics. See [Quality](#quality) |
| `400` on load | Rank above 64, unsupported base model, or both or neither of `serverless` and `deployment` set | Check the adapter's base model and rank |
| `Addon <MODEL> failed to load` for an imported adapter | Serverless can't load some of the adapter's LoRA weights, such as routed-expert weights in the per-expert layout | Serve it with live merge on a dedicated deployment, or retrain it on Fireworks. See [What loads on SMI](https://docs.fireworks.ai/models/serving-compatibility.md#what-loads-on-smi) |

## Next steps

> [card] [API reference](https://docs.fireworks.ai/api-reference/specialized-model-inference/overview.md)
>
> Load, list, get and unload adapters over REST

> [card] [Multi-LoRA on dedicated](https://docs.fireworks.ai/fine-tuning/deploying-loras.md#multi-lora-deployment)
>
> When serverless stops being the right fit
