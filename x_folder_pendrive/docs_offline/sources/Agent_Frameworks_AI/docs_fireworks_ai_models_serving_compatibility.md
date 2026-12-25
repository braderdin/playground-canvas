# Reference: docs_fireworks_ai_models_serving_compatibility
> Source: https://docs.fireworks.ai/models/serving-compatibility.md | Category: Agent_Frameworks_AI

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

# Serving compatibility for custom models and LoRA adapters

> Check which serving options can load a custom model or LoRA adapter, and fix an adapter for a mixture-of-experts model that fails to load on multi-LoRA or Specialized Model Inference (SMI).

There are four ways to serve a model you trained or uploaded: [full-parameter](https://docs.fireworks.ai/models/uploading-custom-models.md), [live merge](https://docs.fireworks.ai/fine-tuning/deploying-loras.md#live-merge-deployment), [multi-LoRA](https://docs.fireworks.ai/fine-tuning/deploying-loras.md#multi-lora-deployment) and [Specialized Model Inference (SMI)](https://docs.fireworks.ai/serverless/specialized-model-inference/overview.md). Which of them can load it depends on what you upload and on its base model.

| | Full-parameter | Live merge | Multi-LoRA | SMI |
| - | - | - | - | - |
| Runs on and billing | Dedicated deployment, per GPU-second | Dedicated deployment, per GPU-second | Dedicated deployment, per GPU-second | Serverless, per token |
| You upload | Full model checkpoint | LoRA adapter | LoRA adapter | LoRA adapter |
| Models loaded | 1 per deployment | 1 adapter per deployment | Many adapters per deployment | 3 adapters per base model, per account |
| Base models | [Supported architectures](https://docs.fireworks.ai/models/uploading-custom-models.md#supported-architectures) | Base models with a live-merge shape | Base models with a BF16 multi-LoRA shape | [SMI base models](https://docs.fireworks.ai/serverless/specialized-model-inference/overview.md#supported-models-and-limits) |
| Weights file | `.safetensors` or `.bin` | `.safetensors` or `.bin` | `.safetensors` only | `.safetensors` only |
| Routed-expert LoRA on MoE models | — | Per-expert on most models, shared-outer on [some](#moe-base-models) | Shared-outer only, on [some models](#moe-expert-layout) | Shared-outer only, on [some models](#what-loads-on-smi) |

Upload doesn't check whether an adapter can load on multi-LoRA or SMI, so an adapter can reach `READY` and still fail to load. The error starts with `Addon <MODEL> failed to load`. The rest says the adapter needs the shared-outer format, lists LoRA weights that can't be loaded, or reads `Internal error on loading the model`. A common cause is the [routed-expert layout](#moe-expert-layout) of an adapter for a mixture-of-experts (MoE) base model.

> [!NOTE]
>
> We're working on showing, at upload and in the console, whether an adapter can load on multi-LoRA and SMI. Until then, run the [layout check](#check-your-adapters-layout) before you load an adapter.

## LoRA adapters with live merge

Live merge loads the widest range of adapters. On a dense base model, it loads the target modules in [Importing trained models](https://docs.fireworks.ai/models/uploading-custom-models.md#importing-trained-models).

### MoE base models

| LoRA target | Live merge |
| - | - |
| Attention | ✅ |
| Dense MLP layers | ✅ |
| Shared expert | ✅ |
| `lm_head` | ✅ on Kimi K2.5 |
| Routed experts, [per-expert layout](#moe-expert-layout) | ✅ on most MoE models. ❌ on Inkling 2 |
| Routed experts, [shared-outer layout](#moe-expert-layout) | ✅ on GLM 5.x (including GLM 5.3 Flash), Kimi K3 and Kimi K3.1 Pro, DeepSeek V4 and V4.1, Qwen 3.5 and Qwen 3.6 MoE, Nemotron-H, Muse Spark and Inkling 2. ❌ on other MoE models |

On Inkling 2, live merge loads only attention and shared-outer routed-expert LoRA weights. An adapter with other LoRA weights fails to load.

## LoRA adapters with multi-LoRA and SMI

Multi-LoRA applies the adapter to each request, so one deployment serves many adapters. SMI uses the same loader as multi-LoRA.

On a dense base model, multi-LoRA loads attention and MLP LoRA weights. It doesn't apply `lm_head` LoRA weights. Depending on the base model, the adapter loads without them or fails to load. On an MoE base model, what loads depends on the base model and on the adapter's [routed-expert layout](#moe-expert-layout).

On dedicated multi-LoRA deployments of GLM 5.3 Flash, routed-expert LoRA also needs a deployment shape that supports it. On other shapes, even a shared-outer adapter fails to load.

### What loads on SMI

| LoRA target | GLM 5.3 Flash | Kimi K3 | Muse Glimmer 30B |
| - | - | - | - |
| Attention | ✅ | ✅ | ✅ |
| Attention indexer | Ignored | — | — |
| Dense MLP layers | ✅ | ❌ | ✅ |
| Shared expert | ✅ | ✅ | — |
| Routed experts, shared-outer layout | ✅ | ❌ | — |
| Routed experts, per-expert layout | ❌ | ❌ | — |

❌ means the adapter fails to load. "Ignored" means it loads without those weights.

## Routed-expert layouts

Multi-LoRA and SMI load routed-expert LoRA weights only in the shared-outer layout, and on some base models, such as Kimi K3 and Kimi K3.1 Pro, not at all. Standard Hugging Face PEFT saves them in the per-expert layout. So an adapter trained outside Fireworks for an MoE base model can reach `READY` and still fail to load. To serve it, use live merge or retrain it on Fireworks. See [Make an adapter load on multi-LoRA and SMI](#make-an-adapter-load-on-multi-lora-and-smi).

| Layout | What it stores | Who produces it | Live merge | Multi-LoRA and SMI |
| - | - | - | - | - |
| Per-expert | Every routed expert has its own LoRA weights | Standard Hugging Face PEFT | ✅ on [most models](#moe-base-models) | ❌ |
| Shared-outer | The routed experts in a layer share part of their LoRA weights | Training on Fireworks | ✅ on [some models](#moe-base-models) | ✅ on [some models](#what-loads-on-smi) |

The shared-outer layout is unrelated to the shared expert. LoRA weights on the attention layers, dense MLP layers and shared expert use the standard Hugging Face PEFT format in both layouts.

### Make an adapter load on multi-LoRA and SMI

If an adapter stores its routed experts in the per-expert layout, choose one of these:

| Option | When it works | Result |
| - | - | - |
| **Serve it with live merge** | On [most MoE models](#moe-base-models), including GLM 5.3 Flash and Kimi K3 | Loads as it is. One adapter per dedicated deployment, billed per GPU-second. See [Live merge deployment](https://docs.fireworks.ai/fine-tuning/deploying-loras.md#live-merge-deployment). |
| **Retrain it on Fireworks** | When [Serverless Training](https://docs.fireworks.ai/fine-tuning/training-api/serverless.md) supports the base model | Saves an adapter that SMI and multi-LoRA load. On GLM 5.3 Flash it saves routed experts in the shared-outer layout. On Kimi K3 it leaves the routed experts frozen. |

If you train with your own trainer, save routed-expert weights in the shared-outer layout with the [shared-outer tensor names](#shared-outer-tensor-names) (GLM 5.3 Flash), or train only the attention layers and shared expert (Kimi K3).

### Check your adapter's layout

Run this in the adapter's folder. It reads only the tensor names and needs the `safetensors` and `numpy` packages. It checks for the shared-outer tensor names GLM 5.3 Flash reads. On other MoE models, such as Muse Spark, it can report a shared-outer adapter as per-expert.

```python theme={null}
import glob

from safetensors import safe_open

paths = sorted(glob.glob("*.safetensors"))
if not paths:
    raise SystemExit("No .safetensors files. Multi-LoRA and SMI can't load an adapter saved only as adapter_model.bin.")

keys = []
for path in paths:
    with safe_open(path, framework="numpy") as f:
        keys += [key.replace(".default.weight", ".weight") for key in f.keys()]

has_routed_expert_lora = any(
    ".experts." in key and key.endswith((".lora_A.weight", ".lora_B.weight")) for key in keys
)
is_shared_outer = any(key.endswith(".moe.experts.w1.lora_A.weight") for key in keys) and any(
    key.endswith(".moe.experts.w2.lora_B.weight") for key in keys
)

if not has_routed_expert_lora:
    print("No routed-expert LoRA weights")
elif is_shared_outer:
    print("Shared-outer")
else:
    print("Per-expert")
```

## How the two layouts work

> [accordion] What the two layouts store
>
> Each MoE layer has many routed experts, and a router picks a few of them for each token. Some MoE models also have a shared expert that every token goes through.
>
> In most MoE models, each routed expert has three projections: gate, up and down. A LoRA adapter changes a projection by adding the product of two small matrices, `B × A`. `A` reduces the projection's input to `r` numbers, where `r` is the LoRA rank. `B` turns those `r` numbers into the projection's output.
>
> | Matrix | Per-expert layout | Shared-outer layout |
> | - | - | - |
> | Gate `A` | One per expert | One per layer, shared |
> | Up `A` | One per expert | One per layer, shared |
> | Down `B` | One per expert | One per layer, shared |
> | Gate `B`, up `B`, down `A` | One per expert | One per expert |
>
> The shared matrices are the ones on the outer side of each expert, where it connects to the rest of the model: the input of gate and up, and the output of down.

> [accordion] Why per-expert adapters can't be converted
>
> | Direction | Exact? | Why |
> | - | - | - |
> | Shared-outer to per-expert | ✅ | Copy each shared matrix into every expert. Live merge does this when it loads a shared-outer adapter. |
> | Per-expert to shared-outer | ❌ | Shared-outer allows one gate `A` per layer. Combining many different rank-`r` matrices exactly takes a rank of up to the number of experts times `r`, far above the maximum rank of 64. A lower-rank approximation, for example one built with SVD, changes what the adapter outputs, so you'd need to evaluate it again as a new adapter. |

### Shared-outer tensor names

To save a GLM 5.3 Flash adapter in the shared-outer layout from your own trainer, use these tensor names for each layer `L` that has routed experts. Start each name with `base_model.model.model.language_model.`. Upload rejects the `moe.experts` names under `base_model.model.model.layers.`. `E` is the expert index and `r` is the LoRA rank.

| Tensor | Copies | Shape |
| - | - | - |
| `layers.L.moe.experts.w1.lora_A.weight` (gate `A`) | One per layer | `(r, hidden size)` |
| `layers.L.moe.experts.w3.lora_A.weight` (up `A`) | One per layer | `(r, hidden size)` |
| `layers.L.moe.experts.w2.lora_B.weight` (down `B`) | One per layer | `(hidden size, r)` |
| `layers.L.mlp.experts.E.gate_proj.lora_B.weight` | One per expert | `(expert intermediate size, r)` |
| `layers.L.mlp.experts.E.up_proj.lora_B.weight` | One per expert | `(expert intermediate size, r)` |
| `layers.L.mlp.experts.E.down_proj.lora_A.weight` | One per expert | `(r, expert intermediate size)` |

The matrices with one copy per expert can also be stacked into one tensor per layer, with the expert index as the first axis: `layers.L.moe.experts.w1.lora_B.weight`, `layers.L.moe.experts.w3.lora_B.weight` and `layers.L.moe.experts.w2.lora_A.weight`.

## Next steps

> [card] [Upload a custom model](https://docs.fireworks.ai/models/uploading-custom-models.md)
>
> Upload full-parameter models and LoRA adapters

> [card] [Deploying trained models](https://docs.fireworks.ai/fine-tuning/deploying-loras.md)
>
> Live merge and multi-LoRA on dedicated deployments

> [card] [Specialized Model Inference](https://docs.fireworks.ai/serverless/specialized-model-inference/overview.md)
>
> Serve LoRA adapters on serverless and pay per token
