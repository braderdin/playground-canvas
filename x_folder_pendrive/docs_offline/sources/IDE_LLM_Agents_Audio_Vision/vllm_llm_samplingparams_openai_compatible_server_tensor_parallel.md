# vllm — LLM SamplingParams openai compatible server tensor_parallel

- Category: IDE_LLM_Agents_Audio_Vision
- Library ID: /websites/vllm_ai_en_stable
- Source: Context7 MCP

### Serve vLLM on Ray cluster with total tensor parallel size

Source: https://docs.vllm.ai/en/stable/serving/parallelism_scaling/

Alternatively, set tensor_parallel_size to the total number of GPUs in the cluster. Example for 16 GPUs total.

```bash
vllm serve /path/to/the/model/in/the/container \
     --tensor-parallel-size 16 \
     --distributed-executor-backend ray
```

--------------------------------

### `--enable-batch-sharded-sampling`, `--disable-batch-sharded-sampling`

Source: https://docs.vllm.ai/en/stable/cli/bench/forward/

Use sharded sampling across tensor parallel ranks. Each rank samples a slice of the batch instead of every rank sampling all of it. Currently defaults to False if not set. Enabling it explicitly raises when the config cannot support it (`tensor_parallel_size` must be > 1, `max_num_seqs` at least `tensor_parallel_size`, and `max_logprobs` non-negative). Models opt in by implementing `compute_logits_local`.

--------------------------------

### Run multi-GPU inference with tensor_parallel_size in LLM

Source: https://docs.vllm.ai/en/stable/serving/parallelism_scaling/

Set tensor_parallel_size to the desired GPU count for multi-GPU inference. The example runs inference on 4 GPUs using the facebook/opt-13b model.

```python
from vllm import LLM
llm = LLM("facebook/opt-13b", tensor_parallel_size=4)
output = llm.generate("San Francisco is a")
```

--------------------------------

### SamplingParams

Source: https://docs.vllm.ai/en/stable/api/vllm/

Sampling parameters for text generation. Follows the OpenAI text completion API sampling parameters and additionally supports beam search.

```APIDOC
## SamplingParams

### Description
Sampling parameters for text generation. Overall, we follow the sampling parameters from the OpenAI text completion API. In addition, we support beam search, which is not supported by OpenAI.

### Methods
- **clone** – If skip_clone is True, uses shallow copy instead of deep copy.
- **for_sampler_warmup** – Set parameters to exercise all sampler logic.
- **update_from_generation_config** – Update if there are non-default values from generation_config.

### Attributes
- **allowed_token_ids** (list[int] | None) – If provided, the engine will construct a logits processor which only
- **bad_words** (list[str] | None) – Words that are not allowed to be generated. More precisely, only the
- **detokenize** (bool) – Whether to detokenize the output.
- **extra_args** (dict[str, Any] | None) – Arbitrary additional args, that can be used by custom sampling
- **flat_logprobs** (bool) – Whether to return logprobs in flatten format (i.e. FlatLogprob)
- **frequency_penalty** (float) – Penalizes new tokens based on their frequency in the generated text so
- **ignore_eos** (bool) – Whether to ignore the EOS token and continue generating
- **include_stop_str_in_output** (bool) – Whether to include the stop strings in output text.
- **logit_bias** (dict[int, float] | None) –
```

--------------------------------

### Parallel Configuration

Source: https://docs.vllm.ai/en/stable/api/vllm/config/parallel/

### `enable_batch_sharded_sampling = None` `class-attribute` `instance-attribute` ¶

Use sharded sampling across tensor parallel ranks. Each rank samples a slice of the batch instead of every rank sampling all of it. Currently defaults to False if not set. Enabling it explicitly raises when the config cannot support it (`tensor_parallel_size` must be > 1, `max_num_seqs` at least `tensor_parallel_size`, and `max_logprobs` non-negative). Models opt in by implementing `compute_logits_local`.
