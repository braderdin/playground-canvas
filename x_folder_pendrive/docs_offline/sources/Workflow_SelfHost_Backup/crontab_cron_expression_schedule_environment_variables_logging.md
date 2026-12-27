# crontab — cron expression schedule environment variables logging

- Category: Workflow_SelfHost_Backup
- Library ID: /node-cron/node-cron
- Source: Context7 MCP

### Environment variables

Source: https://github.com/node-cron/node-cron

## Environment variables

| Variable | Type | Default | Read by | Meaning |
|----------|------|---------|---------|---------|
| `NODE_CRON_RUN` | string (`'true'` \| `'false'`) | none — a missing/invalid value throws | `EnvVarRunCoordinator` (`src/coordinator/env-var-run-coordinator.ts`, `this.read()`) | Designates the single instance that runs `distributed` tasks. Set `'true'` on exactly one instance, `'false'` on the others. Evaluated eagerly when a distributed task is constructed (fail at schedule time) and on every `shouldRun`. |

No other environment variables are read anywhere in `src/` (verified: `process.env` appears only in `src/coordinator/env-var-run-coordinator.ts` and the logger's PID prefix in `src/logger.ts`).

--------------------------------

### schedule

Source: https://github.com/node-cron/node-cron

Schedules a task to be executed according to the provided cron expression. Returns a ScheduledTask instance that can be used to control the task.

```APIDOC
## schedule

### Description
Schedules a task to be executed according to the provided cron expression. Returns a ScheduledTask instance that can be used to control the task.

### Method
schedule

### Signature
```typescript
export function schedule(expression: string, func: TaskFn | string, options?: TaskOptions): ScheduledTask
```

### Parameters
- **expression** (string) - Required - A cron expression (e.g. `'* * * * *'` for every minute) that determines when the task executes
- **func** (TaskFn | string) - Required - Either a function to be executed or a file path to a module containing the task function
- **options** (TaskOptions) - Optional - Optional configuration for the task including timezone and whether to start immediately

### Returns
- **ScheduledTask** - A ScheduledTask instance that can be used to control the task.

### Throws
- **Error** - invalid cron expression, with a field-specific message (`<value> is a invalid expression for <field>`, `expected 5 or 6 fields but got N`, `pattern must be a string!`, `pattern includes illegal characters!`, or `<dom> <month> is an impossible day of month for the given month`).
- **Error** - `` `distributed` requires a `name` ... `` when `options.distributed` is set without `options.name`.
- **Error** - from `EnvVarRunCoordinator` when `distributed` is set and `NODE_CRON_RUN` is missing/invalid.
- **Error** - `` Could not locate task file <path> `` when a relative task path cannot be resolved from the caller.

### Request Example
```javascript
// Schedule an inline function to run every minute
const task = schedule('* * * * *', () => console.log('Running every minute'));

// Schedule a background task by providing a separate file, with a timezone
const dailyTask = schedule('0 0 * * *', './tasks/daily-backup.js', { timezone: 'America/New_York' });
```

### Error Example
```javascript
// Error handling: an invalid expression throws synchronously
try {
  schedule('99 * * * *', () => {});
} catch (error) {
  console.error(error.message); // "99 is a invalid expression for minute"
}
```
```

--------------------------------

### Schedule a recurring task with cron.schedule

Source: https://github.com/node-cron/node-cron/blob/main/README.md

Import node-cron and schedule a task to run every minute. The callback logs a message each time the cron expression matches.

```javascript
import cron from 'node-cron';

cron.schedule('* * * * *', () => {
  console.log('running a task every minute');
});
```

--------------------------------

### EnvVarRunCoordinator.shouldRun

Source: https://github.com/node-cron/node-cron

Determines whether this instance should run distributed tasks based on the environment variable. Returns `true` if the env var is `'true'`, `false` if it is `'false'`, and throws otherwise.

```APIDOC
## EnvVarRunCoordinator.shouldRun

### Description
Determines whether this instance should run distributed tasks based on the environment variable. Returns `true` if the env var is `'true'`, `false` if it is `'false'`, and throws otherwise.

### Method
shouldRun

### Parameters
No parameters.

### Response
#### Success Response
- **boolean** - `true` if the env var is `'true'`, `false` if it is `'false'`.

### Errors
- Throws if the env var is unset or invalid (not `'true'` or `'false'`).

### Request Example
```javascript
// Instance A
process.env.NODE_CRON_RUN = 'true';
// Instance B, C, ...
process.env.NODE_CRON_RUN = 'false';

import cron from 'node-cron';
cron.schedule('0 3 * * *', doBackup, { name: 'backup', distributed: true });
```

### Error Example
```javascript
try {
  cron.schedule('0 3 * * *', doBackup, { name: 'backup', distributed: true });
} catch (error) {
  console.error('distributed task misconfigured:', error.message);
}
```
```

--------------------------------

### EnvVarRunCoordinator > EnvVarRunCoordinator.shouldRun

Source: https://github.com/node-cron/node-cron

No parameters (implements `RunCoordinator.shouldRun`, which takes `(key, ttlMs)`; this implementation ignores both — the decision is purely the env var, so it is safe to call with any arguments).

Reads `process.env[envName]`:
- `'true'` → returns `true` (this instance runs every fire).
- `'false'` → returns `false` (this instance skips every fire).
- anything else (including unset) → throws:
  ```
  node-cron: a `distributed` task needs NODE_CRON_RUN set to 'true' or 'false'. Set it to 'true' on exactly one instance and 'false' on the others, or provide a coordinator via cron.setRunCoordinator(...).
  ```

Returns `boolean`.
