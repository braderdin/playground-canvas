# ultralytics — YOLO predict train export onnx tracking

- Category: IDE_LLM_Agents_Audio_Vision
- Library ID: /websites/ultralytics
- Source: Context7 MCP

### Python: Train, Predict, and Export YOLO26 Model

Source: https://docs.ultralytics.com/compare/yolov6-vs-yolov8

Use this snippet to train a YOLO26 Nano model on the COCO8 dataset, run inference on a test image, and export to ONNX. Change only the model string to upgrade from YOLOv8 to YOLO26. Set device to '0' for GPU training.

```python
from ultralytics import YOLO

# Initialize the YOLO26 Nano model
model = YOLO("yolo26n.pt")

# Train the model on the COCO8 dataset efficiently
results = model.train(
    data="coco8.yaml",
    epochs=100,
    imgsz=640,
    device="cpu",  # Easily switch to '0' for GPU training
)

# Run an inference on a test image
predictions = model.predict("https://ultralytics.com/images/bus.jpg", save=True)

# Export the trained model to ONNX format for deployment
export_path = model.export(format="onnx")
print(f"Model exported successfully to: {export_path}")
```

--------------------------------

### Export YOLO26 model with dynamic input size using CLI

Source: https://docs.ultralytics.com/modes/export

Use dynamic=True when the ONNX or TensorRT model must accept several input shapes. A dynamic export loaded with YOLO() predicts at its export imgsz; pass imgsz to run at another size.

```bash
yolo export model=yolo26n.pt format=onnx dynamic=True
```

--------------------------------

### Train, Validate, and Export YOLO Model with Ultralytics Python API

Source: https://docs.ultralytics.com/compare/yolov9-vs-yolov8

Use this snippet to train a YOLO model on a custom dataset, validate it, and export to ONNX. Run it first with 'yolov8n.pt', then repeat with 'yolov9t.pt' using the same settings. COCO8 is a small sample for checking the workflow; use your own validation set to choose a model.

```python
from ultralytics import YOLO

# Use "yolov9t.pt" for the second run with the same settings
model = YOLO("yolov8n.pt")

# Train the model on your custom dataset
results = model.train(data="coco8.yaml", epochs=100, imgsz=640)

# Validate the model's performance metrics
metrics = model.val()

# Export to ONNX for production deployment
model.export(format="onnx")
```

--------------------------------

### Export YOLO26-seg model to ONNX using Python

Source: https://docs.ultralytics.com/tasks/segment

Exports the yolo26n-seg.pt checkpoint to ONNX format. After export, you can predict or validate directly on the exported model, e.g., yolo predict model=yolo26n-seg.onnx.

```python
from ultralytics import YOLO

model = YOLO("yolo26n-seg.pt")

# Export the model
model.export(format="onnx")
```

--------------------------------

### Train and export a YOLO model with Ultralytics API

Source: https://docs.ultralytics.com/compare/yolov7-vs-yolox

Use this snippet to load a pre-trained YOLO model, train it on custom data, and export it to ONNX or TensorRT. It requires the Ultralytics Python package and a CUDA GPU for the specified device. The training configuration uses coco8.yaml, 100 epochs, 640 image size, and batch size 16.

```python
from ultralytics import YOLO

# Load a pre-trained model
model = YOLO("yolov8n.pt")  # Readily available weights for rapid transfer learning

# Train the model efficiently on your custom data
results = model.train(
    data="coco8.yaml",
    epochs=100,
    imgsz=640,
    batch=16,
    device="0",  # Use the first CUDA GPU
)

# Export to ONNX or TensorRT
model.export(format="onnx")
```
