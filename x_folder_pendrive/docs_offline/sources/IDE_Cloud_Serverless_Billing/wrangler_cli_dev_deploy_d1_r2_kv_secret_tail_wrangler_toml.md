# wrangler — cli dev deploy d1 r2 kv secret tail wrangler.toml

- Category: IDE_Cloud_Serverless_Billing
- Library ID: /cloudflare/workers-sdk
- Source: Context7 MCP

### wrangler CLI root help: login, deploy, tail, secret, d1, r2

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/wrangler/src/__tests__/index.test.ts

Top-level `wrangler` help output (snapshotted from the CLI command registry) listing every command the user asked about with a one-line description: `wrangler login` (Login to Cloudflare), `wrangler deploy` (Deploy a Worker to Cloudflare), `wrangler tail` (Start a log tailing session), `wrangler secret`, and the `wrangler d1` / `wrangler r2` storage namespaces. It also includes the `wrangler secret put <key>` subcommand help block later in the same file.

```typescript
			ACCOUNT
			  wrangler auth                   🔐 Manage authentication
			  wrangler login                  🔓 Login to Cloudflare
			  wrangler logout                 🚪 Logout from Cloudflare
			  wrangler whoami                 🕵️ Retrieve your user information
			// ...
			COMPUTE & AI
			  wrangler agent-memory           🧠 Manage Agent Memory namespaces [private beta]
			  wrangler ai                     🤖 Manage AI models
			  wrangler ai-search              🔍 Manage AI Search instances [open beta]
			  wrangler browser                🌐 Manage Browser Run sessions [open beta]
			  wrangler containers             📦 Manage Containers
			  wrangler delete [name]          🗑️ Delete a Worker from Cloudflare
			  wrangler deploy [path]          🆙 Deploy a Worker to Cloudflare
			  wrangler deployments            🚢 List and view the current and past deployments for your Worker
			  wrangler dev [script]           👂 Start a local server for developing your Worker
			  wrangler dispatch-namespace     🏗️ Manage dispatch namespaces
			  wrangler flagship               🚩 Manage Flagship apps and feature flags [open beta]
			  wrangler init [name]            📥 Initialize a basic Worker
			  wrangler pages                  ⚡️ Configure Cloudflare Pages
			  wrangler preview [script]       👀 Create a Preview deployment of the current Worker [open beta]
			  wrangler queues                 📬 Manage Workers Queues
			  wrangler rollback [version-id]  🔙 Rollback a deployment for a Worker
			  wrangler secret                 🤫 Generate a secret that can be referenced in a Worker
			  wrangler setup                  🪄 Setup a project to work on Cloudflare
			  wrangler tail [worker]          🦚 Start a log tailing session for a Worker
			  wrangler triggers               🎯 Updates the triggers of your current deployment [experimental]
			  wrangler types [path]           📝 Generate types from your Worker configuration
			  wrangler versions               🫧 List, view, upload and deploy Versions of your Worker to Cloudflare
			  wrangler vpc                    🌐 Manage VPC [open beta]
			  wrangler workflows              🔁 Manage Workflows
			// ...
			STORAGE & DATABASES
			  wrangler artifacts              🧱 Manage Artifacts namespaces and repos [open beta]
			  wrangler basin                  🏞️ Manage Basin products
			  wrangler d1                     🗄️ Manage Workers D1 databases
			  wrangler hyperdrive             🚀 Manage Hyperdrive databases
			  wrangler k2                     ⛰️ Manage K2 streams [open beta]
			  wrangler kv                     🗂️ Manage Workers KV Namespaces
			  wrangler r2                     📦 Manage R2 buckets & objects
			  wrangler secrets-store          🔐 Manage the Secrets Store [open beta]
			  wrangler vectorize              🧮 Manage Vectorize indexes
			// ...
				"wrangler secret

				🤫 Generate a secret that can be referenced in a Worker

				COMMANDS
				  wrangler secret put <key>     Create or update a secret for a Worker
				  wrangler secret delete <key>  Delete a secret from a Worker
				  wrangler secret list          List all secrets for a Worker
				  wrangler secret bulk [file]   Create, update, or delete multiple secrets for a Worker in a single request, with up to 100 secrets per command.
```

--------------------------------

### Start development session with wrangler dev

Source: https://github.com/cloudflare/workers-sdk/blob/main/fixtures/workers-with-assets-run-worker-first/README.md

Starts a local development session for testing the fixture.

```shell
wrangler dev
```

--------------------------------

### Start development session with Wrangler

Source: https://github.com/cloudflare/workers-sdk/blob/main/fixtures/workers-with-assets-and-service-bindings/README.md

Starts an individual development session for a specific Worker directory.

```bash
cd <worker_directory>
wrangler dev
```

--------------------------------

### Set TURBO_TOKEN secret with Wrangler

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/turbo-r2-archive/README.md

Sets the bearer token secret in Cloudflare Worker to protect remote cache endpoints. The token value matches the TURBO_TOKEN used by TurboRepo clients.

```bash
echo <VALUE> | wrangler secret put TURBO_TOKEN
```

--------------------------------

### deploy --secrets-file flag for uploading secrets from a file in a single deploy

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/wrangler/src/deployment-bundle/deploy-args.ts

Defines the `--secrets-file` flag accepted by `wrangler deploy` (and `wrangler versions upload`) in wrangler v4. A single deploy reads the file (JSON or .env format, with dotenv `$VAR`/`${VAR}` expansion) and adds each entry as a `secret_text` binding, applied additively on top of any secrets from previous deployments. This is the file-based alternative to running `wrangler secret put` per secret.

```typescript
	"secrets-file": {
		describe:
			"Path to a file containing secrets to upload with the version (JSON or .env format). Dotenv values expand $VAR and ${VAR}; process environment values override file values. Only use trusted dotenv secrets files; they can read and upload any process environment value. Escape literal dollar signs with \\$ or use JSON. Applies additively with secrets from previous deployments - omitted secrets will not be deleted.",
		type: "string",
		requiresArg: true,
	},

```
