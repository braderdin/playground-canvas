# railway — cli deploy railway.json environment volumes services

- Category: IDE_Cloud_Serverless_Billing
- Library ID: /railwayapp/cli
- Source: Context7 MCP

### Commands: deploy & run (`railway up` … `railway run`) > `railway up` (`src/commands/up.rs`)

Source: https://github.com/railwayapp/cli

## `railway up` (`src/commands/up.rs`)

```rust
#[derive(Parser)]
#[clap(after_help = "Examples:\n\n  railway up --service api --environment production\n  railway up ./apps/api --path-as-root --service api\n  railway up --detach --json --message \"deploy api\"\n\nAutomation notes:\n  `railway up --detach --json` starts an upload and deployment, but it does not wait for the deployment to become healthy.\n  Poll with `railway deployment list --json` and inspect logs with `railway logs --json --lines 100`.\n  To switch a locally uploaded service to GitHub autodeploys, run `railway service source connect --repo owner/repo --branch main --service api`.")]
pub struct Args {
    path: Option<PathBuf>,
    #[clap(short, long, alias = "no-wait")] detach: bool,
    #[clap(short = 'y', long)] yes: bool,
    #[clap(short, long)] ci: bool,
    #[clap(short, long)] service: Option<String>,
    #[clap(short, long)] environment: Option<String>,
    #[clap(short = 'p', long, value_name = "PROJECT_ID")] project: Option<String>,
    #[clap(short, long)] workspace: Option<String>,
    #[clap(long)] new: bool,
    #[clap(long)] name: Option<String>,
    #[clap(long)] no_gitignore: bool,
    #[clap(long)] path_as_root: bool,
    #[clap(long)] verbose: bool,
    #[clap(long)] json: bool,
    #[clap(short, long)] message: Option<String>,
    #[clap(long)] website: bool,
}
```

--------------------------------

### Commands: deploy & run (`railway up` … `railway run`) > `railway up` (`src/commands/up.rs`)

Source: https://github.com/railwayapp/cli

| Flag | Type | Description |
|------|------|-------------|
| `path` | PathBuf | directory to deploy (defaults to cwd) |
| `-d/--detach` | bool | don't attach to the log stream; alias `--no-wait` |
| `-y/--yes` | bool | accept all defaults, skip prompts |
| `-c/--ci` | bool | stream build logs only, then exit |
| `-s/--service` | string | service to deploy to |
| `-e/--environment` | string | environment to deploy to |
| `-p/--project` | string | project id |
| `-w/--workspace` | string | workspace for a new project |
| `--new` | bool | create a NEW project + service even if one is linked |
| `--name` | string | name for a newly created project |
| `--no-gitignore` | bool | don't ignore paths from .gitignore |
| `--path-as-root` | bool | use the path as archive prefix instead of the project dir |
| `--verbose` | bool | verbose output |
| `--json` | bool | output logs in JSON (implies CI behaviour) |
| `-m/--message` | string | deployment message |
| `--website` | bool | deploy this directory as a Website (edge static/SSR) |

--------------------------------

### railway up CLI argument parser (Rust struct)

Source: https://github.com/railwayapp/cli

Defines the `Args` struct for the `railway up` command using clap. Includes flags for detach, CI, service, environment, project, workspace, new project creation, JSON output, and more. The `after_help` text shows usage examples and automation notes.

```rust
#[derive(Parser)]
#[clap(after_help = "Examples:\n\n  railway up --service api --environment production\n  railway up ./apps/api --path-as-root --service api\n  railway up --detach --json --message \"deploy api\"\n\nAutomation notes:\n  `railway up --detach --json` starts an upload and deployment, but it does not wait for the deployment to become healthy.\n  Poll with `railway deployment list --json` and inspect logs with `railway logs --json --lines 100`.\n  To switch a locally uploaded service to GitHub autodeploys, run `railway service source connect --repo owner/repo --branch main --service api`.")]
pub struct Args {
    path: Option<PathBuf>,
    #[clap(short, long, alias = "no-wait")] detach: bool,
    #[clap(short = 'y', long)] yes: bool,
    #[clap(short, long)] ci: bool,
    #[clap(short, long)] service: Option<String>,
    #[clap(short, long)] environment: Option<String>,
    #[clap(short = 'p', long, value_name = "PROJECT_ID")] project: Option<String>,
    #[clap(short, long)] workspace: Option<String>,
    #[clap(long)] new: bool,
    #[clap(long)] name: Option<String>,
    #[clap(long)] no_gitignore: bool,
    #[clap(long)] path_as_root: bool,
    #[clap(long)] verbose: bool,
    #[clap(long)] json: bool,
    #[clap(short, long)] message: Option<String>,
    #[clap(long)] website: bool,
}
```

--------------------------------

### Railway CLI quick start commands

Source: https://github.com/railwayapp/cli

Authenticate, link, deploy, and query with the Railway CLI. Use --browserless for device code flow, --detach for non-blocking deploys, and --json for machine-readable output.

```bash
# Authenticate (browser flow, or --browserless for device code)
railway login

# Link the current directory to a project + environment (interactive pickers)
railway link

# Upload the current directory and deploy; stream deployment logs
railway up --service web --environment production

# Machine-readable automation
railway up --detach --json --message "deploy api"
railway deployment list --json
railway logs --json --lines 100
```

--------------------------------

### railway up example commands (bash)

Source: https://github.com/railwayapp/cli

Shows two example invocations of `railway up`. The first uses `--detach --json` to start an upload and deployment without waiting for health. The second deploys a specific path with `--path-as-root`, targets a service, and adds a deployment message.

```bash
railway up --detach --json
railway up ./apps/api --path-as-root --service api --message "deploy api"
```
