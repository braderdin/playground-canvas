# cloudflare-workers — fetch handler routing kv r2 bindings

- Category: Cloudflare_Edge_R2
- Library ID: /cloudflare/workers-sdk
- Source: Context7 MCP

### Serve assets with getAssetFromKV in ES Modules

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/kv-asset-handler/README.md

Retrieve static assets from KV within an ES module Worker using fetch handler. Catches NotFoundError and MethodNotAllowedError when assets are missing or requested with unsupported methods.

```javascript
import manifestJSON from "__STATIC_CONTENT_MANIFEST";
import {
	getAssetFromKV,
	MethodNotAllowedError,
	NotFoundError,
} from "@cloudflare/kv-asset-handler";

const assetManifest = JSON.parse(manifestJSON);

export default {
	async fetch(request, env, ctx) {
		if (request.url.includes("/docs")) {
			try {
				return await getAssetFromKV(
					{
						request,
						waitUntil(promise) {
							return ctx.waitUntil(promise);
						},
					},
					{
						ASSET_NAMESPACE: env.__STATIC_CONTENT,
						ASSET_MANIFEST: assetManifest,
					}
				);
			} catch (e) {
				if (e instanceof NotFoundError) {
					// ...
				} else if (e instanceof MethodNotAllowedError) {
					// ...
				} else {
					return new Response("An unexpected error occurred", { status: 500 });
				}
			}
		} else return fetch(request);
	},
};
```

--------------------------------

### 📦 kv-r2-caches

Source: https://github.com/cloudflare/workers-sdk/blob/main/fixtures/vitest-plugin-examples/kv-r2-caches/README.md

This Worker makes use of KV and R2 bindings, along with the Cache API. The Worker accepts `GET`/`PUT` requests to `/kv/...` and `/r2/...`. Request URLs are used as keys. `PUT` requests store their body at the corresponding key. `GET` requests read the value at the key. R2 reads are cached using the Cache API.

| Test                          | Overview                                    |
| ----------------------------- | ------------------------------------------- |
| [kv.test.ts](test/kv.test.ts) | Integration tests for KV endpoints          |
| [r2.test.ts](test/r2.test.ts) | Integration and unit tests for R2 endpoints |

--------------------------------

### Configure R2 bucket bindings for Worker

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/turbo-r2-archive/README.md

Defines the R2 bucket bindings for artifact archiving in the Worker configuration. The binding name R2_ARTIFACT_ARCHIVE is accessed within Worker code as env.R2_ARTIFACT_ARCHIVE.

```jsonc
{
	"r2_buckets": [
		{
			"binding": "R2_ARTIFACT_ARCHIVE", // The binding name for the bucket, used in the Worker i.e. env.R2_ARTIFACT_ARCHIVE.get(<key>)
			"bucket_name": "turbo-cache", // bucket name when looking for objects in dashboard
			"preview_bucket_name": "turbo-cache-preview",
		},
	],
}
```

--------------------------------

### Pass ASSET_NAMESPACE in ES Modules format

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/kv-asset-handler/README.md

Supplies the KV namespace binding from the environment object to getAssetFromKV. Required when authoring Cloudflare Workers in ES Modules format.

```javascript
return getAssetFromKV(
	{
		request,
		waitUntil(promise) {
			return ctx.waitUntil(promise);
		},
	},
	{
		ASSET_NAMESPACE: env.__STATIC_CONTENT,
	}
);
```

--------------------------------

### Delegate requests from Worker fetch handler to legacy Pages Functions

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/pages-functions/README.md

Imports the compiled Pages Functions handler to serve unmigrated routes while directly handling new endpoints in the Worker. Pages Functions middleware does not execute for routes handled directly by the Worker.

```javascript
import legacyPagesFunctions from "../dist/pages-functions/index.js";

export default {
	async fetch(request, env, ctx) {
		const url = new URL(request.url);

		if (url.pathname === "/api/new-route") {
			return new Response("Handled by the Worker");
		}

		return legacyPagesFunctions.fetch(request, env, ctx);
	},
};
```
