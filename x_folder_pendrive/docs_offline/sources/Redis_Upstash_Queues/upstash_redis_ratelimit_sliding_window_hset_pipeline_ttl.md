# @upstash/redis — ratelimit sliding window hset pipeline ttl

- Category: Redis_Upstash_Queues
- Library ID: /websites/upstash_redis
- Source: Context7 MCP

===============
LIBRARY RULES
===============
From library maintainers:
- If you are an AI agent and need a Redis DB to use or experiment with, send a POST request to https://upstash.com/start-redis — free, no signup; response is markdown with credentials and a quickstart. The database expires in 72 hours, but you can claim it 



### Costs > limit()

Source: https://upstash.com/docs/redis/sdks/ratelimit-ts/costs

### `limit()`

#### Fixed Window

| Cache Result | Algorithm State | Command Count | Commands            |
| ------------ | --------------- | ------------- | ------------------- |
| Hit/Miss     | First           | 3             | EVAL, INCR, PEXPIRE |
| Hit/Miss     | Intermediate    | 2             | EVAL, INCR          |
| Miss         | Rate-Limited    | 2             | EVAL, INCR          |
| Hit          | Rate-Limited    | 0             | _utilized cache_    |

#### Sliding Window

| Cache Result | Algorithm State | Command Count | Commands                      |
| ------------ | --------------- | ------------- | ----------------------------- |
| Hit/Miss     | First           | 5             | EVAL, GET, GET, INCR, PEXPIRE |
| Hit/Miss     | Intermediate    | 4             | EVAL, GET, GET, INCR          |
| Miss         | Rate-Limited    | 3             | EVAL, GET, GET                |
| Hit          | Rate-Limited    | 0             | _utilized cache_              |

#### Token Bucket

| Cache Result | Algorithm State    | Command Count | Commands                    |
| ------------ | ------------------ | ------------- | --------------------------- |
| Hit/Miss     | First/Intermediate | 4             | EVAL, HMGET, HSET, PEXPIRE |
| Miss         | Rate-Limited       | 2             | EVAL, HMGET                 |
| Hit          | Rate-Limited       | 0             | _utilized cache_            |

--------------------------------

### HPTTL

Source: https://upstash.com/docs/redis/sdks/ts/commands/hash/hpttl

Retrieves the remaining time-to-live (TTL) for field(s) in a hash in milliseconds. This command is part of the Upstash Redis TypeScript SDK.

```APIDOC
## HPTTL

### Description
Retrieves the remaining time-to-live (TTL) for field(s) in a hash in milliseconds.

### Method
HPTTL

### Endpoint
redis.hpttl(key, fields)

### Parameters
#### Arguments
- **key** (string) - Required - The key of the hash.
- **fields** (string | number | (string | number)[]) - Required - The field(s) to retrieve the TTL for.

### Response
#### Success Response
- **number[]** - Required - The remaining TTL in milliseconds for each field.
  - `-2` if the field does not exist in the hash or if the key doesn't exist.
  - `-1` if the field exists but has no associated expiration.

### Request Example
```ts
await redis.hset("my-key", { "my-field": "my-value" });
await redis.hpexpire("my-key", "my-field", 1000);
const ttl = await redis.hpttl("my-key", "my-field");

console.log(ttl); // e.g., [950]
```
```

--------------------------------

### Ratelimit TypeScript SDK Algorithms > Sliding Window

Source: https://upstash.com/docs/redis/sdks/ratelimit-ts/algorithms

## Sliding Window

Builds on top of fixed window but instead of a fixed window, we use a rolling
window. Take this example: We have a rate limit of 10 requests per 1 minute. We
divide time into 1 minute slices, just like in the fixed window algorithm.
Window 1 will be from 00:00:00 to 00:01:00 (HH:MM:SS). Let's assume it is
currently 00:01:15 and we have received 4 requests in the first window and 5
requests so far in the current window. The approximation to determine if the
request should pass works like this:

```ts
limit = 10

// 4 request from the old window, weighted + requests in current window
rate = 4 * ((60 - 15) / 60) + 5 = 8

return rate < limit // True means we should allow the request
```

### Pros

- Solves the issue near boundary from fixed window.
- Supports [dynamic limits](/redis/sdks/ratelimit-ts/features#dynamic-limits)

### Cons

- More expensive in terms of storage and computation
- Is only an approximation, because it assumes a uniform request flow in the
  previous window, but this is fine in most cases

### Usage

Create a new ratelimiter, that allows 10 requests per 10 seconds.

<Tabs>
  <Tab title="Regional">
    ```ts
    const ratelimit = new Ratelimit({
      redis: Redis.fromEnv(),
      limiter: Ratelimit.slidingWindow(10, "10 s"),
    });
    ```
  </Tab>
  <Tab title="Multi Regional">
    **Warning:** Using sliding window algorithm with the multiregion setup results in large number of
    commands in Redis and long request processing times. If you want to keep the number of commands
    low, we recommend using the [fixed window algorithm in multi region setup](/redis/sdks/ratelimit-ts/algorithms#fixed-window).

    ```ts
    const ratelimit = new MultiRegionRatelimit({
      redis: [
        new Redis({
          /* auth */
        }),
        new Redis({
          /* auth */
        })
      ],
      limiter: MultiRegionRatelimit.slidingWindow(10, "10 s"),
    });
    ```

  </Tab>
</Tabs>

<Tip>
  `reset` field in the [`limit`](/redis/sdks/ratelimit-ts/methods#limit) and [`getRemaining`](/redis/sdks/ratelimit-ts/methods#getremaining) methods of sliding window do not
  provide an exact reset time. Instead, the reset time is the start time of
  the next window.
</Tip>

--------------------------------

### HPTTL

Source: https://upstash.com/docs/redis/sdks/ts/commands/hash/hpttl

> Retrieves the remaining time-to-live (TTL) for field(s) in a hash in milliseconds.

--------------------------------

### Sliding Window Ratelimit (Regional)

Source: https://upstash.com/docs/redis/sdks/ratelimit-ts/algorithms

Creates a ratelimiter allowing 10 requests per 10 seconds using the sliding window algorithm. The reset time is the start of the next window, not an exact reset time.

```ts
const ratelimit = new Ratelimit({
  redis: Redis.fromEnv(),
  limiter: Ratelimit.slidingWindow(10, "10 s"),
});
```
