# pydantic-ai — deps_type system_prompt tool_plain output_validator

- Category: LLM_Prompting_Structured_JSON
- Library ID: /pydantic/pydantic-ai
- Source: Context7 MCP

### agent.output_validator

Source: https://github.com/pydantic/pydantic-ai/blob/main/docs/output.md

Decorator to register an output validator function on an agent. The validator receives the run context and the output, and can raise ModelRetry to request another output from the model. Each ModelRetry consumes one unit of the run's output retry budget.

```APIDOC
## agent.output_validator

### Description
Decorator to register an output validator function on an agent. The validator receives the run context and the output, and can raise ModelRetry to request another output from the model. Each ModelRetry consumes one unit of the run's output retry budget.

### Method
Decorator

### Parameters
- **ctx** (RunContext) - The run context, providing access to dependencies and retry information.
- **output** (Output) - The output to validate.

### Response
- **Output** - The validated output, or a ModelRetry exception to request another output.

### Request Example
```python
from fake_database import DatabaseConn, QueryError
from pydantic import BaseModel

from pydantic_ai import Agent, RunContext, ModelRetry


class Success(BaseModel):
    sql_query: str


class InvalidRequest(BaseModel):
    error_message: str


Output = Success | InvalidRequest
agent = Agent[DatabaseConn, Output](
    '{{ google:medium }}',
    output_type=Output,
    deps_type=DatabaseConn,
    instructions='Generate PostgreSQL flavored SQL queries based on user input.',
)


@agent.output_validator
async def validate_sql(ctx: RunContext[DatabaseConn], output: Output) -> Output:
    if isinstance(output, InvalidRequest):
        return output
    try:
        await ctx.deps.execute(f'EXPLAIN {output.sql_query}')
    except QueryError as e:
        raise ModelRetry(f'Invalid query: {e}') from e
    else:
        return output


result = agent.run_sync(
    'get me users who were last active yesterday.', deps=DatabaseConn()
)
print(result.output)
#> sql_query='SELECT * FROM users WHERE last_active::date = today() - interval 1 day'
```
```

--------------------------------

### Add async output validator with agent.output_validator and ModelRetry

Source: https://github.com/pydantic/pydantic-ai/blob/main/docs/output.md

Use the agent.output_validator decorator to add asynchronous validation that requires IO. Raising ModelRetry consumes one unit of the run's output retry budget (default 1).

```python
from fake_database import DatabaseConn, QueryError
from pydantic import BaseModel

from pydantic_ai import Agent, RunContext, ModelRetry


class Success(BaseModel):
    sql_query: str


class InvalidRequest(BaseModel):
    error_message: str


Output = Success | InvalidRequest
agent = Agent[DatabaseConn, Output](
    '{{ google:medium }}',
    output_type=Output,
    deps_type=DatabaseConn,
    instructions='Generate PostgreSQL flavored SQL queries based on user input.',
)


@agent.output_validator
async def validate_sql(ctx: RunContext[DatabaseConn], output: Output) -> Output:
    if isinstance(output, InvalidRequest):
        return output
    try:
        await ctx.deps.execute(f'EXPLAIN {output.sql_query}')
    except QueryError as e:
        raise ModelRetry(f'Invalid query: {e}') from e
    else:
        return output


result = agent.run_sync(
    'get me users who were last active yesterday.', deps=DatabaseConn()
)
print(result.output)
#> sql_query='SELECT * FROM users WHERE last_active::date = today() - interval 1 day'
```

--------------------------------

### Define an agent with deps_type and pass deps to agent.run

Source: https://github.com/pydantic/pydantic-ai/blob/main/docs/dependencies.md

Defines a dataclass holding dependencies and passes its type to the Agent's deps_type argument (the type, not an instance). When running the agent, pass an instance of the dataclass to the deps parameter. To run the example, import asyncio and add asyncio.run(main()).

```python
from dataclasses import dataclass

import httpx

from pydantic_ai import Agent


@dataclass
class MyDeps:  # (1)!
    api_key: str
    http_client: httpx.AsyncClient


agent = Agent(
    '{{ openai:medium }}',
    deps_type=MyDeps,  # (2)!
)


async def main():
    async with httpx.AsyncClient() as client:
        deps = MyDeps('foobar', client)
        result = await agent.run(
            'Tell me a joke.',
            deps=deps,  # (3)!
        )
        print(result.output)
        #> Did you hear about the toothpaste scandal? They called it Colgate.
```

--------------------------------

### Use dependencies in instructions, tools, and output validators

Source: https://github.com/pydantic/pydantic-ai/blob/main/docs/dependencies.md

Defines a MyDeps dataclass with an API key and httpx.AsyncClient, then uses ctx.deps in an instructions function, a tool, and an output validator. The output validator raises ModelRetry on a 400 response. To run, import asyncio and add asyncio.run(main()).

```python
from dataclasses import dataclass

import httpx

from pydantic_ai import Agent, ModelRetry, RunContext


@dataclass
class MyDeps:
    api_key: str
    http_client: httpx.AsyncClient


agent = Agent(
    '{{ openai:medium }}',
    deps_type=MyDeps,
)


@agent.instructions
async def get_instructions(ctx: RunContext[MyDeps]) -> str:
    response = await ctx.deps.http_client.get('https://example.com')
    response.raise_for_status()
    return f'Prompt: {response.text}'


@agent.tool  # (1)!
async def get_joke_material(ctx: RunContext[MyDeps], subject: str) -> str:
    response = await ctx.deps.http_client.get(
        'https://example.com#jokes',
        params={'subject': subject},
        headers={'Authorization': f'Bearer {ctx.deps.api_key}'},
    )
    response.raise_for_status()
    return response.text


@agent.output_validator  # (2)!
async def validate_output(ctx: RunContext[MyDeps], output: str) -> str:
    response = await ctx.deps.http_client.post(
        'https://example.com#validate',
        headers={'Authorization': f'Bearer {ctx.deps.api_key}'},
        params={'query': output},
    )
    if response.status_code == 400:
        raise ModelRetry(f'invalid response: {response.text}')
    response.raise_for_status()
    return output


async def main():
    async with httpx.AsyncClient() as client:
        deps = MyDeps('foobar', client)
        result = await agent.run('Tell me a joke.', deps=deps)
        print(result.output)
        #> Did you hear about the toothpaste scandal? They called it Colgate.
```

--------------------------------

### Instructions

Source: https://github.com/pydantic/pydantic-ai/blob/main/docs/agent.md

You should use:

- `instructions` when you want your request to the model to only include system prompts for the _current_ agent
- `system_prompt` when you want your request to the model to _retain_ the system prompts used in previous requests (possibly made using other agents)

In general, we recommend using `instructions` instead of `system_prompt` unless you have a specific reason to use `system_prompt`.
