# datasets — load_dataset map filter arrow huggingface streaming

- Category: IDE_Data_Science_ML
- Library ID: /llmstxt/huggingface_co_datasets_llms_txt
- Source: Context7 MCP

### Filter streaming dataset by predicate with Dataset.filter

Source: https://huggingface.co/docs/datasets/v5.2.0/stream

Filters rows in a streaming dataset using a predicate function. The example loads 'HuggingFaceFW/fineweb' in streaming mode and returns rows whose 'text' starts with 'San Francisco'.

```python
>>> from datasets import load_dataset
>>> dataset = load_dataset('HuggingFaceFW/fineweb', streaming=True, split='train')
>>> start_with_ar = dataset.filter(lambda example: example['text'].startswith('San Francisco'))
>>> next(iter(start_with_ar))
{'text': 'San Francisco 49ers cornerback Shawntae Spencer will miss the rest of the sea...}
```

--------------------------------

### Dataset.filter()

Source: https://huggingface.co/docs/datasets/v5.2.0/stream

Filters rows in a streaming dataset based on a predicate function. Returns an iterable of rows that match the condition. Can also filter by index when with_indices=True.

```APIDOC
## Dataset.filter()

### Description
Filters rows in a streaming dataset based on a predicate function. Returns an iterable of rows that match the condition. Can also filter by index when with_indices=True.

### Method
filter

### Parameters
- **predicate** (callable) - Required - A function that takes an example (and optionally an index) and returns a boolean.
- **with_indices** (bool) - Optional - If True, the predicate receives the index as a second argument.

### Returns
An iterable dataset containing only the rows that match the predicate.

### Request Example
```py
>>> from datasets import load_dataset
>>> dataset = load_dataset('HuggingFaceFW/fineweb', streaming=True, split='train')
>>> start_with_ar = dataset.filter(lambda example: example['text'].startswith('San Francisco'))
>>> next(iter(start_with_ar))
{'text': 'San Francisco 49ers cornerback Shawntae Spencer will miss the rest of the sea...}
```

### Request Example (with_indices)
```py
>>> even_dataset = dataset.filter(lambda example, idx: idx % 2 == 0, with_indices=True)
>>> list(even_dataset.take(3))
[{'text': 'How AP reported in all formats from tornado-stricken regionsMarch 8, 2012 Whe...},
 {'text': 'Car Wash For Clara! Now is your chance to help! 2 year old Clara Woodward has...},
 {'text': 'Log In Please enter your ECode to log in. Forgotten your eCode? If you create...}]
```
```

--------------------------------

### to_iterable_dataset

Source: https://huggingface.co/docs/datasets/v5.2.0/package_reference/main_classes

Get an IterableDataset from a map-style Dataset. This is equivalent to loading a dataset in streaming mode with load_dataset(), but much faster since the data is streamed from local files.

```APIDOC
## to_iterable_dataset

### Description
Get an IterableDataset from a map-style Dataset. This is equivalent to loading a dataset in streaming mode with load_dataset(), but much faster since the data is streamed from local files.

### Method
`to_iterable_dataset`

### Signature
```python
to_iterable_dataset(num_shards: typing.Optional[int] = 1)
```

### Parameters
- **num_shards** (`int`, default to `1`) - Number of shards to define when instantiating the iterable dataset. This is especially useful for big datasets to be able to shuffle properly, and also to enable fast parallel loading using a PyTorch DataLoader or in distributed setups for example. Shards are defined using `datasets.Dataset.shard()`: it simply slices the data without writing anything on disk.

### Returns
`datasets.IterableDataset` - An iterable dataset.

### Request Example
Basic usage:
```python
>>> ids = ds.to_iterable_dataset()
>>> for example in ids:
...     pass
```

With lazy filtering and processing:
```python
>>> ids = ds.to_iterable_dataset()
>>> ids = ids.filter(filter_fn).map(process_fn)  # will filter and process on-the-fly when you start iterating over the iterable dataset
>>> for example in ids:
...     pass
```

With sharding to enable efficient shuffling:
```python
>>> ids = ds.to_iterable_dataset(num_shards=64)  # the dataset is split into 64 shards to be iterated over
>>> ids = ids.shuffle(buffer_size=10_000)  # will shuffle the shards order and use a shuffle buffer for fast approximate shuffling when you start iterating
>>> for example in ids:
...     pass
```
```

--------------------------------

### Filter streaming dataset by label

Source: https://huggingface.co/docs/datasets/v5.2.0/package_reference/main_classes

Example usage of filter on a streaming dataset. It loads the rotten_tomatoes dataset in streaming mode and filters examples where the label equals 0. The filtering is applied on-the-fly when iterating, and the output shows the first three filtered examples.

```python
>>> from datasets import load_dataset
>>> ds = load_dataset("cornell-movie-review-data/rotten_tomatoes", streaming=True)
>>> ds = ds.filter(lambda x: x["label"] == 0)
>>> list(ds["train"].take(3))
[{'label': 0, 'text': 'Review: simplistic , silly and tedious .'},
 {'label': 0,
 'text': "Review: it's so laddish and juvenile , only teenage boys could possibly find it funny ."},
 {'label': 0,
 'text': 'Review: exploitative and largely devoid of the depth or sophistication that would make watching such a graphic treatment of the crimes bearable .'}]
```

--------------------------------

### Iterate over PyArrow tables from streaming dataset

Source: https://huggingface.co/docs/datasets/v5.2.0/use_with_pyarrow

For IterableDataset objects (e.g., from load_dataset with streaming=True), set format to "arrow" and iterate with iter(batch_size=...) to get PyArrow Tables.

```python
>>> ds = ds.with_format("arrow")
>>> for table in ds.iter(batch_size=2):
...     print(table)
...     break
pyarrow.Table
col_0: string
col_1: double
----
col_0: [["a","b"]]
col_1: [[0,0]]
```
