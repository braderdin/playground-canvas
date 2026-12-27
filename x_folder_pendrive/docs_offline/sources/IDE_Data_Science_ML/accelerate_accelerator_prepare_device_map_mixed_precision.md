# accelerate — Accelerator prepare device_map mixed precision

- Category: IDE_Data_Science_ML
- Library ID: /huggingface/accelerate
- Source: Context7 MCP

### Define training_loop function with Accelerator

Source: https://github.com/huggingface/accelerate/blob/main/docs/source/basic_tutorials/notebook.md

Use this function to train a model with Hugging Face Accelerate, supporting mixed precision and a seed for reproducibility. It freezes the base model, prepares all components with accelerator.prepare(), and prints evaluation accuracy on the main process.

```python
def training_loop(mixed_precision="fp16", seed: int = 42, batch_size: int = 64):
    set_seed(seed)
    # Initialize accelerator
    accelerator = Accelerator(mixed_precision=mixed_precision)
    # Build dataloaders
    train_dataloader, eval_dataloader = get_dataloaders(batch_size)

    # Instantiate the model (you build the model here so that the seed also controls new weight initializations)
    model = create_model("resnet50d", pretrained=True, num_classes=len(label_to_id))

    # Freeze the base model
    for param in model.parameters():
        param.requires_grad = False
    for param in model.get_classifier().parameters():
        param.requires_grad = True

    # You can normalize the batches of images to be a bit faster
    mean = torch.tensor(model.default_cfg["mean"])[None, :, None, None]
    std = torch.tensor(model.default_cfg["std"])[None, :, None, None]

    # To make these constants available on the active device, set it to the accelerator device
    mean = mean.to(accelerator.device)
    std = std.to(accelerator.device)

    # Instantiate the optimizer
    optimizer = torch.optim.Adam(params=model.parameters(), lr=3e-2 / 25)

    # Instantiate the learning rate scheduler
    lr_scheduler = OneCycleLR(optimizer=optimizer, max_lr=3e-2, epochs=5, steps_per_epoch=len(train_dataloader))

    # Prepare everything
    # There is no specific order to remember, you just need to unpack the objects in the same order you gave them to the
    # prepare method.
    model, optimizer, train_dataloader, eval_dataloader, lr_scheduler = accelerator.prepare(
        model, optimizer, train_dataloader, eval_dataloader, lr_scheduler
    )

    # Now you train the model
    for epoch in range(5):
        model.train()
        for batch in train_dataloader:
            inputs = (batch["image"] - mean) / std
            outputs = model(inputs)
            loss = torch.nn.functional.cross_entropy(outputs, batch["label"])
            accelerator.backward(loss)
            optimizer.step()
            lr_scheduler.step()
            optimizer.zero_grad()

        model.eval()
        accurate = 0
        num_elems = 0
        for batch in eval_dataloader:
            inputs = (batch["image"] - mean) / std
            with torch.no_grad():
                outputs = model(inputs)
            predictions = outputs.argmax(dim=-1)
            accurate_preds = accelerator.gather(predictions) == accelerator.gather(batch["label"])
            num_elems += accurate_preds.shape[0]
            accurate += accurate_preds.long().sum()

        eval_metric = accurate.item() / num_elems
        # Use accelerator.print to print only on the main process.
        accelerator.print(f"epoch {epoch}: {100 * eval_metric:.2f}")
```

--------------------------------

### Initialize Accelerator with bf16

Source: https://github.com/huggingface/accelerate/blob/main/docs/source/concept_guides/training_tpu.md

Enables bf16 mixed precision at the base level by passing mixed_precision='bf16' to the Accelerator object. This sets the XLA_USE_BF16 environment variable to 1.

```python
accelerator = Accelerator(mixed_precision="bf16")
```

--------------------------------

### Enable FP8 mixed precision with Accelerator

Source: https://github.com/huggingface/accelerate/blob/main/docs/source/usage_guides/low_precision_training.md

Pass mixed_precision='fp8' to the Accelerator to enable FP8 mixed precision training.

```python
from accelerate import Accelerator
accelerator = Accelerator(mixed_precision="fp8")
```

--------------------------------

### Configuring the Accelerator

Source: https://github.com/huggingface/accelerate/blob/main/docs/source/usage_guides/low_precision_training.md

Currently two actively maintained backends for FP8 are supported (`TransformersEngine` and `torchao`), each with different capabilities and configurations.

To use either, the same core API is used. Just pass `mixed_precision="fp8"` to either the [`Accelerator`], during `accelerate config` when prompted about mixed precision, or as part of your `config.yaml` file in the `mixed_precision` key:

--------------------------------

### Load checkpoint and dispatch with device_map='auto'

Source: https://github.com/huggingface/accelerate/blob/main/docs/source/usage_guides/big_modeling.md

Loads a checkpoint into the empty model and dispatches weights across devices, starting with fastest (GPU, MPS, XPU, NPU, MLU, SDAA, MUSA) then CPU and hard drive. `device_map="auto"` fills GPU(s) first, then CPU, then disk.

```python
from accelerate import load_checkpoint_and_dispatch

model = load_checkpoint_and_dispatch(
    model, checkpoint=checkpoint_file, device_map="auto"
)
```
