# timm — create_model pretrained transforms feature extraction

- Category: IDE_LLM_Agents_Audio_Vision
- Library ID: /huggingface/pytorch-image-models
- Source: Context7 MCP

### Create and use timm models with create_model

Source: https://github.com/huggingface/pytorch-image-models/blob/main/hfdocs/source/reference/models.mdx

Shows how to create models by name, pass model-specific arguments, discover models, and use forward_features/forward_head, reset_classifier, and set_input_size. The tag selects the pretrained config and weights; without a tag the default tag is used. The data config from resolve_model_data_config is used to build a matching transform.

```python
import torch
import timm

# Random init (pretrained=False is the default). The tag selects the pretrained cfg, and the weights loaded with
# pretrained=True. Without a tag the architecture's default tag is used.
model = timm.create_model('vit_tiny_patch16_224.augreg_in21k_ft_in1k')
print(model.pretrained_cfg['mean'], model.pretrained_cfg['crop_pct'])  # (0.5, 0.5, 0.5) 0.9

# Model arguments pass through to the model class, a 10 class head, single channel input and regularization.
model = timm.create_model('resnet50', num_classes=10, in_chans=1, drop_rate=0.2, drop_path_rate=0.05)

# Discover models, filters are fnmatch wildcards.
timm.list_models('convnext*')  # architecture names
timm.list_pretrained('resnet50.*')  # architecture.tag names w/ pretrained weights
timm.list_models(module='vision_transformer', pretrained=True)

# Image preprocessing to match the model's pretrained cfg (input size, interpolation, crop, mean / std).
model = timm.create_model('vit_tiny_patch16_224.augreg_in21k_ft_in1k')
data_config = timm.data.resolve_model_data_config(model)
transform = timm.data.create_transform(**data_config, is_training=False)

x = torch.randn(2, 3, 224, 224)
features = model.forward_features(x)  # unpooled features, (2, 197, 192)
pre_logits = model.forward_head(features, pre_logits=True)  # pooled features, (2, 192)
logits = model.forward_head(features)  # same as model(x), (2, 1000)

model.reset_classifier(5)  # replace the classifier w/ a new 5 class one
model.set_input_size(img_size=(384, 384))  # resample the position embedding for a new resolution
logits = model(torch.randn(2, 3, 384, 384))  # (2, 5)
```

--------------------------------

### Create a feature map extraction model with features_only=True

Source: https://github.com/huggingface/pytorch-image-models/blob/main/hfdocs/source/feature_extraction.mdx

Creates a feature backbone from any timm model by passing features_only=True. The model outputs feature maps at multiple scales; by default most models output up to 5 features with a reduction of 32. The output shapes show the feature maps for resnest26d.

```python
>>> import torch
>>> import timm
>>> m = timm.create_model('resnest26d', features_only=True, pretrained=True)
>>> o = m(torch.randn(2, 3, 224, 224))
>>> for x in o:
...     print(x.shape)
```

```text
torch.Size([2, 64, 112, 112])
torch.Size([2, 256, 56, 56])
torch.Size([2, 512, 28, 28])
torch.Size([2, 1024, 14, 14])
torch.Size([2, 2048, 7, 7])
```

--------------------------------

### Extract features with forward_features

Source: https://github.com/huggingface/pytorch-image-models/blob/main/hfdocs/source/quickstart.mdx

Calls forward_features on a pretrained model to bypass the head classifier and global pooling, returning feature maps. The output shape is shown for a 224x224 input.

```python
>>> import timm
>>> import torch
>>> x = torch.randn(1, 3, 224, 224)
>>> model = timm.create_model('mobilenetv3_large_100', pretrained=True)
>>> features = model.forward_features(x)
>>> print(features.shape)
torch.Size([1, 960, 7, 7])
```

--------------------------------

### Create transform from model data config

Source: https://github.com/huggingface/pytorch-image-models/blob/main/hfdocs/source/quickstart.mdx

Builds the model-specific transform by passing the resolved data config to create_transform. The output shows the composed transform steps.

```python
>>> data_cfg = timm.data.resolve_model_data_config(model)
>>> transform = timm.data.create_transform(**data_cfg)
>>> transform
Compose(
    Resize(size=256, interpolation=bicubic, max_size=None, antialias=True)
    CenterCrop(size=(224, 224))
    MaybeToTensor()
    Normalize(mean=tensor([0.4850, 0.4560, 0.4060]), std=tensor([0.2290, 0.2240, 0.2250]))
)
```

--------------------------------

### Create a pretrained MobileNetV3 model and its data transform

Source: https://github.com/huggingface/pytorch-image-models/blob/main/hfdocs/source/quickstart.mdx

Creates a pretrained 'mobilenetv3_large_100' model in evaluation mode and builds the corresponding data transform using timm's data utilities. The transform is configured from the model's data config.

```python
>>> model = timm.create_model('mobilenetv3_large_100', pretrained=True).eval()
>>> transform = timm.data.create_transform(
    **timm.data.resolve_model_data_config(model)
)
```
