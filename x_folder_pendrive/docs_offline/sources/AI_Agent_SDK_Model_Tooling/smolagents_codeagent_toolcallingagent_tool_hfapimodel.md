# smolagents — CodeAgent ToolCallingAgent tool HfApiModel

- Category: AI_Agent_SDK_Model_Tooling
- Library ID: /huggingface/smolagents
- Source: Context7 MCP

### Agents

Source: https://github.com/huggingface/smolagents/blob/main/docs/source/en/reference/agents.md

We provide two types of agents, based on the main [`Agent`] class.
  - [`CodeAgent`] writes its tool calls in Python code (this is the default).
  - [`ToolCallingAgent`] writes its tool calls in JSON.

Both require arguments `model` and list of tools `tools` at initialization.

--------------------------------

### CodeAgent

Source: https://github.com/huggingface/smolagents/blob/main/docs/source/en/reference/agents.md

An agent that writes its tool calls in Python code. This is the default agent type.

```APIDOC
## CodeAgent

### Description
An agent that writes its tool calls in Python code. This is the default agent type.

### Initialization
Requires `model` and `tools` arguments.

### Parameters
- **model** - The model used for reasoning.
- **tools** - List of tools available to the agent.

### Usage
Instantiate with a model and a list of tools.
```

--------------------------------

### ToolCallingAgent

Source: https://github.com/huggingface/smolagents/blob/main/docs/source/en/reference/agents.md

An agent that writes its tool calls in JSON.

```APIDOC
## ToolCallingAgent

### Description
An agent that writes its tool calls in JSON.

### Initialization
Requires `model` and `tools` arguments.

### Parameters
- **model** - The model used for reasoning.
- **tools** - List of tools available to the agent.

### Usage
Instantiate with a model and a list of tools.
```

--------------------------------

### How do multi-step agents work?

Source: https://github.com/huggingface/smolagents/blob/main/docs/source/en/conceptual_guides/react.md

We implement two versions of agents:
- [`CodeAgent`] generates its tool calls as Python code snippets.
- [`ToolCallingAgent`] writes its tool calls as JSON, as is common in many frameworks. Depending on your needs, either approach can be used. For instance, web browsing often requires waiting after each page interaction, so JSON tool calls can fit well.

--------------------------------

### Use InferenceClientModel with CodeAgent

Source: https://github.com/huggingface/smolagents/blob/main/docs/source/en/guided_tour.md

Initialize a CodeAgent with InferenceClientModel. Requires a HF_TOKEN or token argument; free accounts include credits, PRO raises limits. Optionally specify a provider like 'together' or 'sambanova'.

```python
from smolagents import CodeAgent, InferenceClientModel

model_id = "meta-llama/Llama-3.3-70B-Instruct"

model = InferenceClientModel(model_id=model_id, token="<YOUR_HUGGINGFACEHUB_API_TOKEN>") # You can choose to not pass any model_id to InferenceClientModel to use a default model
# you can also specify a particular provider e.g. provider="together" or provider="sambanova"
agent = CodeAgent(tools=[], model=model, add_base_tools=True)

agent.run(
    "Could you give me the 118th number in the Fibonacci sequence?",
)
```
