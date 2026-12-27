# litellm — completion acompletion router fallback proxy cost

- Category: IDE_LLM_Agents_Audio_Vision
- Library ID: /websites/litellm_ai
- Source: Context7 MCP

### POST /chat/completions

Source: https://docs.litellm.ai/docs/completion/prompt_caching

LiteLLM Proxy endpoint for chat completions. Returns the calculated cost in the response headers as `x-litellm-response-cost`.

```APIDOC
## POST /chat/completions

### Description
LiteLLM Proxy endpoint for chat completions. Returns the calculated cost in the response headers as `x-litellm-response-cost`.

### Method
POST

### Endpoint
/chat/completions

### Parameters
#### Request Body
- **model** (string) - Required - The model to use for completion.
- **messages** (array) - Required - A list of messages comprising the conversation so far.

### Response
#### Success Response (200)
- **headers** (object) - Contains `x-litellm-response-cost` with the calculated cost.
- **body** (object) - The completion response object.

### Request Example
```python
from openai import OpenAI

client = OpenAI(
    api_key="LITELLM_PROXY_KEY", # sk-<your-litellm-api-key>..
    base_url="LITELLM_PROXY_BASE" # http://0.0.0.0:4000
)
response = client.chat.completions.with_raw_response.create(
    messages=[{
        "role": "user",
        "content": "Say this is a test",
    }],
    model="gpt-6-luna",
)
print(response.headers.get('x-litellm-response-cost'))

completion = response.parse()  # get the object that `chat.completions.create()` would have returned
print(completion)
```
```

--------------------------------

### Proxy: Retrieve cost from response headers

Source: https://docs.litellm.ai/docs/completion/prompt_caching

When using the LiteLLM Proxy, the calculated cost is returned in the response header x-litellm-response-cost. Use the OpenAI client with the proxy's base URL and API key to access it.

```python
from openai import OpenAI

client = OpenAI(
    api_key="LITELLM_PROXY_KEY", # sk-<your-litellm-api-key>..
    base_url="LITELLM_PROXY_BASE" # http://0.0.0.0:4000
)
response = client.chat.completions.with_raw_response.create(
    messages=[{
        "role": "user",
        "content": "Say this is a test",
    }],
    model="gpt-6-luna",
)
print(response.headers.get('x-litellm-response-cost'))

completion = response.parse()  # get the object that `chat.completions.create()` would have returned
print(completion)
```

--------------------------------

### Calculate Cost > Usage > PROXY

Source: https://docs.litellm.ai/docs/completion/prompt_caching

LiteLLM returns the calculated cost in the response headers - `x-litellm-response-cost`

--------------------------------

### Configure LiteLLM Proxy for Azure Model Router Cost Detection

Source: https://docs.litellm.ai/docs/providers/azure_ai/azure_model_router

Set the model in litellm_params to the full pattern azure_ai/model_router/<deployment-name> so LiteLLM identifies the request as a router request and applies the router flat cost. Required for correct cost tracking when using the LiteLLM proxy.

```yaml
# proxy_server_config.yaml
model_list:
  - model_name: model-router
    litellm_params:
      model: azure_ai/model_router/model-router  # Required for router cost detection
      api_base: https://your-endpoint.cognitiveservices.azure.com/openai/deployments/model-router/chat/completions?api-version=2025-01-01-preview
      api_key: your-api-key
```

--------------------------------

### Get Azure Model Router Cost with litellm.completion and completion_cost

Source: https://docs.litellm.ai/docs/providers/azure_ai/azure_model_router

Call litellm.completion with the full azure_ai/model_router/<deployment-name> pattern, then use completion_cost to retrieve the total cost including both model cost and router flat cost. The response.model shows the actual model used, and response._hidden_params['response_cost'] provides the detailed cost breakdown.

```python
import litellm

response = litellm.completion(
    model="azure_ai/model_router/azure-model-router",
    messages=[{"role": "user", "content": "Hello!"}],
    api_base="https://your-endpoint.cognitiveservices.azure.com/openai/v1/",
    api_key="your-api-key",
)

# The response will show the actual model used
print(f"Model used: {response.model}")  # e.g., "azure_ai/gpt-6-luna"

# Get cost (includes both model cost and router flat cost)
from litellm import completion_cost
cost = completion_cost(completion_response=response)
print(f"Total cost: ${cost}")

# Access detailed cost breakdown
if hasattr(response, '_hidden_params') and 'response_cost' in response._hidden_params:
    print(f"Response cost: ${response._hidden_params['response_cost']}")
```
