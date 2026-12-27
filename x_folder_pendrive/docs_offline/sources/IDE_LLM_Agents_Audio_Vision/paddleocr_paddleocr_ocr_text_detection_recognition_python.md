# paddleocr — PaddleOCR ocr text detection recognition python

- Category: IDE_LLM_Agents_Audio_Vision
- Library ID: /paddlepaddle/paddleocr
- Source: Context7 MCP

### Run OCR with French language via Python

Source: https://github.com/paddlepaddle/paddleocr/blob/main/docs/version3.x/algorithm/PP-OCRv5/PP-OCRv5_multi_languages.en.md

Initialize the PaddleOCR pipeline with the `lang` parameter set to 'fr' and disable document orientation classification, unwarping, and textline orientation. Then predict on an image and print/save results.

```python
from paddleocr import PaddleOCR

ocr = PaddleOCR(
    lang="fr", # Specify French recognition model with the lang parameter
    use_doc_orientation_classify=False, # Disable document orientation classification model
    use_doc_unwarping=False, # Disable text image unwarping model
    use_textline_orientation=False, # Disable text line orientation classification model
)
result = ocr.predict("https://paddle-model-ecology.bj.bcebos.com/paddlex/imgs/demo_image/general_ocr_french01.png")
for res in result:
    res.print()
    res.save_to_img("output")
    res.save_to_json("output")
```

--------------------------------

### PP-OCRv6 Text Detection - PaddlePaddle Inference

Source: https://github.com/paddlepaddle/paddleocr/blob/main/docs/quick_start.en.md

Use PaddlePaddle engine for text detection with TextDetection class. Predict on an image and print results, save image and JSON output.

```python
# Use PaddlePaddle for inference
from paddleocr import TextDetection

model = TextDetection(engine="paddle")
output = model.predict("general_ocr_001.png")
for res in output:
    res.print()
    res.save_to_img(save_path="./output/")
    res.save_to_json(save_path="./output/res.json")
```

--------------------------------

### Integrate text detection with default paddle_static engine

Source: https://github.com/paddlepaddle/paddleocr/blob/main/docs/version3.x/module_usage/text_detection.en.md

Integrates text detection into a Python project using the default paddle_static engine. Requires PaddlePaddle installation and a local example image.

```python
from paddleocr import TextDetection
model = TextDetection()
output = model.predict("general_ocr_001.png", batch_size=1)
for res in output:
    res.print()
    res.save_to_img(save_path="./output/")
    res.save_to_json(save_path="./output/res.json")
```

--------------------------------

### Predict result exposes `rec_texts` as a list of recognized strings

Source: https://github.com/paddlepaddle/paddleocr/blob/main/tests/pipelines/test_ocr.py

The PaddleOCR 3.x Python test shows the result structure of `PaddleOCR.predict(...)`: each result entry is a dict whose `rec_texts` key is a list of strings (one per detected text line), alongside `dt_polys`/`rec_polys`/`rec_scores`. It also asserts directly that `PaddleOCR(lang="hi", ...)` maps to the `devanagari_PP-OCRv3_mobile_rec` recognition model.

```python
    result = ocr_engine.predict(str(image_path))

    check_simple_inference_result(result)
    res = result[0]
    assert len(res["dt_polys"]) > 0
    assert isinstance(res["rec_texts"], list)
    assert len(res["rec_texts"]) > 0
    for text in res["rec_texts"]:
        assert isinstance(text, str)
# ...
    ocr_engine = PaddleOCR(lang="hi", ocr_version="PP-OCRv3")
    assert ocr_engine._params["text_detection_model_name"] == "PP-OCRv3_mobile_det"
    assert (
        ocr_engine._params["text_recognition_model_name"]
        == "devanagari_PP-OCRv3_mobile_rec"
    )
```

--------------------------------

### 3. Quick Start

Source: https://github.com/paddlepaddle/paddleocr/blob/main/docs/version3.x/module_usage/text_detection.en.md

You can also integrate the model inference into your project. Before running the following code, download the [example image](https://paddle-model-ecology.bj.bcebos.com/paddlex/imgs/demo_image/general_ocr_001.png) locally.

python
from paddleocr import TextDetection
model = TextDetection()
output = model.predict("general_ocr_001.png", batch_size=1)
for res in output:
    res.print()
    res.save_to_img(save_path="./output/")
    res.save_to_json(save_path="./output/res.json")


The example above uses the <code>paddle_static</code> inference engine by default. To run it, first install PaddlePaddle by following [PaddlePaddle Framework Installation](../paddlepaddle_installation.en.md).

If you choose `transformers` as the inference engine, make sure the Transformers environment is configured, and then run the following code:

python
from paddleocr import TextDetection
model = TextDetection(engine="transformers")
output = model.predict("general_ocr_001.png", batch_size=1)
for res in output:
    res.print()
    res.save_to_img(save_path="./output/")
    res.save_to_json(save_path="./output/res.json")


If you choose `onnxruntime` as the inference engine, make sure the ONNX Runtime environment is configured, and then run the following code:

python
from paddleocr import TextDetection
model = TextDetection(engine="onnxruntime")
output = model.predict("general_ocr_001.png", batch_size=1)
for res in output:
    res.print()
    res.save_to_img(save_path="./output/")
    res.save_to_json(save_path="./output/res.json")


In most scenarios, the default `paddle_static` inference engine delivers better inference performance and is the recommended first choice.

If you want to use the trained model with the `paddle_dynamic` or `transformers` engine, refer to the [Weight Conversion](#52-weight-conversion) section in the [Inference Engine](#5-inference-engine) section below to convert the model from the `pdparams` format to the `safetensors` format using PaddleX.
