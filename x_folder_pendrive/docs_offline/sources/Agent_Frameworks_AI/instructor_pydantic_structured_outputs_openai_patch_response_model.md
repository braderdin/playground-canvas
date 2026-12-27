# instructor — pydantic structured outputs openai patch response_model

- Category: Agent_Frameworks_AI
- Library ID: /567-labs/instructor
- Source: Context7 MCP

### Instructor with Pydantic for OpenAI extraction

Source: https://github.com/567-labs/instructor/blob/main/docs/blog/posts/validation-part1.md

Shows how to use Instructor to patch the OpenAI client and extract a Pydantic object from a prompt. The response_model parameter ensures a validated Pydantic object, and max_retries controls reattempts on invalid responses.

```python
import instructor  # pip install instructor
from pydantic import BaseModel

# This enables response_model keyword
# from client.chat.completions.create
client = instructor.from_provider("openai/gpt-5-nano")  # (1)!


class UserDetail(BaseModel):
    name: str
    age: int


user: UserDetail = client.create(
    model="gpt-5.4-mini",
    response_model=UserDetail,
    messages=[
        {"role": "user", "content": "Extract Jason is 25 years old"},
    ],
    max_retries=3,  # (2)!
)

assert user.name == "Jason"  # (3)!
assert user.age == 25
```

--------------------------------

### Manual patching with instructor.patch

Source: https://github.com/567-labs/instructor/blob/main/docs/concepts/patching.md

Manually patches an OpenAI client with instructor.patch, enabling response_model and other features. Not recommended for most users; prefer from_provider.

```python
import openai
import instructor
from pydantic import BaseModel


class YourModel(BaseModel):
    message: str


# Create the base client
openai_client = openai.OpenAI()

# Patch it manually
client = instructor.patch(openai_client, mode=instructor.Mode.TOOLS)

# Now use it
response = client.chat.completions.create(
    response_model=YourModel,
    messages=[{"role": "user", "content": "Say hello"}],
}
```

--------------------------------

### Patching

Source: https://github.com/567-labs/instructor/blob/main/docs/examples/ollama.md

## Patching

Instructor's [patch](../concepts/patching.md) enhances an openai api with the following features:

- `response_model` in `create` calls that returns a pydantic model
- `max_retries` in `create` calls that retries the call if it fails by using a backoff strategy

!!! note "Learn More"

    To learn more, please refer to the [docs](../index.md). To understand the benefits of using Pydantic with Instructor, visit the tips and tricks section of the [why use Pydantic](../why.md) page.

--------------------------------

### What Gets Patched?

Source: https://github.com/567-labs/instructor/blob/main/docs/concepts/patching.md

Instructor adds these features to patched clients:

### New Parameters

- `response_model`: A Pydantic model or type that defines the expected output structure
- `max_retries`: Number of retry attempts if validation fails (default: 0)
- `context`: Additional context for validation hooks

### Enhanced Methods

The patched client's `create()` method:
- Accepts `response_model` parameter
- Validates responses automatically
- Retries on validation failures
- Returns typed Pydantic objects instead of raw responses

--------------------------------

### Why Instructor is the Best Library for Structured LLM Outputs

Source: https://github.com/567-labs/instructor/blob/main/docs/blog/posts/best_framework.md

The core idea behind Instructor is incredibly simple: it's just a patch over the OpenAI Python SDK that adds a response_model parameter. This parameter lets you pass in a Pydantic model that describes the structure you want the LLM output mapped to. Pydantic models are defined using standard Python type hints, so there's zero new syntax to learn.
