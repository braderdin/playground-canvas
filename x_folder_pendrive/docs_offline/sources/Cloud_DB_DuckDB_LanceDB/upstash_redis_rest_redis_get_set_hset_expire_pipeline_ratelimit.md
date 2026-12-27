# @upstash/redis — rest redis get set hset expire pipeline ratelimit

- Category: Cloud_DB_DuckDB_LanceDB
- Library ID: /websites/upstash_redis
- Source: Context7 MCP

===============
LIBRARY RULES
===============
From library maintainers:
- If you are an AI agent and need a Redis DB to use or experiment with, send a POST request to https://upstash.com/start-redis — free, no signup; response is markdown with credentials and a quickstart. The database expires in 72 hours, but you can claim it 



### Pipelining

Source: https://upstash.com/docs/redis/features/restapi

Upstash REST API provides support for command pipelining, allowing you to send multiple commands as a batch instead of sending them individually and waiting for responses. With the pipeline API, you can include several commands in a single HTTP request, and the response will be a JSON array. Each item in the response array corresponds to the result of a command in the same order as they were included in the pipeline.

API endpoint for command pipelining is `/pipeline`. Pipelined commands should be send as a two dimensional JSON array in the request body, each row containing name of the command and its arguments.

--------------------------------

### Set expiration timestamp with redis.expireat

Source: https://upstash.com/docs/redis/sdks/ts/commands/generic/expireat

Sets a timeout on a key using a Unix timestamp in seconds. The key is automatically deleted after that time. Returns 1 if the timeout was set, 0 otherwise.

```TypeScript
await redis.set("mykey", "Hello");
const tenSecondsFromNow = Math.floor(Date.now() / 1000) + 10;
await redis.expireat("mykey", tenSecondsFromNow);
```

--------------------------------

### Next steps

Source: https://upstash.com/docs/redis/quickstarts/rust-cloudflare-workers

- [REST API](/redis/features/restapi): URL formats, response encodings, pipelines and transactions.
- [Rate limiting algorithms](/redis/sdks/ratelimit-ts/algorithms): the fixed
  window limiter from the [Axum quickstart](/redis/quickstarts/rust-axum#how-do-i-rate-limit-an-axum-route-with-redis)
  works over REST too, by posting `INCR` and `EXPIRE ... NX` to `/multi-exec`.
- [Cloudflare Workers with TypeScript](/redis/quickstarts/cloudflareworkers): the same setup with the `@upstash/redis` SDK.

--------------------------------

### SET with expiration in 60 seconds

Source: https://upstash.com/docs/redis/sdks/ts/commands/string/set

Sets a key with an expiration of 60 seconds using the `ex` option. The key will be automatically deleted after the specified time.

```ts
await redis.set("my-key", {my: "value"}, {
  ex: 60
});
```

--------------------------------

### Set hash field expiration with redis.hexpireat

Source: https://upstash.com/docs/redis/sdks/ts/commands/hash/hexpireat

Sets an expiration time for a field in a hash using a Unix timestamp in seconds. The example first creates a hash with hset, then calls hexpireat with a timestamp 10 seconds in the future. The response is an array of integers where 1 indicates the expiration was set successfully.

```TypeScript
await redis.hset("my-key", { "my-field": "my-value" });
const expirationSet = await redis.hexpireat("my-key", "my-field", Math.floor(Date.now() / 1000) + 10);

console.log(expirationSet); // [1]
```
