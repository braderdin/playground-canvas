# rapidocr — python inference text detection recognition

- Category: Computer_Vision_ONNX_OCR
- Library ID: /rapidai/rapidocr
- Source: Context7 MCP

### Run OCR on an image URL with RapidOCR

Source: https://github.com/rapidai/rapidocr/blob/main/assets/RapidOCRDemo.ipynb

Creates a RapidOCR engine, processes an image from a URL with word and single character boxes enabled, prints the result, and saves a visualization to 'vis_result.jpg'.

```python
from rapidocr import RapidOCR

engine = RapidOCR()

img_url = "https://img1.baidu.com/it/u=3619974146,1266987475&fm=253&fmt=auto&app=138&f=JPEG?w=500&h=516"
result = engine(img_url, return_word_box=True, return_single_char_box=True)
print(result)

result.vis("vis_result.jpg")
```

--------------------------------

### Python usage with RapidOCR engine

Source: https://github.com/rapidai/rapidocr/blob/main/README.md

Initialize the RapidOCR engine and perform OCR on an image URL. The result object supports printing and saving a visualization with vis().

```python
from rapidocr import RapidOCR

engine = RapidOCR()

img_url = "https://www.modelscope.cn/models/RapidAI/RapidOCR/resolve/master/resources/test_files/ch_en_num.jpg"
result = engine(img_url)
print(result)

result.vis("vis_result.jpg")
```

--------------------------------

### Run OCR with PyTorch engine

Source: https://github.com/rapidai/rapidocr/blob/main/docker/README.md

Starts a shell in the pytorch container and runs a Python one-liner that configures RapidOCR to use the PyTorch engine for detection, classification, and recognition. Useful when you need to use a specific engine type.

```bash
make shell-pytorch
# Inside container:
python -c "
from rapidocr import RapidOCR, EngineType
engine = RapidOCR(params={
    'Det.engine_type': EngineType.TORCH,
    'Cls.engine_type': EngineType.TORCH,
    'Rec.engine_type': EngineType.TORCH,
})
result = engine('tests/test_files/ch_en_num.jpg')
print(result)
"
```

--------------------------------

### Run OCR from the command line with onnxruntime-cpu

Source: https://github.com/rapidai/rapidocr/blob/main/docker/README.md

Starts a shell in the onnxruntime-cpu container and runs a Python one-liner to perform OCR on a test image. The command uses the default engine (ONNX Runtime) and prints the result.

```bash
make shell-onnxruntime-cpu
# Inside container:
python -c "
from rapidocr import RapidOCR
engine = RapidOCR()
result = engine('tests/test_files/ch_en_num.jpg')
print(result)
"
```

--------------------------------

### Recognition-only inference loop (batching, resizing, CTC postprocess)

Source: https://github.com/rapidai/rapidocr/blob/main/python/rapidocr/ch_ppocr_rec/main.py

TextRecognizer.__call__ processes only the recognizer stage: crops are sorted by aspect ratio and batched, each image is resized/normalized via resize_norm_img against the batch max_wh_ratio, then fed to the ONNX session (infer_argmax) whose logits are decoded by the CTC postprocess_op.

```python
        for beg_img_no in range(0, img_num, batch_num):
            end_img_no = min(img_num, beg_img_no + batch_num)

            # Parameter Alignment for PaddleOCR
            imgC, imgH, imgW = self.rec_image_shape[:3]
            max_wh_ratio = imgW / imgH
            wh_ratio_list = []
            for ino in range(beg_img_no, end_img_no):
                h, w = img_list[indices[ino]].shape[0:2]
                wh_ratio = w * 1.0 / h
                max_wh_ratio = max(max_wh_ratio, wh_ratio)
                wh_ratio_list.append(wh_ratio)

            norm_img_batch = []
            for ino in range(beg_img_no, end_img_no):
                norm_img = self.resize_norm_img(img_list[indices[ino]], max_wh_ratio)
                norm_img_batch.append(norm_img[np.newaxis, :])
            norm_img_batch = np.concatenate(norm_img_batch).astype(np.float32)

            preds = self.session.infer_argmax(norm_img_batch)
            line_results, word_results = self.postprocess_op(
                preds,
                return_word_box,
                wh_ratio_list=wh_ratio_list,
                max_wh_ratio=max_wh_ratio,
            )
```
