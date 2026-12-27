# cloudflare-workers-ai — env.AI.run text generation embeddings image

- Category: IDE_Cloud_Serverless_Billing
- Library ID: /websites/developers_cloudflare_workers-ai
- Source: Context7 MCP

### Image and Video Embedding with @cf/google/embeddinggemma-2 in TypeScript

Source: https://developers.cloudflare.com/workers-ai/models/embeddinggemma-2/

Generates embeddings from text, image, and video inputs. Media must be sent as base64 data URIs. Each conversation in the messages array produces one embedding, and all embeddings share one vector space for direct comparison.

```TypeScript
export interface Env {
	AI: Ai;
}

// Media must be sent as base64 data URIs.
async function toDataUri(url: string, mimeType: string): Promise<string> {
	const bytes = new Uint8Array(await (await fetch(url)).arrayBuffer());
	let binary = "";
	for (const byte of bytes) binary += String.fromCharCode(byte);
	return `data:${mimeType};base64,${btoa(binary)}`;
}

export default {
	async fetch(request, env): Promise<Response> {
		const image = await toDataUri("https://example.com/shoe.png", "image/png");
		const video = await toDataUri("https://example.com/grip-test.mp4", "video/mp4");

		// Each conversation in the array produces one embedding.
		const response = await env.AI.run("@cf/google/embeddinggemma-2", {
			messages: [
				// Text, an image, and a video combined into a single embedding
				[
					{
						role: "user",
						content: [
							{ type: "text", text: "Waterproof running shoes." },
							{ type: "image_url", image_url: { url: image } },
							{ type: "video_url", video_url: { url: video } },
						],
					},
				],
				// A text query to compare against
				[
					{
						role: "user",
						content: "task: search result | query: waterproof shoes for trail running",
					},
				],
			],
		});

		// Both embeddings share one vector space, so you can compare them directly.
		return Response.json(response);
	},
} satisfies ExportedHandler<Env>;
```

--------------------------------

### Run bge-m3 embeddings with Workers AI (TypeScript)

Source: https://developers.cloudflare.com/workers-ai/models/bge-m3/

Uses the Workers AI binding to generate embeddings for an array of strings. The text field can be a string or array of strings. Returns the embeddings as a JSON response.

```ts
export interface Env {
  AI: Ai;
}

export default {
  async fetch(request, env): Promise<Response> {

    // Can be a string or array of strings]
    const stories = [
      "This is a story about an orange cloud",
      "This is a story about a llama",
      "This is a story about a hugging emoji",
    ];

    const embeddings = await env.AI.run(
      "@cf/baai/bge-m3",
      {
        text: stories,
      }
    );

    return Response.json(embeddings);
  },
} satisfies ExportedHandler<Env>;
```

--------------------------------

### Usage > Images and video

Source: https://developers.cloudflare.com/workers-ai/models/embeddinggemma-2/

### Images and video

```ts
export interface Env {
	AI: Ai;
}

// Media must be sent as base64 data URIs.
async function toDataUri(url: string, mimeType: string): Promise<string> {
	const bytes = new Uint8Array(await (await fetch(url)).arrayBuffer());
	let binary = "";
	for (const byte of bytes) binary += String.fromCharCode(byte);
	return `data:${mimeType};base64,${btoa(binary)}`;
}

export default {
	async fetch(request, env): Promise<Response> {
		const image = await toDataUri("https://example.com/shoe.png", "image/png");
		const video = await toDataUri("https://example.com/grip-test.mp4", "video/mp4");

		// Each conversation in the array produces one embedding.
		const response = await env.AI.run("@cf/google/embeddinggemma-2", {
			messages: [
				// Text, an image, and a video combined into a single embedding
				[
					{
						role: "user",
						content: [
							{ type: "text", text: "Waterproof running shoes." },
							{ type: "image_url", image_url: { url: image } },
							{ type: "video_url", video_url: { url: video } },
						],
					},
				],
				// A text query to compare against
				[
					{
						role: "user",
						content: "task: search result | query: waterproof shoes for trail running",
					},
				],
			],
		});

		// Both embeddings share one vector space, so you can compare them directly.
		return Response.json(response);
	},
} satisfies ExportedHandler<Env>;
```

--------------------------------

### Text Embedding with @cf/google/embeddinggemma-2 in TypeScript

Source: https://developers.cloudflare.com/workers-ai/models/embeddinggemma-2/

Runs the model on text inputs to produce 768-dimensional embeddings. Prefix queries and documents with task instructions for better retrieval quality. The response.data[i].embedding is a 768-dimensional vector.

```TypeScript
export interface Env {
	AI: Ai;
}

export default {
	async fetch(request, env): Promise<Response> {
		// Prefix queries and documents with task instructions for better retrieval quality.
		const response = await env.AI.run("@cf/google/embeddinggemma-2", {
			input: [
				"task: search result | query: waterproof shoes for trail running",
				"title: Trail Runner X | text: Waterproof running shoes with a breathable mesh upper.",
				"title: City Sneaker | text: Lightweight canvas sneakers for everyday wear.",
			],
		});

		// response.data[i].embedding is a 768-dimensional vector
		return Response.json(response);
	},
} satisfies ExportedHandler<Env>;
```

--------------------------------

### Run embeddinggemma-300m with Workers AI (TypeScript)

Source: https://developers.cloudflare.com/workers-ai/models/embeddinggemma-300m/

Use the Workers AI binding in a Cloudflare Worker to generate embeddings for an array of strings. The model ID is @cf/google/embeddinggemma-300m and the input text can be a string or array of strings.

```ts
export interface Env {
  AI: Ai;
}

export default {
  async fetch(request, env): Promise<Response> {

    // Can be a string or array of strings]
    const stories = [
      "This is a story about an orange cloud",
      "This is a story about a llama",
      "This is a story about a hugging emoji",
    ];

    const embeddings = await env.AI.run(
      "@cf/google/embeddinggemma-300m",
      {
        text: stories,
      }
    );

    return Response.json(embeddings);
  },
} satisfies ExportedHandler<Env>;
```
