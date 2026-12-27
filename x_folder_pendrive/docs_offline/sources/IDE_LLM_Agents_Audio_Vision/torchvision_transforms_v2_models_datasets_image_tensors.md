# torchvision — transforms v2 models datasets image tensors

- Category: IDE_LLM_Agents_Audio_Vision
- Library ID: /pytorch/vision
- Source: Context7 MCP

### Apply torchvision.transforms.v2 pipeline for image classification

Source: https://github.com/pytorch/vision/blob/main/docs/source/transforms.rst

Constructs an image transform pipeline using Compose with resizing, flipping, dtype scaling, and normalization. Transforms an input image tensor for image classification tasks.

```python
# Image Classification
import torch
from torchvision.transforms import v2

H, W = 32, 32
img = torch.randint(0, 256, size=(3, H, W), dtype=torch.uint8)

transforms = v2.Compose([
    v2.RandomResizedCrop(size=(224, 224), antialias=True),
    v2.RandomHorizontalFlip(p=0.5),
    v2.ToDtype(torch.float32, scale=True),
    v2.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])
img = transforms(img)
```

--------------------------------

### Construct an optimized v2 transform pipeline with Compose

Source: https://github.com/pytorch/vision/blob/main/docs/source/transforms.rst

Constructs a typical high-performance transform pipeline using torchvision.transforms.v2. Operates on uint8 tensors for resizing before scaling to float32 for normalization, providing optimal throughput when used with torch.utils.data.DataLoader with num_workers > 0.

```python
from torchvision.transforms import v2
transforms = v2.Compose([
    v2.ToImage(),  # Convert to tensor, only needed if you had a PIL image
    v2.ToDtype(torch.uint8, scale=True),  # optional, most input are already uint8 at this point
    # ...
    v2.RandomResizedCrop(size=(224, 224), antialias=True),  # Or Resize(antialias=True)
    # ...
    v2.ToDtype(torch.float32, scale=True),  # Normalize expects float input
    v2.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
])
```

--------------------------------

### Supported input types and conventions

Source: https://github.com/pytorch/vision/blob/main/docs/source/transforms.rst

Most transformations accept both [PIL](https://pillow.readthedocs.io) images
and tensor inputs. Both CPU and CUDA tensors are supported.
The result of both backends (PIL or Tensors) should be very
close. In general, we recommend relying on the tensor backend [for
performance](#transforms-perf).  The [conversion transforms](#conversion-transforms) may be used to convert to and from PIL images, or for
converting dtypes and ranges.

Tensor image are expected to be of shape `(C, H, W)`, where `C` is the
number of channels, and `H` and `W` refer to height and width. Most
transforms support batched tensor input. A batch of Tensor images is a tensor of
shape `(N, C, H, W)`, where `N` is a number of images in the batch. The
[v2](#v1-or-v2) transforms generally accept an arbitrary number of leading
dimensions `(..., C, H, W)` and can handle batched images or batched videos.

--------------------------------

### Transforming images, videos, boxes and more

Source: https://github.com/pytorch/vision/blob/main/docs/source/transforms.rst

Torchvision supports common computer vision transformations in the
`torchvision.transforms.v2` module. Transforms can be used to transform and
augment data, for both training or inference. The following objects are
supported:

- Images as pure tensors, `Image` or PIL image
- Videos as `Video`
- Axis-aligned and rotated bounding boxes as `BoundingBoxes`
- Segmentation and detection masks as `Mask`
- KeyPoints as `KeyPoints`.

--------------------------------

### V1 or V2? Which one should I use?

Source: https://github.com/pytorch/vision/blob/main/docs/source/transforms.rst

**TL;DR** We recommend using the `torchvision.transforms.v2` transforms
instead of those in `torchvision.transforms`. They’re faster and they can do
more things. Just change the import and you should be good to go. Moving
forward, new features and improvements will only be considered for the v2
transforms.

In Torchvision 0.15 (March 2023), we released a new set of transforms available
in the `torchvision.transforms.v2` namespace. These transforms have a lot of
advantages compared to the v1 ones (in `torchvision.transforms`):

- They can transform images **and also** bounding boxes, masks, videos and
  keypoints. This provides support for tasks beyond image classification:
  detection, segmentation, video classification, pose estimation, etc. See
  sphx_glr_auto_examples_transforms_plot_transforms_getting_started.py
  and sphx_glr_auto_examples_transforms_plot_transforms_e2e.py.
- They support more transforms like `CutMix`
  and `MixUp`. See
  sphx_glr_auto_examples_transforms_plot_cutmix_mixup.py.
- They’re [faster](#transforms-perf).
- They support arbitrary input structures (dicts, lists, tuples, etc.).
- Future improvements and features will be added to the v2 transforms only.

These transforms are **fully backward compatible** with the v1 ones, so if
you’re already using tranforms from `torchvision.transforms`, all you need to
do to is to update the import to `torchvision.transforms.v2`. In terms of
output, there might be negligible differences due to implementation differences.
