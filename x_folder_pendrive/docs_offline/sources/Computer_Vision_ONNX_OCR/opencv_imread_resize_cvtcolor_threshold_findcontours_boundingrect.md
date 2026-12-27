# opencv — imread resize cvtcolor threshold findcontours boundingrect

- Category: Computer_Vision_ONNX_OCR
- Library ID: /opencv/opencv
- Source: Context7 MCP

### OpenCV.js boundingRect example

Source: https://github.com/opencv/opencv/blob/5.x/doc/js_tutorials/js_assets/js_contour_features_boundingRect.html

Loads an image from canvasInput, converts to grayscale, thresholds, finds contours, computes the bounding rectangle of the first contour, draws the contour and rectangle on dst, and displays the result on canvasOutput. Includes cleanup and UI setup for the interactive editor.

```javascript
let src = cv.imread('canvasInput');
let dst = cv.Mat.zeros(src.rows, src.cols, cv.CV_8UC3);
cv.cvtColor(src, src, cv.COLOR_RGBA2GRAY, 0);
cv.threshold(src, src, 177, 200, cv.THRESH_BINARY);
let contours = new cv.MatVector();
let hierarchy = new cv.Mat();
cv.findContours(src, contours, hierarchy, cv.RETR_CCOMP, cv.CHAIN_APPROX_SIMPLE);
let cnt = contours.get(0);
// You can try more different parameters
let rect = cv.boundingRect(cnt);
let contoursColor = new cv.Scalar(255, 255, 255);
let rectangleColor = new cv.Scalar(255, 0, 0);
cv.drawContours(dst, contours, 0, contoursColor, 1, 8, hierarchy, 100);
let point1 = new cv.Point(rect.x, rect.y);
let point2 = new cv.Point(rect.x + rect.width, rect.y + rect.height);
cv.rectangle(dst, point1, point2, rectangleColor, 2, cv.LINE_AA, 0);
cv.imshow('canvasOutput', dst);
src.delete(); dst.delete(); contours.delete(); hierarchy.delete(); cnt.delete();
let utils = new Utils('errorMessage');
utils.loadCode('codeSnippet', 'codeEditor');
utils.loadImageToCanvas('shape.jpg', 'canvasInput');
utils.addFileInputHandler('fileInput', 'canvasInput');
let tryIt = document.getElementById('tryIt');
tryIt.addEventListener('click', () => {
    utils.executeCode('codeEditor');
});
utils.loadOpenCv(() => {
    tryIt.removeAttribute('disabled');
});
```

--------------------------------

### Scaling with cv.resize

Source: https://github.com/opencv/opencv/blob/5.x/doc/py_tutorials/py_imgproc/py_geometric_transformations/py_geometric_transformations.markdown

Resize an image by specifying a scaling factor (fx, fy) or new dimensions. Prefer cv.INTER_AREA for shrinking, cv.INTER_CUBIC or cv.INTER_LINEAR for zooming; default is cv.INTER_LINEAR.

```python
import numpy as np
import cv2 as cv

img = cv.imread('messi5.jpg')
assert img is not None, "file could not be read, check with os.path.exists()"

res = cv.resize(img,None,fx=2, fy=2, interpolation = cv.INTER_CUBIC)

#OR

height, width = img.shape[:2]
res = cv.resize(img,(2*width, 2*height), interpolation = cv.INTER_CUBIC)
```

--------------------------------

### Find contours with cv.findContours()

Source: https://github.com/opencv/opencv/blob/5.x/doc/py_tutorials/py_imgproc/py_contours/py_contours_begin/py_contours_begin.markdown

Finds contours in a binary image using cv.findContours(). Requires a binary image (threshold or Canny) for accuracy; the source image is not modified since OpenCV 3.2. The object to find should be white on a black background. Outputs a list of contours and hierarchy.

```python
import numpy as np
import cv2 as cv

im = cv.imread('test.jpg')
assert im is not None, "file could not be read, check with os.path.exists()"
imgray = cv.cvtColor(im, cv.COLOR_BGR2GRAY)
ret, thresh = cv.threshold(imgray, 127, 255, 0)
contours, hierarchy = cv.findContours(thresh, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)
```

--------------------------------

### Draw a straight bounding rectangle with cv.boundingRect

Source: https://github.com/opencv/opencv/blob/5.x/doc/py_tutorials/py_imgproc/py_contours/py_contour_features/py_contour_features.markdown

cv.boundingRect returns the top-left coordinate (x,y) and width and height (w,h) of an upright rectangle that does not consider rotation. Use cv.rectangle to draw it on the image.

```python
x,y,w,h = cv.boundingRect(cnt)
cv.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)
```

--------------------------------

### cv::findContours signature and contour/hierarchy ordering

Source: https://github.com/opencv/opencv/blob/5.x/modules/imgproc/include/opencv2/imgproc.hpp

Declaration of cv::findContours in imgproc: takes an InputArray image and OutputArrayOfArrays contours (each contour is a std::vector<cv::Point>), with an optional OutputArray hierarchy. The documented hierarchy semantics define the contour order — for each i-th contour, hierarchy[i] holds 0-based indices into contours of the next and previous contours at the same hierarchical level, the first child contour, and the parent contour (negative when absent). @param mode (RetrievalModes) and @param method (ContourApproximationModes) also control how contours are retrieved/ordered.

```cpp
@param contours Detected contours. Each contour is stored as a vector of points (e.g.
std::vector<std::vector<cv::Point> >).
@param hierarchy Optional output vector (e.g. std::vector<cv::Vec4i>), containing information about the image topology. It has
as many elements as the number of contours. For each i-th contour contours[i], the elements
hierarchy[i][0] , hierarchy[i][1] , hierarchy[i][2] , and hierarchy[i][3] are set to 0-based indices
in contours of the next and previous contours at the same hierarchical level, the first child
contour and the parent contour, respectively. If for the contour i there are no next, previous,
parent, or nested contours, the corresponding elements of hierarchy[i] will be negative.
@note In Python, hierarchy is nested inside a top level array. Use hierarchy[0][i] to access hierarchical elements of i-th contour.
@param mode Contour retrieval mode, see #RetrievalModes
@param method Contour approximation method, see #ContourApproximationModes
@param offset Optional offset by which every contour point is shifted. This is useful if the
contours are extracted from the image ROI and then they should be analyzed in the whole image
context.
 */
CV_EXPORTS_W void findContours( InputArray image, OutputArrayOfArrays contours,
                              OutputArray hierarchy, int mode,
                              int method, Point offset = Point());
```
