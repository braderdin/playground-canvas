# vercel — edge functions cron jobs environment variables cli deploy

- Category: Linux_Git_Vercel_CICD
- Library ID: /websites/vercel_cli
- Source: Context7 MCP

### Provide runtime environment variables with --env

Source: https://vercel.com/docs/cli/deploy

Use `--env` to provide environment variables at runtime. Each flag sets one variable; repeat the flag for multiple variables.

```bash
vercel --env KEY1=value1 --env KEY2=value2
```

--------------------------------

### Provide build-time environment variables with --build-env

Source: https://vercel.com/docs/cli/deploy

Use `--build-env` to provide environment variables to the build step. Each flag sets one variable; repeat the flag for multiple variables.

```bash
vercel --build-env KEY1=value1 --build-env KEY2=value2
```

--------------------------------

### vercel crons

Source: https://vercel.com/docs/cli

Manage Cron Jobs for a project: add cron entries to vercel.json, list them, and trigger them on demand. This command is in beta.

```APIDOC
## vercel crons

### Description
Manage Cron Jobs for a project: add cron entries to vercel.json, list them, and trigger them on demand. This command is in beta.

### Usage
```bash
vercel crons list
vercel crons add --path /api/cron --schedule "0 10 * * *"
vercel crons run /api/cron
```

```

--------------------------------

### vercel crons add

Source: https://vercel.com/docs/cli/crons

Adds a cron job to vercel.json. Without flags, prompts for path and schedule. Provide --path and --schedule to skip prompts.

```bash
vercel crons add
```

```bash
vercel crons add --path /api/cron --schedule "0 10 * * *"
```

--------------------------------

### Add a daily cron job with vercel crons add

Source: https://vercel.com/docs/cli/crons

Adds a cron job that runs /api/cron/daily every day at 09:00 UTC. Use the --path and --schedule flags to specify the handler and cron schedule.

```bash
vercel crons add --path /api/cron/daily --schedule "0 9 * * *"
```
