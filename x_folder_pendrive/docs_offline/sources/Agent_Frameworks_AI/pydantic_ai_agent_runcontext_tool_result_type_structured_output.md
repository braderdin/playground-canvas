# pydantic-ai — Agent RunContext tool result_type structured output

- Category: Agent_Frameworks_AI
- Library ID: /pydantic/pydantic-ai
- Source: Context7 MCP

### Data Extraction Agent with Structured Output and a Tool

Source: https://github.com/pydantic/pydantic-ai/blob/main/README.md

Defines a Sentiment output model and an Agent with a recent_reviews tool, then runs a query and prints the validated output. The tool receives a RunContext carrying dependencies; its signature and docstring become the tool schema, and the run returns a Sentiment.

```python
from typing import Literal

from pydantic import BaseModel, Field

from pydantic_ai import Agent, RunContext


class Sentiment(BaseModel):
    label: Literal['positive', 'negative', 'neutral']
    score: float = Field(ge=-1, le=1)


agent = Agent('openai:gpt-6.1-sol', output_type=Sentiment)


@agent.tool
def recent_reviews(ctx: RunContext, product: str) -> list[str]:
    """Fetch recent review snippets for a product."""
    return ['The new release fixed everything I complained about!']


result = agent.run_sync('How are people feeling about the Extract app?')
print(result.output)
#> label='positive' score=0.9
```

--------------------------------

### Agent V2 constructor: output_type (V1 result_type name removed) plus the new argument set

Source: https://github.com/pydantic/pydantic-ai/blob/main/pydantic_ai_slim/pydantic_ai/agent/__init__.py

The V2 Agent.__init__ signature as implemented. The output parameter is `output_type` (the old `result_type` parameter no longer exists anywhere), and V1-style arguments (`output_retries`/`tool_retries`, `mcp_servers`, `instrument`, `prepare_tools`, `event_stream_handler`) are replaced by V2 arguments such as `retries`, `toolsets` and `capabilities`.

```python
    def __init__(
        self,
        model: models.Model | models.KnownModelName | str | None = None,
        *,
        output_type: OutputSpec[OutputDataT] = str,
        instructions: AgentInstructions[AgentDepsT] = None,
        system_prompt: str | Sequence[str] = (),
        deps_type: type[AgentDepsT] | TypeForm[AgentDepsT] = object,
        name: str | None = None,
        description: TemplateStr[AgentDepsT] | str | None = None,
        model_settings: AgentModelSettings[AgentDepsT] | None = None,
        retries: int | AgentRetries | None = None,
        validation_context: Any | Callable[[RunContext[AgentDepsT]], Any] = None,
        tools: Sequence[Tool[AgentDepsT] | ToolFuncEither[AgentDepsT, ...]] = (),
        toolsets: Sequence[AgentToolset[AgentDepsT]] | None = None,
        defer_model_check: bool = False,
        end_strategy: EndStrategy = 'graceful',
        metadata: AgentMetadata[AgentDepsT] | None = None,
        tool_timeout: float | None = None,
        max_concurrency: _concurrency.AnyConcurrencyLimit = None,
        max_tool_concurrency: _concurrency.AnyConcurrencyLimit = None,
        capabilities: Sequence[AgentCapability[AgentDepsT]] | None = None,
    ) -> None:
```

--------------------------------

### What are you building? > "Data extraction"

Source: https://github.com/pydantic/pydantic-ai/blob/main/docs/index.md

Give the agent an [output type](output.md) and [tools](tools.md), and every run comes back validated and typed:

The [`@agent.tool`](tools.md) function receives a [`RunContext`][pydantic_ai.tools.RunContext] that carries your [dependencies](dependencies.md) in; the rest of its signature and its docstring become the tool schema, arguments are [validated](tools.md#function-tools-and-schema) before your code runs, and the run is guaranteed to return a `Sentiment`, so your IDE, type checker, and the LLM all agree on the returned type.

**Build this →** [Agents](agent.md), [Function Tools](tools.md), and [Structured Output](output.md)

--------------------------------

### Submit final output from a tool with RunContext.submit_output()

Source: https://github.com/pydantic/pydantic-ai/blob/main/docs/output.md

Use when a tool already has the final output data and you want to avoid an extra model request and mistyped IDs. The tool submits the output directly via ctx.submit_output(); the run ends after the response's tool calls. A rejected submission raises ToolRetryError and consumes an output retry.

```python
from pydantic import BaseModel

from pydantic_ai import Agent, RunContext


class Invoice(BaseModel):
    order_id: str
    customer_id: str
    total_cents: int


agent = Agent('{{ openai:medium }}', output_type=Invoice)


@agent.tool
async def build_invoice(ctx: RunContext, order_id: str) -> str:
    """Build the invoice for an order and submit it as the final output."""
    order = {'id': order_id, 'customer': 'cus_Q8fZ3kLmW2', 'lines': [1250, 4999]}  # (1)!
    await ctx.submit_output(
        'final_result',
        {'order_id': order['id'], 'customer_id': order['customer'], 'total_cents': sum(order['lines'])},
    )
    return 'Invoice submitted.'


result = agent.run_sync('Draft the invoice for order ord_8Kq2Zp.')
print(result.output)
#> order_id='ord_8Kq2Zp' customer_id='cus_Q8fZ3kLmW2' total_cents=6249
print(len(result.all_messages()))  # (2)!
#> 3
```

--------------------------------

### Build a bank support agent with dependency injection, tools, structured output, and capabilities

Source: https://github.com/pydantic/pydantic-ai/blob/main/docs/index.md

Complete example combining dependency injection, function tools, structured output, a reusable capability, and an on-demand capability. Requires a bank_database module providing DatabaseConn. The agent runs three queries and prints structured SupportOutput results.

```python
from dataclasses import dataclass

from pydantic import BaseModel, Field
from pydantic_ai import Agent, Capability, RunContext

from bank_database import DatabaseConn


@dataclass
class SupportDependencies:  # (1)!
    customer_id: int
    db: DatabaseConn  # (2)!


class SupportOutput(BaseModel):  # (3)!
    support_advice: str = Field(description='Advice returned to the customer')
    block_card: bool = Field(description="Whether to block the customer's card")
    risk: int = Field(description='Risk level of query', ge=0, le=10)


customer_context = Capability[SupportDependencies](  # (4)!
    id='customer-context',
    description="Who the customer is and what's on their account.",
)


@customer_context.instructions  # (5)!
async def add_customer_name(ctx: RunContext[SupportDependencies]) -> str:
    customer_name = await ctx.deps.db.customer_name(id=ctx.deps.customer_id)
    return f"The customer's name is {customer_name!r}"


@customer_context.tool  # (6)!
async def customer_balance(
    ctx: RunContext[SupportDependencies], include_pending: bool
) -> float:
    """Returns the customer's current account balance."""  # (7)!
    return await ctx.deps.db.customer_balance(
        id=ctx.deps.customer_id,
        include_pending=include_pending,
    )


refunds = Capability[SupportDependencies](  # (8)!
    id='refunds',
    description='Refund eligibility and refund status.',
    defer_loading=True,
)


@refunds.tool
async def refund_status(ctx: RunContext[SupportDependencies]) -> str:
    """Look up the refund status for the customer's most recent charge."""
    return await ctx.deps.db.refund_status(id=ctx.deps.customer_id)


support_agent = Agent(  # (9)!
    '{{ openai:medium }}',  # (10)!
    deps_type=SupportDependencies,
    output_type=SupportOutput,  # (11)!
    instructions=(
        'You are a support agent in our bank, give the '
        'customer support and judge the risk level of their query.'
    ),
    capabilities=[customer_context, refunds],  # (12)!
)


...  # (13)!


async def main():
    deps = SupportDependencies(customer_id=123, db=DatabaseConn())
    result = await support_agent.run('What is my balance?', deps=deps)  # (14)!
    print(result.output)
    """
    support_advice='Hello John, your current account balance, including pending transactions, is $123.45.' block_card=False risk=1
    """

    result = await support_agent.run('I just lost my card!', deps=deps)
    print(result.output)
    """
    support_advice="I'm sorry to hear that, John. We are temporarily blocking your card to prevent unauthorized transactions." block_card=True risk=8
    """

    result = await support_agent.run(  # (15)!
        'Was I refunded for the duplicate charge on my last statement?', deps=deps
    )
    print(result.output)
    """
    support_advice='Good news, John: the duplicate charge on your last statement was refunded on 2026-05-01.' block_card=False risk=1
    """

```
