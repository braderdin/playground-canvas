# peft — LoraConfig get_peft_model merge_and_unload qlora

- Category: IDE_Data_Science_ML
- Library ID: /huggingface/peft
- Source: Context7 MCP

### Model storage > Merge the weights

Source: https://github.com/huggingface/peft/blob/main/docs/source/developer_guides/checkpoint.md

The most straightforward way to store the whole PEFT model is to merge the adapter weights into the base weights:

```python
merged_model = model.merge_and_unload()
merged_model.save_pretrained(...)
```

There are some disadvantages to this approach, though:

- Once [`~LoraModel.merge_and_unload`] is called, you get a basic model without any PEFT-specific functionality. This means you can't use any of the PEFT-specific methods anymore.
- You cannot unmerge the weights, load multiple adapters at once, disable the adapter, etc.
- Not all PEFT methods support merging weights.
- Some PEFT methods may generally allow merging, but not with specific settings (e.g. when using certain quantization techniques).
- The whole model will be much larger than the PEFT model, as it will contain all the base weights as well.

But inference with a merged model should be a bit faster.

--------------------------------

### Merge LoRA weights into base model with merge_and_unload

Source: https://github.com/huggingface/peft/blob/main/docs/source/package_reference/lora.md

Use merge_and_unload to combine adapter weights with the base model and eliminate inference latency. The function is not in-place, so assign the returned model to a variable. It does not keep adapter weights in memory.

```python
from transformers import AutoModelForCausalLM
from peft import PeftModel

base_model = AutoModelForCausalLM.from_pretrained("mistralai/Mistral-7B-v0.1")
peft_model_id = "alignment-handbook/zephyr-7b-sft-lora"
model = PeftModel.from_pretrained(base_model, peft_model_id)
model = model.merge_and_unload()
```

--------------------------------

### Merge adapter weights into base model with merge_and_unload()

Source: https://github.com/huggingface/peft/blob/main/docs/source/developer_guides/checkpoint.md

Merges the adapter weights into the base model and saves the whole model. After merging, the model loses PEFT-specific functionality, cannot unmerge or load multiple adapters, and may not support merging for all methods or settings. Inference should be faster.

```python
merged_model = model.merge_and_unload()
merged_model.save_pretrained(...)
```

--------------------------------

### Configure and apply LoRA with get_peft_model

Source: https://github.com/huggingface/peft/blob/main/examples/int8_training/Finetune_opt_bnb_peft.ipynb

Creates a LoraConfig with r=16, lora_alpha=32, targeting q_proj and v_proj, and wraps the model with get_peft_model. Then prints the trainable parameters.

```python
from peft import LoraConfig, get_peft_model

config = LoraConfig(
    r=16, lora_alpha=32, target_modules=["q_proj", "v_proj"], lora_dropout=0.05, bias="none", task_type="CAUSAL_LM"
)

model = get_peft_model(model, config)
print_trainable_parameters(model)
```

--------------------------------

### Prepare model for inference and merge LoRA weights

Source: https://github.com/huggingface/peft/blob/main/examples/feature_extraction/peft_lora_embedding_semantic_similarity_inference.ipynb

Moves the model to the specified device, sets it to evaluation mode, and merges the LoRA weights into the base model using merge_and_unload(). This is typically done after loading a PEFT model for inference.

```python
device = "cuda"
model.to(device)
model.eval()
model = model.merge_and_unload()
```
