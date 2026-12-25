# Reference: docs_fireworks_ai_fine_tuning_models
> Source: https://docs.fireworks.ai/fine-tuning/models.md | Category: Agent_Frameworks_AI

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

# Compatible models

> Base models supported for fine-tuning on Fireworks, with Serverless and Dedicated Training availability and supported methods per model.

Serverless and Dedicated Training draw from the same base model catalog. Availability is set per model, by parameter mode (LoRA or full-parameter) and method (SFT, DPO, and RL).

## Model availability

Use **Compare models** to see every model in one table, or select a row to see that model's details. **Model details** shows where you can train the model, which methods the model supports, and which training shapes back the model. The filters apply to both views.

## Model IDs

Every base model you can train, with the ID to pass as `base_model`. This table comes from the same data as the catalog above. **Dedicated RL** lists the parameter modes that support reinforcement learning on Dedicated Training. A model can train with LoRA on Dedicated Training even when LoRA RL is not available for that model.

| Base model | Model ID | Serverless Training | Dedicated Training | Dedicated RL |
| - | - | - | - | - |
| Beam-1.0-501B-A23B-NVFP4 | `accounts/fireworks/models/beam-1p0-501b-a23b-nvfp4` | — | LoRA | LoRA |
| DeepSeek V4.1 Flash | `accounts/fireworks/models/deepseek-v4p1-flash` | — | LoRA, full-parameter | LoRA, full-parameter |
| DeepSeek V4.1 Flash 1017 | `accounts/fireworks/models/deepseek-v4p1-flash-1017` | Yes (262,144 tokens) | LoRA, full-parameter | LoRA, full-parameter |
| DeepSeek V4.1 Flash 1214 | `accounts/fireworks/models/deepseek-v4p1-flash-1214` | Yes (524,288 tokens) | LoRA, full-parameter | LoRA, full-parameter |
| DeepSeek-V4-Flash-0731 | `accounts/fireworks/models/deepseek-v4-flash-0731` | — | LoRA | LoRA |
| Gemma 4 26B A4B IT | `accounts/fireworks/models/gemma-4-26b-a4b-it` | — | LoRA | LoRA |
| Gemma 4 31B IT | `accounts/fireworks/models/gemma-4-31b-it` | — | LoRA, full-parameter | LoRA, full-parameter |
| GLM 5.2 FP8 | `accounts/fireworks/models/glm-5p2-fp8` | — | LoRA | LoRA |
| GLM 5.3 Flash | `accounts/fireworks/models/glm-5p3-flash` | Yes (200,064 tokens) | LoRA, full-parameter | LoRA, full-parameter |
| GLM-5.3 | `accounts/fireworks/models/glm-5p3` | — | LoRA | LoRA |
| Inkling 2 Small | `accounts/fireworks/models/inkling-2-small` | Yes (262,144 tokens) | LoRA, full-parameter | LoRA, full-parameter |
| Kimi K3 | `accounts/fireworks/models/kimi-k3` | Yes (196,608 tokens) | LoRA | LoRA |
| Kimi K3.1 Pro | `accounts/fireworks/models/kimi-k3p1-pro` | Yes (262,144 tokens) | LoRA | LoRA |
| Llama 3.1 8B Instruct | `accounts/fireworks/models/llama-v3p1-8b-instruct` | — | LoRA | — |
| Ministral 3 3B Instruct 2512 | `accounts/fireworks/models/ministral-3-3b-instruct-2512` | — | LoRA | — |
| Mistral Small 24B Instruct 2501 | `accounts/fireworks/models/mistral-small-24b-instruct-2501` | — | LoRA | — |
| Muse Glimmer 30B | `accounts/fireworks/models/muse-glimmer-30b` | Yes (131,072 tokens) | LoRA | LoRA |
| Muse Spark Open | `accounts/fireworks/models/muse-spark-open-nvfp4` | Yes (262,144 tokens) | LoRA | LoRA |
| Nemotron Lightning 3.5 30B A3B | `accounts/fireworks/models/nemotron-lightning-3p5-30b-a3b` | — | LoRA | — |
| NVIDIA Nemotron 3 Super 120B A12B BF16 | `accounts/fireworks/models/nemotron-3-super-120b-a12b-bf16` | — | LoRA | LoRA |
| NVIDIA Nemotron 3 Ultra BF16 | `accounts/fireworks/models/nemotron-3-ultra-bf16` | — | LoRA, full-parameter | LoRA, full-parameter |
| NVIDIA Nemotron 3.5 Super VL 120B A12B BF16 | `accounts/fireworks/models/nvidia-nemotron-3p5-super-vl-120b-a12b-bf16` | Yes (262,144 tokens) | LoRA, full-parameter | LoRA, full-parameter |
| NVIDIA Nemotron Nano 3 30B A3B | `accounts/fireworks/models/nemotron-nano-3-30b-a3b` | — | LoRA | LoRA |
| Qwen 3 0.6B | `accounts/fireworks/models/qwen3-0p6b` | — | LoRA | LoRA |
| Qwen 3 14B | `accounts/fireworks/models/qwen3-14b` | — | LoRA | LoRA |
| Qwen 3 32B | `accounts/fireworks/models/qwen3-32b` | — | LoRA | LoRA |
| Qwen 3 4B | `accounts/fireworks/models/qwen3-4b` | — | LoRA, full-parameter | LoRA, full-parameter |
| Qwen 3 4B Instruct 2507 | `accounts/fireworks/models/qwen3-4b-instruct-2507` | — | LoRA | LoRA |
| Qwen 3 8B | `accounts/fireworks/models/qwen3-8b` | — | LoRA, full-parameter | LoRA, full-parameter |
| Qwen 3-VL-8B-Instruct | `accounts/fireworks/models/qwen3-vl-8b-instruct` | — | LoRA | LoRA |
| Qwen 3.5 27B | `accounts/fireworks/models/qwen3p5-27b` | — | LoRA | LoRA |
| Qwen 3.5 9B | `accounts/fireworks/models/qwen3p5-9b` | — | LoRA, full-parameter | LoRA, full-parameter |
| Qwen 3.6 27B | `accounts/fireworks/models/qwen3p6-27b` | — | LoRA | LoRA |
| Qwen 3.6-35B-A3B | `accounts/fireworks/models/qwen3p6-35b-a3b` | Yes (262,144 tokens) | LoRA, full-parameter | LoRA, full-parameter |
| Qwen 3.8 27B | `accounts/fireworks/models/qwen3p8-27b` | Yes (131,072 tokens) | LoRA, full-parameter | LoRA, full-parameter |
| Qwen 4 35B A3B | `accounts/fireworks/models/qwen4-35b-a3b` | Yes (262,144 tokens) | LoRA | LoRA |

## Vision and multimodal support

Vision support is model- and surface-specific. Use the catalog above to confirm that the selected VLM has a compatible Training API shape before preparing data.

* VLM SFT dataset schema: [Cookbook: SFT vision datasets](https://docs.fireworks.ai/fine-tuning/training-api/cookbook/sft.md#vision-datasets)
* Training API VLM loops: start from a VLM-compatible shape and the same cookbook SFT, DPO, or RL recipe used for text, replacing the text tokenizer with the model processor
* Inference request formats after deployment: [Vision-language models](https://docs.fireworks.ai/guides/querying-vision-language-models.md)

## Next steps

> [card] [Serverless Training](https://docs.fireworks.ai/fine-tuning/training-api/serverless.md)
>
> Train on shared pooled infrastructure with per-token billing

> [card] [Training Shapes](https://docs.fireworks.ai/fine-tuning/training-api/training-shapes.md)
>
> What a shape pins and how to reference one

> [card] [Dedicated Training](https://docs.fireworks.ai/fine-tuning/training-api/dedicated.md)
>
> Provision a trainer and sampler on reserved GPU capacity

> [card] [Pricing](https://fireworks.ai/pricing)
>
> Current rates across training and inference
