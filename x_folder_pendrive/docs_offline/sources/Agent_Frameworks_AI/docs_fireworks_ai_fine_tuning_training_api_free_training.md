# Reference: docs_fireworks_ai_fine_tuning_training_api_free_training
> Source: https://docs.fireworks.ai/fine-tuning/training-api/free-training.md | Category: Agent_Frameworks_AI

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

# Free Serverless Training

> Use Serverless Training for free, including the RL sampler. One free run per model at a time, and switch to the paid tier when you need more. SDK upgrade to v1.2.43 required.

## Details

| | Free tier | Paid tier |
| - | - | - |
| Models | Inkling 2 Small (`accounts/fireworks/models/inkling-2-small`) and GLM 5.3 Flash (`accounts/fireworks/models/glm-5p3-flash`) | Every [Serverless Training model](https://docs.fireworks.ai/fine-tuning/training-api/serverless.md#supported-models) |
| Trainer tokens | Free | [Per-token pricing](https://fireworks.ai/pricing) |
| Rollout sampling from your run's checkpoints (while the training run is active) | Free | [Per-token pricing](https://fireworks.ai/pricing) |
| Concurrent runs | 1 active free run per model per account; free runs also count toward your serverless training quota | Your account's serverless training quota |
| Scheduling | Uses spare capacity; waits behind paid work | Served first |

> [!NOTE]
>
> Only rollout sampling from your run's checkpoints while the training run is active is free. Sampling after the training session is deleted or expires, as well as base-model sampling without a run checkpoint, is billed at paid sampler rates. For post-training evaluation, promote your checkpoint and evaluate it with [Specialized Model Inference (SMI)](https://docs.fireworks.ai/serverless/specialized-model-inference/overview.md) or a [dedicated deployment](https://docs.fireworks.ai/fine-tuning/deploying-loras.md).

## Quickstart

**Requires Python 3.11 or later and Fireworks SDK 1.2.43 or later.**

### Step 1: Install and authenticate

Create an API key in the [Fireworks dashboard](https://app.fireworks.ai/settings/users/api-keys), then:

```bash theme={null}
git clone https://github.com/fw-ai-external/cookbook
pip install -e ./cookbook/training
export FIREWORKS_API_KEY="fw_..."
```

### Step 2: Start a free run

Pass `--training-tier free` to any serverless cookbook recipe. For supervised fine-tuning:

```bash theme={null}
cd cookbook/training
python -m examples.sft.train_sft_serverless \
  --base-model accounts/fireworks/models/glm-5p3-flash \
  --training-tier free \
  --output-model-id my-first-free-run
```

The model ID stays the same as for paid training and for inference: `accounts/fireworks/models/glm-5p3-flash`. Only the tier changes.

### In your own training loop

Requires SDK version 1.2.43 or later: `pip install --upgrade "fireworks-ai[training]>=1.2.43"`.

Pass `training_tier="free"` when you create the training client. Everything else is unchanged:

```python theme={null}
import os
from fireworks.training.sdk import FiretitanServiceClient

service = FiretitanServiceClient(
    api_key=os.environ["FIREWORKS_API_KEY"],
    base_url="https://api.fireworks.ai/training/v1/serverless",
)
training_client = service.create_lora_training_client(
    base_model="accounts/fireworks/models/glm-5p3-flash",
    rank=32,
    training_tier="free",
)
```

You can also set `FIREWORKS_TRAINING_TIER=free` in your environment before you create the service client. Every run that client creates is then free, unless you pass `training_tier` for a run.

The tier belongs to the run and never changes while the run is active. Once the training session is deleted or expires, sampling its saved checkpoints is billed at paid rates.

### See and manage runs in the app

Start a free run from the [New run](https://app.fireworks.ai/dashboard/fine-tuning/create) page in the Fireworks app. Models that you can train for free show a **FREE** badge.

![New run page in the Fireworks app with GLM 5.3 Flash selected and a FREE badge on the base model](https://mintcdn.com/fireworksai/x1NuFXaXvRz41xrf/images/fine-tuning/free-training-new-run.png?fit=max\&auto=format\&n=x1NuFXaXvRz41xrf\&q=85\&s=8518bf3b82c722544a05a4612ea36460)

Every run, from the app or the SDK, appears under **Training > Serverless runs**. Open a run to see its timeline and checkpoints. A free run shows **FREE TIER** under **Tier**.

![Serverless run details page showing the run timeline, a saved checkpoint, and FREE TIER under Tier](https://mintcdn.com/fireworksai/x1NuFXaXvRz41xrf/images/fine-tuning/free-training-run-details.png?fit=max\&auto=format\&n=x1NuFXaXvRz41xrf\&q=85\&s=f186a9b64f6b35172836b210ff859f4e)

## FAQ

> [accordion] Is there a limit on how many tokens I can train for free?
>
> No dollar or token cap applies to the free tier. The limits are one active free run per model and lower scheduling priority.

> [accordion] Is there a maximum sequence length?
>
> Yes. Free runs have the same maximum sequence length as paid runs, which is set per model. See [Supported models](https://docs.fireworks.ai/fine-tuning/training-api/serverless.md#supported-models) for each model's limit.

> [accordion] Can I run free and paid runs at the same time?
>
> Yes, even in the same session. The tier is chosen per run. Your free run counts toward your account's overall serverless training quota, and paid runs use the rest of it.

> [accordion] Does the free tier change the model or the results?
>
> No. Free and paid runs use the same model, the same trainers and the same training API. Only scheduling and limits differ.

> [accordion] Is post-training evaluation free?
>
> No. Only rollout sampling from your run's checkpoints while the training run is active is free. Once the training session is deleted or expires, sampling saved checkpoints is billed at paid sampler rates (and base-model sampling without a run checkpoint is always paid). For post-training evaluation, promote your checkpoint and use [Specialized Model Inference (SMI)](https://docs.fireworks.ai/serverless/specialized-model-inference/overview.md) or a [dedicated deployment](https://docs.fireworks.ai/fine-tuning/deploying-loras.md).

> [accordion] How can I deploy my trained model?
>
> Follow [Deploying LoRAs](https://docs.fireworks.ai/fine-tuning/deploying-loras.md) for dedicated deployments, or [Specialized Model Inference](https://docs.fireworks.ai/serverless/specialized-model-inference/overview.md) to serve supported LoRAs on serverless. Deployments and serverless inference bill at normal rates.
