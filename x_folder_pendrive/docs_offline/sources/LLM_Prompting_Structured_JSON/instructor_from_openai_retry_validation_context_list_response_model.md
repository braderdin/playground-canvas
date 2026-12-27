# instructor — from_openai retry validation_context list response_model

- Category: LLM_Prompting_Structured_JSON
- Library ID: /567-labs/instructor
- Source: Context7 MCP

### Pass validation_context to chat.completions.create

Source: https://github.com/567-labs/instructor/blob/main/docs/tutorials/3-1-validation-rag.ipynb

Shows how to pass the text chunk as validation_context when calling the client.create endpoint with response_model=AnswerWithCitation. The context is used by the validator to check citations.

```python
resp = client.create(
    model="gpt-6-luna",
    response_model=AnswerWithCitation,
    messages=[
        {"role": "user", "content": f"Answer the question `{q}` using the text chunk\n`{text_chunk}`"},
    ],
    validation_context={"text_chunk": text_chunk},
)
```

--------------------------------

### Set validation retry limits on extraction call with max_retries

Source: https://github.com/567-labs/instructor/blob/main/docs/concepts/retrying.md

Use Instructor's built-in retry by setting max_retries on the client.create call. The example sets max_retries=1, meaning first extraction plus at most one validation retry. Uses OpenAI client with JSON mode.

```python
import instructor
from openai import OpenAI
from pydantic import BaseModel

client = instructor.from_openai(OpenAI(max_retries=2), mode=instructor.Mode.JSON)


class UserInfo(BaseModel):
    name: str
    age: int


user = client.create(
    model="gpt-6-luna",
    response_model=UserInfo,
    messages=[{"role": "user", "content": "John is 30"}],
    max_retries=1,  # First extraction plus at most one validation retry.
)
```

--------------------------------

### Error-Specific Retries with Retrying

Source: https://github.com/567-labs/instructor/blob/main/docs/concepts/retrying.md

Pass a tenacity Retrying policy to Instructor to retry on specific SDK and validation exceptions before Instructor wraps exhaustion in InstructorRetryException. Use AsyncRetrying with async clients and relevant exception classes for your SDK. This policy makes up to three Instructor attempts and disables nested OpenAI transport retries.

```python
import instructor
from openai import APIConnectionError, InternalServerError, OpenAI, RateLimitError
from pydantic import BaseModel, ValidationError
from tenacity import (
    Retrying,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
)

client = instructor.from_openai(OpenAI(max_retries=0))


class UserInfo(BaseModel):
    name: str
    age: int


user = client.create(
    model="gpt-6-luna",
    response_model=UserInfo,
    messages=[{"role": "user", "content": "John is 30"}],
    max_retries=Retrying(
        retry=retry_if_exception_type(
            (APIConnectionError, InternalServerError, RateLimitError, ValidationError)
        ),
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, max=10),
    ),
)
```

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

### Retry Validation with max_retries=2

Source: https://github.com/567-labs/instructor/blob/main/examples/validators/readme.md

Calls chat.completions.create with max_retries=2 to allow retries on validation failure.

```python
qa: QuestionAnswerNoEvil = client.chat.completions.create(
    model="gpt-6-luna",
    response_model=QuestionAnswerNoEvil,
    max_retries=2,
    messages=[
        {
            "role": "system",
            "content": "You are a system that answers questions based on the context. answer exactly what the question asks using the context.",
        },
        {
            "role": "user",
            "content": f"using the context: {context}\n\nAnswer the following question: {question}",
        },
    ],
)
```
