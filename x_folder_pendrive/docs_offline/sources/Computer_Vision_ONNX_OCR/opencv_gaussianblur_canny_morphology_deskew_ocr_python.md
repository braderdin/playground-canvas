# opencv — gaussianblur canny morphology deskew ocr python

- Category: Computer_Vision_ONNX_OCR
- Library ID: /opencv/opencv
- Source: Context7 MCP

### Gaussian Blur with cv.GaussianBlur

Source: https://github.com/opencv/opencv/blob/5.x/doc/py_tutorials/py_imgproc/py_filtering/py_filtering.markdown

Gaussian blur using cv.GaussianBlur with a 5x5 kernel and sigmaX/sigmaY set to 0. When both sigmas are zero, they are calculated from the kernel size. Kernel size must be positive and odd. This line is intended to replace the blur line in the averaging blur example.

```python
blur = cv.GaussianBlur(img,(5,5),0)
```

--------------------------------

### Canny edge detection with cv.Canny()

Source: https://github.com/opencv/opencv/blob/5.x/doc/py_tutorials/py_imgproc/py_canny/py_canny.markdown

Applies Canny edge detection to a grayscale image using cv.Canny() with minVal=100 and maxVal=200. Displays the original and edge images side by side with matplotlib. Requires the image file 'messi5.jpg' to be present.

```Python
import numpy as np
import cv2 as cv
from matplotlib import pyplot as plt

img = cv.imread('messi5.jpg', cv.IMREAD_GRAYSCALE)
assert img is not None, "file could not be read, check with os.path.exists()"
edges = cv.Canny(img,100,200)

plt.subplot(121),plt.imshow(img,cmap = 'gray')
plt.title('Original Image'), plt.xticks([]), plt.yticks([])
plt.subplot(122),plt.imshow(edges,cmap = 'gray')
plt.title('Edge Image'), plt.xticks([]), plt.yticks([])

plt.show()
```

--------------------------------

### Opening with cv.morphologyEx()

Source: https://github.com/opencv/opencv/blob/5.x/doc/py_tutorials/py_imgproc/py_morphological_ops/py_morphological_ops.markdown

Performs erosion followed by dilation, useful for removing noise. Uses the cv.MORPH_OPEN operation.

```python
opening = cv.morphologyEx(img, cv.MORPH_OPEN, kernel)
```

--------------------------------

### Canny edge detection then HoughLinesP

Source: https://github.com/opencv/opencv/blob/5.x/samples/python/tutorial_code/ImgTrans/HoughLine/hough_lines.py

The alternative extraction path named in the query: Canny edges produced from the source image, followed by cv.HoughLinesP (probabilistic Hough line transform) returning line segments, and cv.HoughLines for the standard transform.

```python
    ## [edge_detection]
    # Edge detection
    dst = cv.Canny(src, 50, 200, None, 3)
    ## [edge_detection]
# ...
    ## [hough_lines_p]
    # Probabilistic Line Transform
    linesP = cv.HoughLinesP(dst, 1, np.pi / 180, 50, None, 50, 10)
    ## [hough_lines_p]
```

--------------------------------

### Python: Canny edge detection snippet

Source: https://github.com/opencv/opencv/blob/5.x/doc/tutorials/imgproc/imgtrans/hough_lines/hough_lines.markdown

Applies Canny edge detection to the loaded image to produce a binary edge map. This is required before applying the Hough Line Transform.

```python
@snippet samples/python/tutorial_code/ImgTrans/HoughLine/hough_lines.py edge_detection
```
