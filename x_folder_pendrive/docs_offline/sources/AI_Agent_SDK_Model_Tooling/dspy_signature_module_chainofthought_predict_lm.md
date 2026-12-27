# dspy — Signature Module ChainOfThought Predict LM

- Category: AI_Agent_SDK_Model_Tooling
- Library ID: /websites/dspy_ai
- Source: Context7 MCP

### dspy.ChainOfThought(signature, rationale_field, rationale_field_type, **config)

Source: https://dspy.ai/current/api/modules/ChainOfThought/

Constructs a ChainOfThought module that reasons before producing output. It uses native reasoning when supported by the LM, otherwise requests a short plan before answering. The result exposes reasoning via the 'reasoning' field.

```APIDOC
## Constructor: dspy.ChainOfThought

### Description
Creates a ChainOfThought module that reasons before producing the output. Uses native reasoning when supported, otherwise requests a short plan before answering. The result exposes reasoning via the `reasoning` field.

### Parameters
- **signature** (`str | type[Signature]`) - Required - The DSPy signature defining the module's inputs and outputs.
- **rationale_field** (`FieldInfo | None`) - Optional - An optional custom `FieldInfo` for the reasoning field. Its annotation and description are preserved.
- **rationale_field_type** (`type | None`) - Optional - Defaults to `dspy.Reasoning`. Pass `str` to request an explicit reasoning field instead. Ignored if `rationale_field` is provided.
- **`**config`** (`dict[str, Any]`) - Optional - Additional keyword arguments forwarded to the underlying `dspy.Predict` module.

### Example
```python
import dspy
cot = dspy.ChainOfThought("question -> answer")
result = cot(question="What is the capital of France?")
print(result.reasoning)
print(result.answer)
```
```

--------------------------------

### Use ChainOfThought instead of Predict

Source: https://dspy.ai/current/getting-started/changing-modules/

Swap the Predict module for dspy.ChainOfThought to prompt the LM to reason before answering. The signature (class-based HaikuBot) and function call stay identical, but DSPy adds a 'reasoning' output field populated by the model's rationale.

```python
reasoning_haiku_bot = dspy.ChainOfThought(HaikuBot)
result = reasoning_haiku_bot(location="Bodega Bay", mood="mysterious", season="autumn")
print(result.haiku)
```

--------------------------------

### ChainOfThought __init__ source code

Source: https://dspy.ai/current/api/modules/ChainOfThought/

Initializes the module by extending the signature with a reasoning field, using dspy.Reasoning by default or a custom rationale field/type, and creates the underlying dspy.Predict.

```python
def __init__(
    self,
    signature: str | type[Signature],
    rationale_field: FieldInfo | None = None,
    rationale_field_type: type | None = None,
    **config: dict[str, Any],
):
    super().__init__()
    signature = ensure_signature(signature)
    rationale_field_type = rationale_field_type or dspy.Reasoning
    use_default = rationale_field is None and rationale_field_type is dspy.Reasoning
    desc = "A short plan for solving the task." if use_default else "${reasoning}"
    rationale_field_type = rationale_field.annotation if rationale_field else rationale_field_type
    rationale_field = rationale_field if rationale_field else dspy.OutputField(desc=desc)
    extended_signature = signature.prepend(name="reasoning", field=rationale_field, type_=rationale_field_type)
    if use_default:
        extended_signature = extended_signature.with_updated_fields("reasoning", __dspy_reasoning_fallback="plan")
    self.predict = dspy.Predict(extended_signature, **config)
```

--------------------------------

### ChainOfThought usage example

Source: https://dspy.ai/current/api/modules/ChainOfThought/

Creates a ChainOfThought module with a simple question-answer signature, calls it with a question, and prints the reasoning and answer fields.

```python
import dspy
cot = dspy.ChainOfThought("question -> answer")
result = cot(question="What is the capital of France?")
print(result.reasoning)
print(result.answer)
```

--------------------------------

### Use DSPy Modules for Different Strategies

Source: https://dspy.ai/current/

Shows how to use different modules (Predict, ChainOfThought, ReAct) with the same signature. ReAct adds tools and a reasoning loop.

```python
# Direct completion

classify = dspy.Predict(Triage)

# Add step-by-step reasoning

classify = dspy.ChainOfThought(Triage)

# Add tools and a reasoning loop

classify = dspy.ReAct(Triage, tools=[search])
```
