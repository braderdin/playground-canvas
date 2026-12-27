# cloudflare-workers — cron triggers scheduled handler cors headers streaming

- Category: Cloudflare_Edge_R2
- Library ID: /cloudflare/workers-sdk
- Source: Context7 MCP

### Wrangler config schema for cron schedules

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/workers-utils/src/config/environment.ts

The Wrangler configuration type that declares cron schedules: `triggers.crons` is an array of cron expression strings (plus optional Cloudflare event triggers). The schema docs state these are "Definitions that trigger a Worker from a schedule", defaulting to `{crons:[]}` and inheritable per environment. In wrangler.toml/jsonc this is written as `triggers = { crons = ["0 * * * *"] }`.

```typescript
	/**
	 * Definitions that trigger a Worker from a schedule or a Cloudflare event.
	 *
	 * More details about cron triggers: https://developers.cloudflare.com/workers/platform/cron-triggers
	 *
	 * More details about Artifacts events: https://developers.cloudflare.com/artifacts/guides/event-subscriptions/
	 *
	 * For reference, see https://developers.cloudflare.com/workers/wrangler/configuration/#triggers
	 *
	 * @default {crons:[]}
	 * @inheritable
	 */
	triggers: {
		crons?: string[];
		events?: ArtifactsEventTrigger[];
	};
```

--------------------------------

### Modules-format `scheduled()` handler signature

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/wrangler/templates/new-worker-scheduled.ts

Worker template showing how Cron Triggers invoke a worker: the default export exposes an `async scheduled(controller: ScheduledController, env: Env, ctx: ExecutionContext)` handler. `ScheduledController` is the event-object/controller argument (providing `cron`, `scheduledTime`, and `noRetry()`), `env` carries bindings, and `ctx` is the `ExecutionContext`. The header also notes schedules are declared via the Cron trigger in wrangler.toml.

```typescript
export default {
	async scheduled(
		controller: ScheduledController,
		env: Env,
		ctx: ExecutionContext
	): Promise<void> {
		console.log(`Hello World!`);
	},
};
```

--------------------------------

### Cron Trigger (scheduled handler) pattern

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/create-cloudflare/templates/scheduled/ts/src/index.ts

Official create-cloudflare template showing the Cron Trigger pattern: the scheduled handler fires on the interval defined in the wrangler.jsonc triggers configuration and can make outbound requests (here logging a fetch to a Cloudflare API). The fetch handler exists only to test the scheduled handler locally via /__scheduled.

```typescript
/**
 * Welcome to Cloudflare Workers!
 *
 * This is a template for a Scheduled Worker: a Worker that can run on a
 * configurable interval:
 * https://developers.cloudflare.com/workers/platform/triggers/cron-triggers/
 *
 * - Run `npm run dev` in your terminal to start a development server
 * - Run `curl "http://localhost:8787/__scheduled?cron=*+*+*+*+*"` to see your Worker in action
 * - Run `npm run deploy` to publish your Worker
 *
 * Bind resources to your Worker in `wrangler.jsonc`. After adding bindings, a type definition for the
 * `Env` object can be regenerated with `npm run cf-typegen`.
 *
 * Learn more at https://developers.cloudflare.com/workers/
 */

export default {
	async fetch(req) {
		const url = new URL(req.url);
		url.pathname = '/__scheduled';
		url.searchParams.append('cron', '* * * * *');
		return new Response(`To test the scheduled handler, ensure you have used the "--test-scheduled" then try running "curl ${url.href}".`);
	},

	// The scheduled handler is invoked at the interval set in our wrangler.jsonc's
	// [[triggers]] configuration.
	async scheduled(event, env, ctx): Promise<void> {
		// A Cron Trigger can make requests to other endpoints on the Internet,
		// publish to a Queue, query a D1 Database, and much more.
		//
		// We'll keep it simple and make an API call to a Cloudflare API:
		let resp = await fetch('https://api.cloudflare.com/client/v4/ips');
		let wasSuccessful = resp.ok ? 'success' : 'fail';

		// You could store this result in KV, write to a D1 Database, or publish to a Queue.
		// In this template, we'll just log the result:
		console.log(`trigger fired at ${event.cron}: ${wasSuccessful}`);
	},
} satisfies ExportedHandler<Env>;
```

--------------------------------

### dispatchScheduled / handleScheduled — dispatching cron events with a scheduledTime

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/miniflare/src/workers/core/scheduled.ts

Miniflare's core scheduling helper. handleScheduled() parses the `time` (epoch milliseconds, i.e. timezone-independent/UTC) and `cron` query parameters on the local scheduled endpoint into FetcherScheduledOptions, then calls dispatchScheduled(), which invokes the Worker's `scheduled` handler. Those same values surface on the handler's ScheduledController as `scheduledTime` and `cron`.

```typescript
/** Dispatches a scheduled event and returns workerd's structured result. */
export function dispatchScheduled(
	service: Fetcher,
	options: FetcherScheduledOptions
): Promise<FetcherScheduledResult> {
	return service.scheduled(options);
}

export async function handleScheduled(
	params: URLSearchParams,
	service: Fetcher
): Promise<Response> {
	const time = params.get("time");
	const scheduledTime = time ? new Date(parseInt(time)) : undefined;
	const cron = params.get("cron") ?? undefined;
	const format = params.get("format");
	const result = await dispatchScheduled(service, {
		scheduledTime,
		cron,
	});

	if (format === "json") {
		return Response.json(result, {
			status: result.outcome === "ok" ? 200 : 500,
		});
	}

	return new Response(result.outcome, {
		status: result.outcome === "ok" ? 200 : 500,
	});
}
```

--------------------------------

### Define cloudflare.config.ts with bindings, triggers, and exports

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/config/README.md

Example cloudflare.config.ts using defineConfig from cf/config. Shows worker name, compatibilityDate, entrypoint import, a scheduled trigger, kv/secret/text bindings, and a durable object export.

```typescript
import { bindings, defineConfig, exports, triggers } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig((ctx) => ({
	worker: {
		name: "my-worker",
		compatibilityDate: "2026-11-01",
		entrypoint,
		triggers: [triggers.scheduled({ schedule: "0 * * * *" })],
		env: {
			CACHE: bindings.kv(),
			API_TOKEN: bindings.secret(),
			API_ORIGIN: bindings.text(
				ctx.mode === "production"
					? "https://api.example.com"
					: "https://staging.api.example.com"
			),
		},
		exports: {
			Counter: exports.durableObject({ storage: "sqlite" }),
		},
	},
}));
```
