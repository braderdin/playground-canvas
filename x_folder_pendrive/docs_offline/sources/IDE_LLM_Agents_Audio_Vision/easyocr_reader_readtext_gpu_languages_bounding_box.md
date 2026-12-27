# easyocr — Reader readtext gpu languages bounding box

- Category: IDE_LLM_Agents_Audio_Vision
- Library ID: /jaidedai/easyocr
- Source: Context7 MCP

### Example output of readtext

Source: https://github.com/jaidedai/easyocr/blob/master/README.md

Shows the list format of the output from reader.readtext('chinese.jpg'). Each item contains a bounding box, the detected text, and the confidence level.

```bash
[([[189, 75], [469, 75], [469, 165], [189, 165]], '愚园路', 0.3754989504814148),
 ([[86, 80], [134, 80], [134, 128], [86, 128]], '西', 0.40452659130096436),
 ([[517, 81], [565, 81], [565, 123], [517, 123]], '东', 0.9989598989486694),
 ([[78, 126], [136, 126], [136, 156], [78, 156]], '315', 0.8125889301300049),
 ([[514, 126], [574, 126], [574, 156], [514, 156]], '309', 0.4971577227115631),
 ([[226, 170], [414, 170], [414, 220], [226, 220]], 'Yuyuan Rd.', 0.8261902332305908),
 ([[79, 173], [125, 173], [125, 213], [79, 213]], 'W', 0.9848111271858215),
 ([[529, 173], [569, 173], [569, 213], [529, 213]], 'E', 0.8405593633651733)]
```

--------------------------------

### Basic EasyOCR usage: load reader and read text

Source: https://github.com/jaidedai/easyocr/blob/master/README.md

Initializes the EasyOCR Reader with Chinese Simplified and English, then reads text from an image file. The reader only needs to be run once to load the model into memory. The output is a list of bounding boxes, detected text, and confidence levels.

```python
import easyocr
reader = easyocr.Reader(['ch_sim','en']) # this needs to run only once to load the model into memory
result = reader.readtext('chinese.jpg')
```

--------------------------------

### Run EasyOCR in CPU-only mode

Source: https://github.com/jaidedai/easyocr/blob/master/README.md

Add gpu=False to run the model without a GPU or with low GPU memory. The reader loads the model into memory and can be run only once.

```python
reader = easyocr.Reader(['ch_sim','en'], gpu=False)
```

--------------------------------

### Run EasyOCR from command line

Source: https://github.com/jaidedai/easyocr/blob/master/README.md

Command-line usage: specify languages with -l, input file with -f, detail level with --detail, and GPU usage with --gpu.

```shell
$ easyocr -l ch_sim en -f chinese.jpg --detail=1 --gpu=True
```

--------------------------------

### Offline Reader construction with model_storage_directory and download_enabled

Source: https://github.com/jaidedai/easyocr/blob/master/easyocr/easyocr.py

The Reader constructor shows exactly how to build an offline reader: pass model_storage_directory pointing at a local folder where the .pth model files already live and download_enabled=False so EasyOCR never tries to download (the code raises FileNotFoundError for missing models when downloads are disabled). Passing gpu=True selects 'cuda' when available, which is what enables the GPU batched recognize path.

```python
    def __init__(self, lang_list, gpu=True, model_storage_directory=None,
                 user_network_directory=None, detect_network="craft", 
                 recog_network='standard', download_enabled=True, 
                 detector=True, recognizer=True, verbose=True, 
                 quantize=True, cudnn_benchmark=False):
        """Create an EasyOCR Reader

        Parameters:
            lang_list (list): Language codes (ISO 639) for languages to be recognized during analysis.

            gpu (bool): Enable GPU support (default)

            model_storage_directory (string): Path to directory for model data. If not specified,
            models will be read from a directory as defined by the environment variable
            EASYOCR_MODULE_PATH (preferred), MODULE_PATH (if defined), or ~/.EasyOCR/.

            user_network_directory (string): Path to directory for custom network architecture.
            If not specified, it is as defined by the environment variable
            EASYOCR_MODULE_PATH (preferred), MODULE_PATH (if defined), or ~/.EasyOCR/.

            download_enabled (bool): Enabled downloading of model data via HTTP (default).
        """
        self.verbose = verbose
        self.download_enabled = download_enabled

        self.model_storage_directory = MODULE_PATH + '/model'
        if model_storage_directory:
            self.model_storage_directory = model_storage_directory
        Path(self.model_storage_directory).mkdir(parents=True, exist_ok=True)
```
