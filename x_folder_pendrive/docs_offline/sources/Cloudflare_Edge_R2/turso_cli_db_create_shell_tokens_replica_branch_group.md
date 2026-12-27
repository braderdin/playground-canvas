# turso — cli db create shell tokens replica branch group

- Category: Cloudflare_Edge_R2
- Library ID: /websites/turso_tech
- Source: Context7 MCP

### Create a database branch using the Turso CLI

Source: https://docs.turso.tech/features/branching

Creates a new database branch from an existing database using the Turso CLI. The --from-db flag specifies the source database.

```bash
turso db create my-new-database-branch --from-db my-existing-database
```

--------------------------------

### Create a database with turso db create

Source: https://docs.turso.tech/cli/db/create

Basic command to create a new database. The [database-name] argument is optional; if omitted, the project name is used. If you have more than one group, you must pass the --group flag.

```bash
turso db create [database-name]
```

--------------------------------

### turso db tokens create

Source: https://docs.turso.tech/cli/db/tokens/create

Creates a new token that can be used to connect to a specific database. By default, the token grants full access and never expires, but you can restrict access with --read-only or set an expiration time with --expiration.

```APIDOC
## [CLI] turso db tokens create

### Description
Creates a new token that can be used to connect to one database. By default, the token grants full access to the database and never expires. Use `--read-only` to restrict access or `--expiration` to set an expiration time.

### Command
`turso db tokens create <database-name> [flags]`

### Parameters
#### Arguments
- **database-name** (string) - Required - The name of the database for which the token is created.

#### Flags
- `-e`, `--expiration` (string) - Optional - The expiration time for a token, can be `never` or a value in days, e.g. `7d`.
- `-r`, `--read-only` (boolean) - Optional - Restrict the token to read only access.

### Examples
#### Create a token with read only access
```bash
turso db tokens create <database-name> --read-only
```

#### Create a token with a specific expiration time
```bash
turso db tokens create <database-name> --expiration 7d3h2m1s
```
```

--------------------------------

### Create a database token

Source: https://docs.turso.tech/cli/db/tokens/create

Creates a new token for connecting to a database. By default, the token grants full access and never expires.

```bash
turso db tokens create <database-name> [flags]
```

--------------------------------

### Create tokens for a database or group

Source: https://docs.turso.tech/sdk/authorization/tokens

Use the CLI to create a token for a single database or for all databases in a group. Replace <database-name> and <group-name> with your actual names.

```bash
# Token for a single database
turso db tokens create <database-name>

# Token for all databases in a group
turso group tokens create <group-name>
```
