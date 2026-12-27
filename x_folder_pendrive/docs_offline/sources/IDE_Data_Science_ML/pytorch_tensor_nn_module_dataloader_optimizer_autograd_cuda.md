# pytorch — Tensor nn.Module DataLoader optimizer autograd cuda

- Category: IDE_Data_Science_ML
- Library ID: /pytorch/pytorch
- Source: Context7 MCP

### Complete training loop using MNIST and DataLoader

Source: https://github.com/pytorch/pytorch/blob/main/docs/cpp/source/api/data/dataloader.md

Loads the MNIST dataset with normalization and stacking transforms, creates a DataLoader with two workers, and executes a 10-epoch training loop with Adam optimizer.

```cpp
#include <torch/torch.h>

int main() {
  // Load dataset
  auto dataset = torch::data::datasets::MNIST("./data")
      .map(torch::data::transforms::Normalize<>(0.1307, 0.3081))
      .map(torch::data::transforms::Stack<>());

  // Create data loader
  auto data_loader = torch::data::make_data_loader(
      std::move(dataset),
      torch::data::DataLoaderOptions().batch_size(64).workers(2));

  // Create model and optimizer
  auto model = std::make_shared<Net>();
  auto optimizer = torch::optim::Adam(model->parameters(), 0.001);

  // Training loop
  for (size_t epoch = 1; epoch <= 10; ++epoch) {
    for (auto& batch : *data_loader) {
      optimizer.zero_grad();
      auto output = model->forward(batch.data);
      auto loss = torch::nll_loss(output, batch.target);
      loss.backward();
      optimizer.step();
    }
  }
}
```

--------------------------------

### PyTorch Main Components > PyTorch Components for Basic Deep Learning

Source: https://github.com/pytorch/pytorch/blob/main/docs/source/user_guide/pytorch_main_components.md

Some of the basic PyTorch components include:

* **Tensors** - N-dimensional arrays that serve as PyTorch's fundamental
data structure. They support automatic differentiation, hardware acceleration, and provide a comprehensive API for mathematical operations.

* **Autograd** - PyTorch's automatic differentiation engine
that tracks operations performed on tensors and builds a computational
graph dynamically to be able to compute gradients.

* **Neural Network API** - A modular framework for building neural networks with pre-defined layers,
activation functions, and loss functions. The {mod}`nn.Module` base class provides a clean interface
for creating custom network architectures with parameter management.

* **DataLoaders** - Tools for efficient data handling that provide
features like batching, shuffling, and parallel data loading. They abstract away the complexities
of data preprocessing and iteration, allowing for optimized training loops.

--------------------------------

### DataLoader with sampler, collate and generator options

Source: https://github.com/pytorch/pytorch/blob/main/torch/utils/data/dataloader.py

The DataLoader class that combines a dataset and a sampler into an iterable for feeding batches to training/evaluation. It supports custom samplers and batch_samplers (e.g., for making train/test splits), collate_fn for custom batching/masking, pin_memory for CUDA transfers, and a generator for reproducible (seeded) sampling.

```python
class DataLoader(Generic[_T_co]):
    r"""
    Data loader combines a dataset and a sampler, and provides an iterable over the given dataset.

    The :class:`~torch.utils.data.DataLoader` supports both map-style and
    iterable-style datasets with single- or multi-process loading, customizing
    loading order and optional automatic batching (collation) and memory pinning.

    See :py:mod:`torch.utils.data` documentation page for more details.
# ...
    def __init__(
        self,
        dataset: Dataset[_T_co],
        batch_size: int | None = 1,
        shuffle: bool | None = None,
        sampler: Sampler | Iterable | None = None,
        batch_sampler: Sampler[list] | Iterable[list] | None = None,
        num_workers: int = 0,
        collate_fn: _collate_fn_t | None = None,
        pin_memory: bool = False,
        drop_last: bool = False,
        timeout: float = 0,
        worker_init_fn: _worker_init_fn_t | None = None,
        multiprocessing_context=None,
        generator=None,
        *,
        prefetch_factor: int | None = None,
        persistent_workers: bool = False,
        pin_memory_device: str = "",
        in_order: bool = True,
    ) -> None:
```

--------------------------------

### Tensor Autograd Functions and Attributes

Source: https://github.com/pytorch/pytorch/blob/main/docs/source/autograd.md

Attributes and methods on torch.Tensor used for gradient computation and autograd graph management.

```APIDOC
## Tensor Autograd Functions

### Attributes and Methods

- `torch.Tensor.grad` - Gradient of the tensor computed during backward passes.
- `torch.Tensor.requires_grad` - Flag indicating whether gradients need to be computed for this tensor.
- `torch.Tensor.is_leaf` - Indicates if the tensor is a leaf node in the autograd computation graph.
- `torch.Tensor.backward()` - Computes the gradient of current tensor with respect to graph leaves.
- `torch.Tensor.detach()` - Returns a new Tensor, detached from the current graph.
- `torch.Tensor.detach_()` - In-place version of `detach()`.
- `torch.Tensor.register_hook(hook)` - Registers a backward hook on the tensor.
- `torch.Tensor.register_post_accumulate_grad_hook(hook)` - Registers a hook called after gradient accumulation on a leaf tensor.
- `torch.Tensor.retain_grad()` - Enables non-leaf tensors to retain gradients after backward.
```

--------------------------------

### Move data to a specific CUDA device in a dataloader loop

Source: https://github.com/pytorch/pytorch/blob/main/docs/source/notes/cuda.md

Use this pattern to move each batch to a specific CUDA device (cuda:0) inside a training loop. This is useful for device-agnostic code when using a dataloader.

```python
cuda0 = torch.device('cuda:0')  # CUDA GPU 0
for i, x in enumerate(train_loader):
    x = x.to(cuda0)
```
