# cloudflare-workers — wrangler config env secrets

- Category: Cloudflare_Edge_R2
- Library ID: /cloudflare/workers-sdk
- Source: Context7 MCP

### `wrangler versions secret bulk` command definition — exact syntax, flags, and .env input format

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/wrangler/src/versions/secrets/bulk.ts

Defines the `wrangler versions secret bulk` command: usage is `wrangler versions secret bulk [file] --name <worker> [--env <env>] [--message <text>] [--tag <tag>]`, where the positional `file` is a JSON object or a .env file in `KEY=VALUE` form (stdin if omitted). Environment targeting uses the shared `-e|--env` flag / `CLOUDFLARE_ENV` (the command warns when multiple envs are configured but none is specified via `warnIfMultipleEnvsConfiguredButNoneSpecified`; tests confirm `--env test` works). The handler parses the file with `parseBulkInputToObject` and calls `patchLatestWorkerVersionWithSecrets` to create a new Worker version rather than editing the deployed one.

```typescript
export const versionsSecretBulkCommand = createCommand({
	metadata: {
		description:
			"Create, update, or delete multiple secret variables for a Worker",
		owner: "Workers: Authoring and Testing",
		status: "stable",
	},
	behaviour: {
		supportTemporary: true,
		printConfigWarnings: false,
		warnIfMultipleEnvsConfiguredButNoneSpecified: true,
		suggestSkillsAfterHandler: true,
	},
	args: {
		file: {
			describe: `The file of key-value pairs to create, update, or delete, as JSON in form {"key": "value", ...} or .env file in the form KEY=VALUE. Set a key to null in the JSON file to delete it. Deletion is not supported with .env files. If omitted, Wrangler expects to receive input from stdin rather than a file.`,
			type: "string",
		},
		name: {
			describe: "Name of the Worker",
			type: "string",
			requiresArg: true,
		},
		message: {
			describe: "Description of this deployment",
			type: "string",
			requiresArg: true,
		},
		tag: {
			describe: "A tag for this version",
			type: "string",
			requiresArg: true,
		},
	},
	positionalArgs: ["file"],
	handler: async function versionsSecretPutBulkHandler(args, { config }) {
		const scriptName = getLegacyScriptName(args, config);
		if (!scriptName) {
			throw new UserError(
				`Required Worker name missing. Please specify the Worker name in your ${configFileName(config.configPath)} file, or pass it as an argument with \`--name <worker-name>\``,
				{ telemetryMessage: "versions secrets bulk missing worker name" }
			);
		}

		const accountId = await requireAuth(config);

		logger.log(
			`🌀 Processing the secrets for the Worker "${scriptName}" ${args.env ? `(${args.env})` : ""}`
		);

		const result = await parseBulkInputToObject(args.file, true);

		if (!result) {
			return logger.error(`No content found in file or piped input.`);
		}

		const { content: secrets, secretSource, secretFormat } = result;

		const secretEntries = Object.entries(secrets);

		const newVersion = await patchLatestWorkerVersionWithSecrets({
			config,
			accountId,
			scriptName,
			secrets,
			versionMessage:
				args.message ?? `Bulk updated ${secretEntries.length} secrets`,
			versionTag: args.tag,
			sendMetrics: config.send_metrics,
			noVersionsTelemetryMessage: "versions secrets bulk no uploaded versions",
		});

		let created = 0;
		let deleted = 0;
		for (const [name, value] of secretEntries) {
			if (value === null) {
				deleted++;
				logger.log(`💥 Successfully deleted secret for key: ${name}`);
			} else {
				created++;
				logger.log(`✨ Successfully created secret for key: ${name}`);
			}
		}

		metrics.sendMetricsEvent(
			"create encrypted variable",
			{
				secretOperation: "bulk",
				secretSource,
				secretFormat,
				hasEnvironment: Boolean(args.env),
			},
			{
				sendMetrics: config.send_metrics,
			}
		);

		logger.log(
			`✨ Success! Created version ${newVersion.id} with ${created} secret${created === 1 ? "" : "s"} created and ${deleted} secret${deleted === 1 ? "" : "s"} deleted.` +
				`\n➡️  To deploy this version to production traffic use the command "wrangler versions deploy".`
		);
	},
});
```

--------------------------------

### Resolving --env named environments into the Worker name

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/wrangler/src/utils/getLegacyScriptName.ts

`getLegacyScriptName` is used by the `wrangler secret` commands (put, list, delete, bulk). When both `--name` and `--env` are passed, the named environment is targeted as `<name>-<env>`; otherwise it falls back to the top-level `config.name` from the Wrangler config file.

```typescript
export function getLegacyScriptName(
	args: { name: string | undefined; env: string | undefined },
	config: Config
) {
	return args.name && args.env
		? `${args.name}-${args.env}`
		: (args.name ?? config.name);
}

```

--------------------------------

### Set TURBO_TOKEN secret with Wrangler

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/turbo-r2-archive/README.md

Sets the bearer token secret in Cloudflare Worker to protect remote cache endpoints. The token value matches the TURBO_TOKEN used by TurboRepo clients.

```bash
echo <VALUE> | wrangler secret put TURBO_TOKEN
```

--------------------------------

### CLI option description for --secrets-file

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/wrangler/src/deployment-bundle/deploy-args.ts

The command-line option definition explicitly documents that the --secrets-file path may be in JSON or .env format, and notes the dotenv expansion behavior for deploy/versions upload.

```typescript
	"secrets-file": {
		describe:
			"Path to a file containing secrets to upload with the version (JSON or .env format). Dotenv values expand $VAR and ${VAR}; process environment values override file values. Only use trusted dotenv secrets files; they can read and upload any process environment value. Escape literal dollar signs with \\$ or use JSON. Applies additively with secrets from previous deployments - omitted secrets will not be deleted.",
		type: "string",
		requiresArg: true,
	},
```

--------------------------------

### cf-wrangler delegate > Development arguments

Source: https://github.com/cloudflare/workers-sdk/blob/main/packages/wrangler/src/cf-wrangler/README.md

`--env-file` selects explicit files for local Worker bindings, including shared
files outside the project directory. Paths resolve relative to the configuration
directory. The option can be repeated; values in later files override earlier
ones. Explicit files replace automatic `.dev.vars` and `.env` discovery without
requiring `CLOUDFLARE_INCLUDE_PROCESS_ENV=true`.
