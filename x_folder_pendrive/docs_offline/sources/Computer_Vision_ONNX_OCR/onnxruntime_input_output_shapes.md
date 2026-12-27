# onnxruntime — input output shapes

- Category: Computer_Vision_ONNX_OCR
- Library ID: /microsoft/onnxruntime
- Source: Context7 MCP

### com.microsoft.RestorePadding

Source: https://github.com/microsoft/onnxruntime/blob/main/docs/ContribOperators.md

Restores padding by filling padding tokens with zeros. Takes an input tensor of shape (total_tokens, hidden_size) and a token_offset tensor of shape (batch_size, sequence_length) to produce an output of shape (batch_size, sequence_length, hidden_size).

```APIDOC
## com.microsoft.RestorePadding

### Description
Restore paddings and fill padding with zeros.

### Inputs
- **input** (T) - Input tensor with shape (total_tokens, hidden_size)
- **token_offset** (M) - Offset of non-padding tokens and paddings. Its shape is (batch_size, sequence_length)

### Outputs
- **output** (T) - output tensor with shape (batch_size, sequence_length, hidden_size)

### Type Constraints
- **T** : tensor(float), tensor(float16) - Constrain input and output types to float tensors.
- **M** : tensor(int32) - Constrain token_offset to integer types

```

--------------------------------

### com.microsoft.GridSample

Source: https://github.com/microsoft/onnxruntime/blob/main/docs/ContribOperators.md

Given an `input` and a flow-field `grid`, computes the `output` using `input` values and pixel locations from `grid`.
        Currently, only spatial (4-D) inputs are supported. For `input` with shape (N, C, H, W) and `grid` with shape (N, H_out, W_out, 2),
        the `output` will have shape (N, C, H_out, W_out).
        For each output location `output[n, :, h, w]`, the size-2 vector `grid[n, h, w]` specifies `input` pixel locations `x` and `y`,
        which are used to interpolate the output value `output[n, :, h, w]`.
        The GridSample operator is often used in doing grid generator and sampler in the [Spatial Transformer Networks](https://arxiv.org/abs/1506.02025).
        See also in [torch.nn.functional.grid_sample](https://pytorch.org/docs/master/generated/torch.nn.functional.grid_sample.html#torch-nn-functional-grid-sample).

--------------------------------

### com.microsoft.CropAndResize

Source: https://github.com/microsoft/onnxruntime/blob/main/docs/ContribOperators.md

Extracts crops from the input image tensor and resizes them using bilinear or nearest neighbor sampling to a common output size. Returns a 4-D tensor of shape (num_boxes, crop_height, crop_width, depth).

```APIDOC
## com.microsoft.CropAndResize

### Description
Extracts crops from the input image tensor and resizes them using bilinear sampling or nearest neighbor sampling (possibly with aspect ratio change) to a common output size specified by crop_height and crop_width. Returns a tensor with crops from the input image at positions defined at the bounding box locations in boxes. The cropped boxes are all resized (with bilinear or nearest neighbor interpolation) to a fixed size = [crop_height, crop_width]. The result is a 4-D tensor [num_boxes, crop_height, crop_width, depth]. The resizing is corner aligned.

### Version
This version of the operator has been available since version 1 of the 'com.microsoft' operator set.

### Attributes
- **extrapolation_value** (float) - Value used for extrapolation, when applicable. Default is 0.0f.
- **mode** (string) - The pooling method. Two modes are supported: 'bilinear' and 'nearest'. Default is 'bilinear'.

### Inputs
- **X** (T1) - Input data tensor from the previous operator; 4-D feature map of shape (N, C, H, W), where N is the batch size, C is the number of channels, and H and W are the height and the width of the data.
- **rois** (T1) - RoIs (Regions of Interest) to pool over; rois is 2-D input of shape (num_rois, 4) given as [[y1, x1, y2, x2], ...]. The RoIs' coordinates are normalized in the coordinate system of the input image. Each coordinate set has a 1:1 correspondence with the 'batch_indices' input.
- **batch_indices** (T2) - 1-D tensor of shape (num_rois,) with each element denoting the index of the corresponding image in the batch.
- **crop_size** (T2) - 1-D tensor of 2 elements: [crop_height, crop_width]. All cropped image patches are resized to this size. Both crop_height and crop_width need to be positive.

### Outputs
- **Y** (T1) - RoI pooled output, 4-D tensor of shape (num_rois, C, crop_height, crop_width). The r-th batch element Y[r-1] is a pooled feature map corresponding to the r-th RoI X[r-1].

### Type Constraints
- **T1** : tensor(float16), tensor(float), tensor(double) - Constrain types to float tensors.
- **T2** : tensor(int32) - Constrain types to int tensors.

```

--------------------------------

### com.microsoft.VarlenCausalConvWithState

Source: https://github.com/microsoft/onnxruntime/blob/main/docs/ContribOperators.md

Stateful causal depthwise convolution over a packed, token-major batch of variable-length sequences, supporting CUDA and WebGPU. It processes input and output tensors of shape (total_tokens, channels) with a cumulative sequence length tensor to define sequence boundaries.

```APIDOC
## com.microsoft.VarlenCausalConvWithState

### Description
Stateful causal depthwise convolution over a packed, token-major batch of variable-length sequences (CUDA and WebGPU). The convolution never reads across a sequence boundary. It requires an initial state and produces a final state, with optional state update capture for rollback scenarios.

### Inputs
- **input** - Shape (total_tokens, channels).
- **cumulative_sequence_length** - Device-resident int32 tensor of shape (batch_size + 1); sequence i occupies [cumulative_sequence_length[i], cumulative_sequence_length[i + 1]). Every sequence contributes at least one token.
- **weight** - Shape (channels, 1, kernel_size).
- **bias** (optional) - Shape (channels).
- **initial_state** - Required, shape (batch_size, channels, state_length), where state_length = (kernel_size - 1) * dilation. Contains committed raw activation samples immediately preceding this call.
- **state_update_capacity** - When positive, capture_count is required with shape (batch_size), and state_update has shape (batch_size, state_update_capacity, channels).
- **capture_count** - Required when state_update_capacity is positive; shape (batch_size). Forbidden when state_update_capacity is zero.
- **state_update** - Shape (batch_size, state_update_capacity, channels). Contains original local input token values in slots [0, clamp(capture_count[b], 0, min(state_update_capacity, sequence_length[b]))). All remaining slots are zero.

### Outputs
- **final_state** - Same shape and type as initial_state, fully written with the state after each sequence's final token. May use the same allocation as initial_state.

### Attributes
- **activation** (optional) - Supports none, SiLU, and Swish.
- **dilation** - Spaces the kernel taps along the sequence axis. Default is 1 (undilated).

### Behavior
- Each GPU work item validates cumulative_sequence_length[0] == 0, cumulative_sequence_length[batch_size] == total_tokens, and its local range 0 <= start <= end <= total_tokens before accessing input, state, or output. Malformed offsets cause affected work to return without those accesses; outputs are unspecified.
- In-place execution (initial_state and final_state sharing allocation) is transaction-safe only when the whole operator call is unconditionally committed; a caller that may select a prefix or roll back must preserve initial_state and replay the compact state update.
```

--------------------------------

### com.microsoft.Tokenizer

Source: https://github.com/microsoft/onnxruntime/blob/main/docs/ContribOperators.md

Tokenizer divides each string in X into a vector of strings along the last axis. It supports two operation modes: separator-based and token expression-based. The output shape depends on the input shape and the maximum number of tokens found.

```APIDOC
## com.microsoft.Tokenizer

### Description
Tokenizer divides each string in X into a vector of strings along the last axis. Allowed input shapes are [C] and [N, C]. If the maximum number of tokens found per input string is D, the output shape would be [N, C, D] when input shape is [N, C]. Similarly, if input shape is [C] then the output should be [C, D]. Tokenizer has two different operation modes. The first mode is selected when "tokenexp" is not set and "separators" is set. If "tokenexp" is set and "separators" is not set, the second mode will be used. The first mode breaks each input string into tokens by matching and removing separators. "separators" is a list of strings which are RE2 regular expressions. "tokenexp" is a single RE2 regular expression. Let's assume "separators" is [" "] and consider an example. If input is ["Hello World", "I love computer science !"] whose shape is [2], then the output would be [["Hello", "World", padvalue, padvalue, padvalue], ["I", "love", "computer", "science", "!"]] whose shape is [2, 5] because you can find at most 5 tokens per input string. Note that the input at most can have two axes, so 3-D and higher dimension are not supported. If "separators" contains a single empty string, the Tokenizer will enter into character tokenization mode. This means all strings will be broken apart into individual characters. Similarly, if "tokenexp" is set to "." (match any single character), character tokenization mode is used. For each input string, the second mode searches matches of "tokenexp" and each match will be a token in Y. The matching of "tokenexp" is conducted greedily (i.e., a match should be as long as possible). This operator searches for the first match starting from the beginning of the considered string, and then launches another search starting from the first remained character after the first matched token. If no match found, this operator will remove the first character from the remained string and do another search. This procedure will be repeated until reaching the end of the considered string. Let's consider another example to illustrate the effect of setting "mark" to true. If input is ["Hello", "World"], then the corresponding output would be [0x02, "Hello", "World", 0x03]. This implies that if mark is true, [C]/[N, C] - input's output shape becomes [C, D+2]/[N, C, D+2]. If tokenizer removes the entire content of [C]-input, it will produce [[]]. I.e. the output shape should be [C][0] or [N][C][0] if input shape was [N][C]. If the tokenizer receives empty input of [0] then the output is [0] if empty input of [N, 0] then [N, 0].

### Version
This version of the operator has been available since version 1 of the 'com.microsoft' operator set.

### Attributes
- **mark** (int) - Required - Boolean whether to mark the beginning/end character with start of text character (0x02)/end of text character (0x03).
- **mincharnum** (int) - Required - Minimum number of characters allowed in the output. For example, if mincharnum is 2, tokens such as "A" and "B" would be ignored.
- **pad_value** (string) - Required - The string used to pad output tensors when the tokens extracted doesn't match the maximum number of tokens found. If start/end markers are needed, padding will appear outside the markers.
- **separators** (list of strings) - Optional - An optional list of strings attribute that contains a list of separators - RE2 regular expressions to match separators. Two consecutive segments in X connected by a separator would be divided into two tokens. For example, if the input is "Hello World!" and this attribute contains only one space character, the corresponding output would be ["Hello", "World!"]. To achieve character-level tokenization, one should set the 'separators' to [""], which contains an empty string.
- **tokenexp** (string) - Optional - An optional string. Token's regular expression in RE2 format (https://github.com/google/re2/wiki/Syntax). If set, tokenizer may produce tokens matching the specified pattern. Note that one and only one of 'tokenexp' and 'separators' should be set. If tokenexp is ".", the tokenizer enters character tokenization mode.

### Inputs
- **X** (T) - Strings to tokenize

### Outputs
- **Y** (T) - Tokenized strings

### Type Constraints
- **T** : tensor(string) - Input/Output is a string tensor

```
