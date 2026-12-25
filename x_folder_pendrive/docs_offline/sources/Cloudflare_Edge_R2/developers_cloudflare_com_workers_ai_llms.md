# Reference: developers_cloudflare_com_workers_ai_llms
> Source: https://developers.cloudflare.com/workers-ai/llms.txt | Category: Cloudflare_Edge_R2

# Workers AI

Run AI models in Workers, Pages, or via API

> Links below point directly to Markdown versions of each page. Any page can also be retrieved as Markdown by sending an `Accept: text/markdown` header to the page's URL without the `index.md` suffix (for example, `curl -H "Accept: text/markdown" https://developers.cloudflare.com/workers-ai/`).
>
> For other Cloudflare products, see the [Cloudflare documentation directory](https://developers.cloudflare.com/llms.txt).

## Overview

- [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/index.md): Run machine learning models, powered by serverless GPUs, on Cloudflare's global network.

## Getting started

- [Getting started](https://developers.cloudflare.com/workers-ai/get-started/index.md): Set up your first Workers AI project using the dashboard, CLI, or REST API.
- [Dashboard](https://developers.cloudflare.com/workers-ai/get-started/dashboard/index.md): Create and deploy a Workers AI application using the Cloudflare dashboard.
- [REST API](https://developers.cloudflare.com/workers-ai/get-started/rest-api/index.md): Use the Cloudflare Workers AI REST API to deploy a large language model (LLM).
- [Workers Bindings](https://developers.cloudflare.com/workers-ai/get-started/workers-wrangler/index.md): Deploy your first Cloudflare Workers AI project using the CLI.

## Concepts

- [Decision models](https://developers.cloudflare.com/workers-ai/concepts/decision-models/index.md): Learn how decision models like Clef evaluate inputs against typed questions, which decision models are available in the catalog, and how to interpret their answers.
- [Extraction models](https://developers.cloudflare.com/workers-ai/concepts/extraction-models/index.md): Understand how extraction models extract, compute, estimate, and forecast typed values, and how to interpret their results.

## Workers AI Models

- [Workers AI Models](https://developers.cloudflare.com/workers-ai/models/index.md): Browse the catalog of machine learning models available on Workers AI.
- [@cf/ai4bharat/indictrans2-en-indic-1B](https://developers.cloudflare.com/workers-ai/models/indictrans2-en-indic-1B/index.md): IndicTrans2 is the first open-source transformer-based multilingual NMT model that supports high-quality translations across all the 22 scheduled Indic languages
- [@cf/aisingapore/gemma-sea-lion-v4-27b-it](https://developers.cloudflare.com/workers-ai/models/gemma-sea-lion-v4-27b-it/index.md): SEA-LION stands for Southeast Asian Languages In One Network, which is a collection of Large Language Models (LLMs) which have been pretrained and instruct-tuned for the Southeast Asia (SEA) region.
- [@cf/baai/bge-base-en-v1.5](https://developers.cloudflare.com/workers-ai/models/bge-base-en-v1.5/index.md): BAAI general embedding (Base) model that transforms any given text into a 768-dimensional vector
- [@cf/baai/bge-large-en-v1.5](https://developers.cloudflare.com/workers-ai/models/bge-large-en-v1.5/index.md): BAAI general embedding (Large) model that transforms any given text into a 1024-dimensional vector
- [@cf/baai/bge-m3](https://developers.cloudflare.com/workers-ai/models/bge-m3/index.md): Multi-Functionality, Multi-Linguality, and Multi-Granularity embeddings model.
- [@cf/baai/bge-reranker-base](https://developers.cloudflare.com/workers-ai/models/bge-reranker-base/index.md): Different from embedding model, reranker uses question and document as input and directly output similarity instead of embedding. You can get a relevance score by inputting query and passage to the reranker. And the score can be mapped to a float value in [0,1] by sigmoid function.
- [@cf/baai/bge-reranker-base-v2](https://developers.cloudflare.com/workers-ai/models/bge-reranker-base-v2/index.md): Different from embedding model, reranker uses question and document as input and directly output similarity instead of embedding. You can get a relevance score by inputting query and passage to the reranker. And the score can be mapped to a float value in [0,1] by sigmoid function.
- [@cf/baai/bge-small-en-v1.5](https://developers.cloudflare.com/workers-ai/models/bge-small-en-v1.5/index.md): BAAI general embedding (Small) model that transforms any given text into a 384-dimensional vector
- [@cf/black-forest-labs/flux-1-schnell](https://developers.cloudflare.com/workers-ai/models/flux-1-schnell/index.md): FLUX.1 [schnell] is a 12 billion parameter rectified flow transformer capable of generating images from text descriptions.
- [@cf/black-forest-labs/flux-2-dev](https://developers.cloudflare.com/workers-ai/models/flux-2-dev/index.md): FLUX.2 [dev] is an image model from Black Forest Labs where you can generate highly realistic and detailed images, with multi-reference support.
- [@cf/black-forest-labs/flux-2-klein-4b](https://developers.cloudflare.com/workers-ai/models/flux-2-klein-4b/index.md): FLUX.2 [klein] is an ultra-fast, distilled image model. It unifies image generation and editing in a single model, delivering state-of-the-art quality enabling interactive workflows, real-time previews, and latency-critical applications.
- [@cf/black-forest-labs/flux-2-klein-9b](https://developers.cloudflare.com/workers-ai/models/flux-2-klein-9b/index.md): FLUX.2 [klein] 9B is a 9 billion parameter model that can generate images from text descriptions and supports multi-reference editing capabilities.
- [@cf/cloudflare/clairic](https://developers.cloudflare.com/workers-ai/models/clairic/index.md): Clairic is a System One-style model that can extract, compute, estimate, and forecast values from inputs. It is strongly typed and outputs confidence scores and probabilities against its outputs. This model is in preview from the Cloudflare Workers AI team.
- [@cf/cloudflare/clairic-flash](https://developers.cloudflare.com/workers-ai/models/clairic-flash/index.md): Clairic is a System One-style model that can extract, compute, estimate, and forecast values from inputs. It is strongly typed and outputs confidence scores and probabilities against its outputs. This model is in early research preview from the Cloudflare Workers AI team.
- [@cf/cloudflare/clef](https://developers.cloudflare.com/workers-ai/models/clef/index.md): Clef is a 27B multimodal decision model that turns a state and a schema of typed questions into decisions. It reads the state as text, JSON, images, or video, and returns a probability for every allowed option of every question.
- [@cf/cloudflare/clef-2](https://developers.cloudflare.com/workers-ai/models/clef-2/index.md): Clef 2 is Cloudflare's most accurate multimodal decision model. It turns a state and a schema of typed questions into decisions. It reads the state as text, JSON, or up to 32 images, and returns a probability for every allowed option of every question.
- [@cf/cloudflare/clef-flash](https://developers.cloudflare.com/workers-ai/models/clef-flash/index.md): Clef-flash is a fast 9B multimodal decision model that turns a state and a schema of typed questions into decisions. It reads the state as text, JSON, images, or video, and returns a probability for every allowed option of every question.
- [@cf/cloudflare/clef-omni](https://developers.cloudflare.com/workers-ai/models/clef-omni/index.md): Clef-omni is a multimodal decision model built on a 30B-parameter mixture-of-experts (3B active) backbone. It turns a state and a schema of typed questions into decisions, reads the state as text, JSON, images, audio, or video, and returns a probability for every allowed option of every question.
- [@cf/daily-co/phonellm-mini-alpha-2](https://developers.cloudflare.com/workers-ai/models/phonellm-mini-alpha-2/index.md): PhoneLLM is an open model tuned for voice agents. The model is based on Nemotron Nano 30B base capabilities and excels at typical voice agent tasks with thinking disabled.
- [@cf/deepgram/aura-1](https://developers.cloudflare.com/workers-ai/models/aura-1/index.md): Aura is a context-aware text-to-speech (TTS) model that applies natural pacing, expressiveness, and fillers based on the context of the provided text. The quality of your text input directly impacts the naturalness of the audio output.
- [@cf/deepgram/aura-2-en](https://developers.cloudflare.com/workers-ai/models/aura-2-en/index.md): Aura-2 is a context-aware text-to-speech (TTS) model that applies natural pacing, expressiveness, and fillers based on the context of the provided text. The quality of your text input directly impacts the naturalness of the audio output.
- [@cf/deepgram/aura-2-es](https://developers.cloudflare.com/workers-ai/models/aura-2-es/index.md): Aura-2 is a context-aware text-to-speech (TTS) model that applies natural pacing, expressiveness, and fillers based on the context of the provided text. The quality of your text input directly impacts the naturalness of the audio output.
- [@cf/deepgram/flux](https://developers.cloudflare.com/workers-ai/models/flux/index.md): Flux is the first conversational speech recognition model built specifically for voice agents.
- [@cf/deepgram/nova-3](https://developers.cloudflare.com/workers-ai/models/nova-3/index.md): Transcribe audio using Deepgram’s speech-to-text model
- [@cf/deepseek-ai/deepseek-v4.1-flash-1017](https://developers.cloudflare.com/workers-ai/models/deepseek-v4.1-flash-1017/index.md): We introduce DeepSeek-V4.1-Flash, a multimodal Mixture-of-Experts (MoE) model with 552B backbone parameters and support for contexts of up to one million tokens. The model natively processes images and text, and generates text autoregressively.
- [@cf/deepseek-ai/deepseek-v4.1-flash-1214](https://developers.cloudflare.com/workers-ai/models/deepseek-v4.1-flash-1214/index.md): We introduce DeepSeek-V4.1-Flash, a multimodal Mixture-of-Experts (MoE) model with 552B backbone parameters and support for contexts of up to one million tokens. The model natively processes images and text, and generates text autoregressively.
- [@cf/google/embeddinggemma-2](https://developers.cloudflare.com/workers-ai/models/embeddinggemma-2/index.md): EmbeddingGemma 2 is an open multimodal embedding model built by Google DeepMind which maps text (incl. code), images, video, and audio inputs—and combinations thereof—into a single, unified 768-dimensional vector space.
- [@cf/google/gemma-4-26b-a4b-it](https://developers.cloudflare.com/workers-ai/models/gemma-4-26b-a4b-it/index.md): Gemma 4 is Google's most intelligent family of open models, built from Gemini 3 research to maximize intelligence-per-parameter.
- [@cf/huggingface/distilbert-sst-2-int8](https://developers.cloudflare.com/workers-ai/models/distilbert-sst-2-int8/index.md): Distilled BERT model that was finetuned on SST-2 for sentiment classification
- [@cf/ibm-granite/granite-4.0-h-micro](https://developers.cloudflare.com/workers-ai/models/granite-4.0-h-micro/index.md): Granite 4.0 instruct models deliver strong performance across benchmarks, achieving industry-leading results in key agentic tasks like instruction following and function calling. These efficiencies make the models well-suited for a wide range of use cases like retrieval-augmented generation (RAG), multi-agent workflows, and edge deployments.
- [@cf/leonardo/lucid-origin](https://developers.cloudflare.com/workers-ai/models/lucid-origin/index.md): Lucid Origin from Leonardo.AI is their most adaptable and prompt-responsive model to date. Whether you're generating images with sharp graphic design, stunning full-HD renders, or highly specific creative direction, it adheres closely to your prompts, renders text with accuracy, and supports a wide array of visual styles and aesthetics – from stylized concept art to crisp product mockups.
- [@cf/leonardo/phoenix-1.0](https://developers.cloudflare.com/workers-ai/models/phoenix-1.0/index.md): Phoenix 1.0 is a model by Leonardo.Ai that generates images with exceptional prompt adherence and coherent text.
- [@cf/meta/llama-3.2-11b-vision-instruct](https://developers.cloudflare.com/workers-ai/models/llama-3.2-11b-vision-instruct/index.md): The Llama 3.2-Vision instruction-tuned models are optimized for visual recognition, image reasoning, captioning, and answering general questions about an image.
- [@cf/meta/llama-3.3-70b-instruct-fp8-fast](https://developers.cloudflare.com/workers-ai/models/llama-3.3-70b-instruct-fp8-fast/index.md): Llama 3.3 70B quantized to fp8 precision, optimized to be faster.
- [@cf/meta/llama-4-scout-17b-16e-instruct](https://developers.cloudflare.com/workers-ai/models/llama-4-scout-17b-16e-instruct/index.md): Meta's Llama 4 Scout is a 17 billion parameter model with 16 experts that is natively multimodal. These models leverage a mixture-of-experts architecture to offer industry-leading performance in text and image understanding.
- [@cf/meta/llama-guard-3-8b](https://developers.cloudflare.com/workers-ai/models/llama-guard-3-8b/index.md): Llama Guard 3 is a Llama-3.1-8B pretrained model, fine-tuned for content safety classification. Similar to previous versions, it can be used to classify content in both LLM inputs (prompt classification) and in LLM responses (response classification). It acts as an LLM – it generates text in its output that indicates whether a given prompt or response is safe or unsafe, and if unsafe, it also lists the content categories violated.
- [@cf/meta/m2m100-1.2b](https://developers.cloudflare.com/workers-ai/models/m2m100-1.2b/index.md): Multilingual encoder-decoder (seq-to-seq) model trained for Many-to-Many multilingual translation
- [@cf/microsoft/resnet-50](https://developers.cloudflare.com/workers-ai/models/resnet-50/index.md): 50 layers deep image classification CNN trained on more than 1M images from ImageNet
- [@cf/mistral/mistral-7b-instruct-v0.2-lora](https://developers.cloudflare.com/workers-ai/models/mistral-7b-instruct-v0.2-lora/index.md): The Mistral-7B-Instruct-v0.2 Large Language Model (LLM) is an instruct fine-tuned version of the Mistral-7B-v0.2.
- [@cf/mistralai/mistral-small-3.1-24b-instruct](https://developers.cloudflare.com/workers-ai/models/mistral-small-3.1-24b-instruct/index.md): Building upon Mistral Small 3 (2501), Mistral Small 3.1 (2503) adds state-of-the-art vision understanding and enhances long context capabilities up to 128k tokens without compromising text performance. With 24 billion parameters, this model achieves top-tier capabilities in both text and vision tasks.
- [@cf/moondream/moondream3.1-9B-A2B](https://developers.cloudflare.com/workers-ai/models/moondream3.1-9B-A2B/index.md): Moondream 3 is a fast, efficient 9B mixture-of-experts vision language model (2B active parameters) that delivers frontier-level visual reasoning for tasks like object detection, pointing, OCR, and structured output.
- [@cf/openai/gpt-oss-120b](https://developers.cloudflare.com/workers-ai/models/gpt-oss-120b/index.md): OpenAI’s open-weight models designed for powerful reasoning, agentic tasks, and versatile developer use cases – gpt-oss-120b is for production, general purpose, high reasoning use-cases.
- [@cf/openai/gpt-oss-20b](https://developers.cloudflare.com/workers-ai/models/gpt-oss-20b/index.md): OpenAI’s open-weight models designed for powerful reasoning, agentic tasks, and versatile developer use cases – gpt-oss-20b is for lower latency, and local or specialized use-cases.
- [@cf/openai/whisper](https://developers.cloudflare.com/workers-ai/models/whisper/index.md): Whisper is a general-purpose speech recognition model. It is trained on a large dataset of diverse audio and is also a multitasking model that can perform multilingual speech recognition, speech translation, and language identification.
- [@cf/openai/whisper-large-v3-turbo](https://developers.cloudflare.com/workers-ai/models/whisper-large-v3-turbo/index.md): Whisper is a pre-trained model for automatic speech recognition (ASR) and speech translation.
- [@cf/pfnet/plamo-embedding-1b](https://developers.cloudflare.com/workers-ai/models/plamo-embedding-1b/index.md): PLaMo-Embedding-1B is a Japanese text embedding model developed by Preferred Networks, Inc. It can convert Japanese text input into numerical vectors and can be used for a wide range of applications, including information retrieval, text classification, and clustering.
- [@cf/pipecat-ai/smart-turn-v2](https://developers.cloudflare.com/workers-ai/models/smart-turn-v2/index.md): An open source, community-driven, native audio turn detection model in 2nd version
- [@cf/qwen/qwen2.5-coder-32b-instruct](https://developers.cloudflare.com/workers-ai/models/qwen2.5-coder-32b-instruct/index.md): Qwen2.5-Coder is the latest series of Code-Specific Qwen large language models (formerly known as CodeQwen). As of now, Qwen2.5-Coder has covered six mainstream model sizes, 0.5, 1.5, 3, 7, 14, 32 billion parameters, to meet the needs of different developers. Qwen2.5-Coder brings the following improvements upon CodeQwen1.5:
- [@cf/qwen/qwen3-embedding-0.6b](https://developers.cloudflare.com/workers-ai/models/qwen3-embedding-0.6b/index.md): The Qwen3 Embedding model series is the latest proprietary model of the Qwen family, specifically designed for text embedding and ranking tasks.
- [@cf/qwen/qwen3.8-27b](https://developers.cloudflare.com/workers-ai/models/qwen3.8-27b/index.md): Qwen 3.8 27B is a 27-billion-parameter instruction-tuned language model from Alibaba's Qwen family, designed for vision, efficient general-purpose text generation and agentic workloads.
- [@cf/swiss-ai/apertus-v1.5-8b](https://developers.cloudflare.com/workers-ai/models/apertus-v1.5-8b/index.md): Apertus 1.5 is an 8B parameter language model designed to advance the state of multilingual, multimodal, fully open, and transparent AI. The models support a wide range of languages, handle contexts of up to 262,144 tokens, and it uses only fully open training data whilst delivering performance comparable to other models of similar size. For access, please fill out this form: https://forms.gle/kgvmkr6ucHN3xNuH6
- [@cf/thinkingmachines/inkling-2-small](https://developers.cloudflare.com/workers-ai/models/inkling-2-small/index.md): Inkling 2 Small is a multimodal Mixture-of-Experts model from Thinking Machines Lab with 594B total and 18B active parameters and up to 1M tokens of context. It accepts text and image inputs and generates text, with built-in reasoning and tool calling.
- [@cf/utter-project/eurollm-9b-it](https://developers.cloudflare.com/workers-ai/models/eurollm-9b-it/index.md): EuroLLM-9B is a 9B parameter model trained on 4 trillion tokens divided across the considered languages and several data sources: Web data, parallel data (en-xx and xx-en), and high-quality datasets. For access, please fill out this form: https://forms.gle/kgvmkr6ucHN3xNuH6
- [@cf/zai-org/glm-4.7-flash](https://developers.cloudflare.com/workers-ai/models/glm-4.7-flash/index.md): GLM-4.7-Flash is a fast and efficient multilingual text generation model with a 131,072 token context window. Optimized for dialogue, instruction-following, and multi-turn tool calling across 100+ languages.
- [@cf/zai-org/glm-5.3](https://developers.cloudflare.com/workers-ai/models/glm-5.3/index.md): GLM-5.3 is Z.ai's flagship agentic coding model, pairing a 1M-token context window with reasoning, function calling, and structured outputs to power multi-step, tool-driven development workflows.

## Configuration

- [Vercel AI SDK](https://developers.cloudflare.com/workers-ai/configuration/ai-sdk/index.md): Use Workers AI models with the AI SDK through createAI from agents/models/ai-sdk.
- [Workers Bindings](https://developers.cloudflare.com/workers-ai/configuration/bindings/index.md): Create an AI binding to connect your Cloudflare Worker to Workers AI.
- [Hugging Face Chat UI](https://developers.cloudflare.com/workers-ai/configuration/hugging-face-chat-ui/index.md): Connect Workers AI models to Hugging Face's open-source Chat UI interface.
- [OpenAI compatible API endpoints](https://developers.cloudflare.com/workers-ai/configuration/open-ai-compatibility/index.md): Use the OpenAI SDK with Workers AI Chat Completions, embeddings, and supported GPT-OSS Responses requests.
- [Pi AI](https://developers.cloudflare.com/workers-ai/configuration/pi-ai/index.md): Use Workers AI models with Pi AI through createAI from agents/models/pi-ai.

## Features

- [Asynchronous Batch API](https://developers.cloudflare.com/workers-ai/features/batch-api/index.md): Queue large inference workloads for asynchronous processing with the Workers AI Batch API.
- [REST API](https://developers.cloudflare.com/workers-ai/features/batch-api/rest-api/index.md): Send and retrieve batch inference requests using the Workers AI REST API.
- [Workers Binding](https://developers.cloudflare.com/workers-ai/features/batch-api/workers-binding/index.md): Send and retrieve batch inference requests using a Workers AI binding.
- [Fine-tunes](https://developers.cloudflare.com/workers-ai/features/fine-tunes/index.md): Run fine-tuned inference on Workers AI using LoRA adapters.
- [Using LoRA adapters](https://developers.cloudflare.com/workers-ai/features/fine-tunes/loras/index.md): Upload and use LoRA adapters to get fine-tuned inference on Workers AI.
- [Public LoRA adapters](https://developers.cloudflare.com/workers-ai/features/fine-tunes/public-loras/index.md): Cloudflare offers a few public LoRA adapters that are immediately ready for use.
- [Function calling](https://developers.cloudflare.com/workers-ai/features/function-calling/index.md): Enable Workers AI models to execute functions and interact with external APIs.
- [Embedded](https://developers.cloudflare.com/workers-ai/features/function-calling/embedded/index.md): Execute function code alongside inference calls using Workers AI embedded function calling.
- [API Reference](https://developers.cloudflare.com/workers-ai/features/function-calling/embedded/api-reference/index.md): Reference for the runWithTools and autoTrimTools methods in embedded function calling.
- [Use fetch() handler](https://developers.cloudflare.com/workers-ai/features/function-calling/embedded/examples/fetch/index.md): Learn how to use the fetch() handler in Cloudflare Workers AI to enable LLMs to perform API calls, like retrieving a 5-day weather forecast using function calling.
- [Use KV API](https://developers.cloudflare.com/workers-ai/features/function-calling/embedded/examples/kv/index.md): Learn how to use Cloudflare Workers AI to interact with KV storage, enabling persistent data handling with embedded function calling in a few lines of code.
- [Tools based on OpenAPI Spec](https://developers.cloudflare.com/workers-ai/features/function-calling/embedded/examples/openapi/index.md): Generate Workers AI function calling tools from an OpenAPI specification using the ai-utils package.
- [Get Started](https://developers.cloudflare.com/workers-ai/features/function-calling/embedded/get-started/index.md): Set up and deploy your first Workers AI project with embedded function calling.
- [Troubleshooting](https://developers.cloudflare.com/workers-ai/features/function-calling/embedded/troubleshooting/index.md): Debug and resolve common issues with Workers AI embedded function calling.
- [Traditional](https://developers.cloudflare.com/workers-ai/features/function-calling/traditional/index.md): Define tools and schemas for industry-standard function calling with Workers AI models.
- [JSON Mode](https://developers.cloudflare.com/workers-ai/features/json-mode/index.md): Force Workers AI text generation models to return valid JSON output using response_format or JSON schemas.
- [Markdown Conversion](https://developers.cloudflare.com/workers-ai/features/markdown-conversion/index.md): Convert documents in multiple formats to Markdown using the Workers AI toMarkdown method.
- [Conversion Options](https://developers.cloudflare.com/workers-ai/features/markdown-conversion/conversion-options/index.md): Configure per-format options for Workers AI Markdown Conversion, including HTML and image settings.
- [How it works](https://developers.cloudflare.com/workers-ai/features/markdown-conversion/how-it-works/index.md): Learn how Workers AI pre-processes and converts HTML, images, and other files to Markdown.
- [Supported Formats](https://developers.cloudflare.com/workers-ai/features/markdown-conversion/supported-formats/index.md): View the list of file formats supported by Workers AI Markdown Conversion.
- [Workers Binding](https://developers.cloudflare.com/workers-ai/features/markdown-conversion/usage/binding/index.md): Convert documents to Markdown using the Workers AI binding and toMarkdown method.
- [REST API](https://developers.cloudflare.com/workers-ai/features/markdown-conversion/usage/rest-api/index.md): Convert documents to Markdown using the Workers AI REST API endpoint.
- [Prompt caching](https://developers.cloudflare.com/workers-ai/features/prompt-caching/index.md): Use prefix caching and the x-session-affinity header to reduce latency and inference costs on Workers AI.
- [Prompting](https://developers.cloudflare.com/workers-ai/features/prompting/index.md): Structure prompts for Workers AI text generation models using system, user, and assistant message roles.
- [Reject busy requests](https://developers.cloudflare.com/workers-ai/features/reject-if-busy/index.md): Fail synchronous inference requests when capacity is unavailable.

## Guides

- [Agents](https://developers.cloudflare.com/agents/index.md): Build AI-powered Agents on Cloudflare
- [Demos and architectures](https://developers.cloudflare.com/workers-ai/guides/demos-architectures/index.md): Explore demo applications and reference architectures built with Workers AI.
- [Tutorials](https://developers.cloudflare.com/workers-ai/guides/tutorials/index.md): Step-by-step Workers AI tutorials for building AI-powered applications on Cloudflare.
- [Build a Retrieval Augmented Generation (RAG) AI](https://developers.cloudflare.com/workers-ai/guides/tutorials/build-a-retrieval-augmented-generation-ai/index.md): Build your first AI app with Cloudflare AI. This guide uses Workers AI, Vectorize, D1, and Cloudflare Workers.
- [Whisper-large-v3-turbo with Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/guides/tutorials/build-a-workers-ai-whisper-with-chunking/index.md): Learn how to transcribe large audio files using Workers AI.
- [Explore Code Generation Using DeepSeek Coder Models](https://developers.cloudflare.com/workers-ai/guides/tutorials/explore-code-generation-using-deepseek-coder-models/index.md): Explore how you can use AI models to generate code and work more efficiently.
- [Explore Workers AI Models Using a Jupyter Notebook](https://developers.cloudflare.com/workers-ai/guides/tutorials/explore-workers-ai-models-using-a-jupyter-notebook/index.md): This Jupyter notebook explores various models (including Whisper, Distilled BERT, LLaVA, and Google Gemma 4) using Python and the requests library.
- [Fine Tune Models With AutoTrain from HuggingFace](https://developers.cloudflare.com/workers-ai/guides/tutorials/fine-tune-models-with-autotrain/index.md): Fine-tuning AI models with LoRA adapters on Workers AI allows adding custom training data, like for LLM finetuning.
- [Choose the Right Text Generation Model](https://developers.cloudflare.com/workers-ai/guides/tutorials/how-to-choose-the-right-text-generation-model/index.md): There's a wide range of text generation models available through Workers AI. In an effort to aid you in your journey of finding the right model, this notebook will help you get to know your options in a speed dating type of scenario.
- [Build an AI Image Generator Playground (Part 1)](https://developers.cloudflare.com/workers-ai/guides/tutorials/image-generation-playground/image-generator-flux/index.md): The new flux models on Workers AI are our most powerful text-to-image AI models yet. Using Workers AI, you can get access to the best models in the industry without having to worry about inference, ops, or deployment.
- [Add New AI Models to your Playground (Part 2)](https://developers.cloudflare.com/workers-ai/guides/tutorials/image-generation-playground/image-generator-flux-newmodels/index.md): In part 2, Kristian expands upon the existing environment built in part 1, by showing you how to integrate new AI models and introduce new parameters that allow you to customize how images are generated.
- [Store and Catalog AI Generated Images with R2 (Part 3)](https://developers.cloudflare.com/workers-ai/guides/tutorials/image-generation-playground/image-generator-store-and-catalog/index.md): In the final part of the AI Image Playground series, Kristian teaches how to utilize Cloudflare's R2 object storage.
- [Llama 3.2 11B Vision Instruct model on Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/guides/tutorials/llama-vision-tutorial/index.md): Learn how to use the Llama 3.2 11B Vision Instruct model on Cloudflare Workers AI.
- [Using BigQuery with Workers AI](https://developers.cloudflare.com/workers-ai/guides/tutorials/using-bigquery-with-workers-ai/index.md): Learn how to ingest data stored outside of Cloudflare as an input to Workers AI models.

## Platform

- [AI Gateway](https://developers.cloudflare.com/ai-gateway/index.md): Route Workers AI through a unified control layer for observability, billing, caching, security, and routing.
- [Data usage](https://developers.cloudflare.com/workers-ai/platform/data-usage/index.md): How Cloudflare handles your data, inputs, and outputs when using Workers AI.
- [Errors](https://developers.cloudflare.com/workers-ai/platform/errors/index.md): Reference table of Workers AI error codes, HTTP statuses, and descriptions.
- [Event subscriptions](https://developers.cloudflare.com/workers-ai/platform/event-subscriptions/index.md): Subscribe to Workers AI events using Cloudflare Queues for asynchronous processing.
- [Glossary](https://developers.cloudflare.com/workers-ai/platform/glossary/index.md): Definitions of key terms used in the Workers AI documentation.
- [Limits](https://developers.cloudflare.com/workers-ai/platform/limits/index.md): Rate limits for Workers AI inference requests, organized by task type and model.
- [Pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/index.md): Workers AI pricing is based on Neurons, with a free daily allocation and per-model rates.
- [Choose a data or storage product](https://developers.cloudflare.com/workers/platform/storage-options/index.md): Compare Cloudflare storage products to use alongside Workers AI.

## Agents

- [Agents](https://developers.cloudflare.com/agents/index.md): Build AI assistants that perform complex tasks using Workers AI and the Cloudflare Agents SDK.

## REST API reference

- [REST API reference](https://developers.cloudflare.com/api/resources/ai/methods/run/index.md): Run Workers AI inference models programmatically using the Cloudflare REST API.

## Changelog

- [Changelog](https://developers.cloudflare.com/workers-ai/changelog/index.md): Review recent changes to Cloudflare Workers AI.
