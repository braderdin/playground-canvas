# uiautomator2 — connect click xpath scroll app_start screenshot

- Category: Android_ADB_Mobile_Automation
- Library ID: /openatx/uiautomator2
- Source: Context7 MCP

### Complete XPath workflow with clicks, watch, and swipes

Source: https://github.com/openatx/uiautomator2/blob/master/XPATH.md

A more complete example showing app start, XPath element clicks, popup monitoring with sleep_watch and watch_background, iterating over elements to get rect/bounds/center, and swipe/scroll operations on an element. Includes notes on watch_background default interval (4 seconds), scale default (0.9), and that scroll returns a bool indicating new elements appeared.

```python
import uiautomator2 as u2
from uiautomator2 import Direction

def main():
    d = u2.connect()
    d.app_start("com.netease.cloudmusic", stop=True)

    # Steps
    d.xpath("//*[@text='Private FM']/../android.widget.ImageView").click()
    d.xpath("Next Song").click()

    # Monitor popups for 2 seconds, the time may exceed 2 seconds
    d.xpath.sleep_watch(2)
    d.xpath("Go to Previous Level").click()
    
    d.xpath("Go to Previous Level").click(watch=False) # Click without triggering watch
    d.xpath("Go to Previous Level").click(timeout=5.0) # Wait timeout 5 seconds

    d.xpath.watch_background() # Enable background monitoring mode, checks every 4 seconds by default
    d.xpath.watch_background(interval=2.0) # Check every 2 seconds
    d.xpath.watch_stop() # Stop monitoring

    for el in d.xpath('//android.widget.EditText').all():
        print("rect:", el.rect) # Output tuple: (left_x, top_y, width, height)
        print("bounds:", el.bounds) # Output tuple: (left, top, right, bottom)
        print("center:", el.center())
        el.click() # Click operation
        print(el.elem) # Output the Node parsed by lxml

    # Swiping
    el = d.xpath('@com.taobao.taobao:id/fl_banner_container').get()

    # Swipe from right to left
    el.swipe(Direction.HORIZ_FORWARD) 
    el.swipe(Direction.LEFT) # Swipe from right to left

    # Swipe from bottom to top
    el.swipe(Direction.FORWARD)
    el.swipe(Direction.UP)

    el.swipe("right", scale=0.9) # scale defaults to 0.9, swipe distance is 80% of the control's width, the swipe center aligns with the control's center
    el.swipe("up", scale=0.5) # Swipe distance is 50% of the control's height

    # scroll is different from swipe; scroll returns a bool indicating whether new elements appeared
    el.scroll(Direction.FORWARD) # Swipe down
    el.scroll(Direction.BACKWARD) # Swipe up
    el.scroll(Direction.HORIZ_FORWARD) # Swipe horizontally forward
    el.scroll(Direction.HORIZ_BACKWARD) # Swipe horizontally backward

    if el.scroll("forward"):
        print("Can continue scrolling")
```

--------------------------------

### XPathSelector.click()

Source: https://github.com/openatx/uiautomator2/blob/master/XPATH.md

Clicks the element matched by the XPath selector. Optionally specify a timeout; if the element is not found within the timeout, an XPathElementNotFoundError is thrown.

```APIDOC
## XPathSelector.click()

### Description
Clicks the element matched by the XPath selector. Optionally specify a timeout; if the element is not found within the timeout, an XPathElementNotFoundError is thrown.

### Method
click

### Parameters
- **timeout** (int) - Optional - Timeout in seconds. If not found within this time, throws XPathElementNotFoundError.

### Response
No return value.
```

--------------------------------

### XMLElement.scroll(direction)

Source: https://github.com/openatx/uiautomator2/blob/master/XPATH.md

Scrolls within the element. Returns a boolean indicating whether new elements appeared.

```APIDOC
## XMLElement.scroll(direction)

### Description
Scrolls within the element. Returns a boolean indicating whether new elements appeared.

### Method
scroll

### Parameters
- **direction** (Direction or string) - Required - Scroll direction. Can be Direction.FORWARD, Direction.BACKWARD, Direction.HORIZ_FORWARD, Direction.HORIZ_BACKWARD, or strings like "forward", "backward".

### Returns
- **bool** - True if new elements appeared, False otherwise.

### Example
```python
el.scroll(Direction.FORWARD)
el.scroll(Direction.BACKWARD)
el.scroll(Direction.HORIZ_FORWARD)
el.scroll(Direction.HORIZ_BACKWARD)
if el.scroll("forward"):
    print("Can continue scrolling")
```
```

--------------------------------

### Simple usage example with XPath

Source: https://github.com/openatx/uiautomator2/blob/master/XPATH.md

Basic example showing connection, app start, and XPath element positioning. Includes comments for advanced usage.

```python
import uiautomator2 as u2

def main():
    d = u2.connect()
    d.app_start("com.netease.cloudmusic", stop=True)

    d.xpath('//*[@text="Private FM"]').click()
    
    #
    # Advanced Usage (Element Positioning)
    #

    # Starting with @
    d.xpath('@personal-fm') # Equivalent to d.xpath('//*[@resource-id="personal-fm"]')
    
    # Multiple condition positioning, similar to AND
    d.xpath('//android.widget.Button').xpath('//*[@text="Private FM"]')
    
    d.xpath('//*[@text="Private FM"]').parent() # Position to the parent element
    d.xpath('//*[@text="Private FM"]').parent("@android:list") # Position to the parent element that meets the condition

    # When using child, it is not recommended to use multiple condition XPath because it can be confusing
    d.xpath('@android:id/list').child('/android.widget.TextView').click()
    # Equivalent to the following
    # d.xpath('//*[@resource-id="android:id/list"]/android.widget.TextView').click()
```

--------------------------------

### screenshot() and dump_hierarchy()

Source: https://github.com/openatx/uiautomator2/blob/master/uiautomator2/__init__.py

The two core UI-reading APIs on the Device class. screenshot() fetches a PNG from the uiautomator server (or a JPEG via jsonrpc takeScreenshot, falling back to adb screencap) and optionally saves to a file or returns a PIL/OpenCV image; dump_hierarchy() dumps the window hierarchy as XML (optionally pretty-printed, compressed, depth-limited, or for a specific display).

```python
    def screenshot(self, filename: Optional[str] = None, format="pillow", display_id: Optional[int] = None, quality: Optional[int] = 80):
        """
        Take screenshot of device

        Returns:
            PIL.Image.Image, np.ndarray (OpenCV format) or None

        Args:
            filename (str): saved filename, if filename is set then return None
            format (str): used when filename is empty. one of ["pillow", "opencv"]
            display_id (int): use specific display if device has multiple screen
            quality (int): JPEG quality (1-100) for the device-side screenshot,
                defaults to 80. Pass None to get a lossless PNG from the
                uiautomator server instead (no adb screencap round trip), so
                pixel colors stay exact. Save as .png, a .jpg save compresses
                again.

        Examples:
            screenshot("saved.jpg")
            screenshot().save("saved.png")
            screenshot(quality=None).save("lossless.png")  # no JPEG artifacts
            cv2.imwrite('saved.jpg', screenshot(format='opencv'))
        """
        if quality is not None and not 1 <= quality <= 100:
            raise ValueError(f"quality must be between 1 and 100, or None for lossless: {quality!r}")

        if display_id is None and quality is None:
            # The server next to /jsonrpc/0 also serves /screenshot/0 as a PNG,
            # which skips the JPEG encoder on the device.
            r = self.http_get("/screenshot/0", timeout=HTTP_TIMEOUT)
            pil_img = Image.open(io.BytesIO(r.content))
        elif display_id is None:
            base64_data = self.jsonrpc.takeScreenshot(1, quality)
            # takeScreenshot may return None
            if base64_data:
                jpg_raw = base64.b64decode(base64_data)
                pil_img = Image.open(io.BytesIO(jpg_raw))
            else:
                pil_img = self._dev.screenshot(display_id=0)
        else:
            pil_img = self._dev.screenshot(display_id=display_id)
        
        if filename:
            pil_img.save(filename)
            return
        return image_convert(pil_img, format)
        
    def dump_hierarchy(self, compressed=False, pretty=False, max_depth: Optional[int] = None, root_in_active: Optional[bool] = None, display_id: Optional[int] = None) -> str:
        """
        Dump window hierarchy

        Args:
            compressed (bool): return compressed xml
            pretty (bool): pretty print xml
            max_depth (int): max depth of hierarchy
            root_in_active (bool): dump only the active window root when set
            display_id (int): dump the hierarchy of this display instead of the
                default one (Android 11+)

        Returns:
            xml content
        """
        if display_id is not None:
            _validate_display_id(display_id)
        try:
            if max_depth is None:
                max_depth = self.settings['max_depth']
            content = self._do_dump_hierarchy(compressed, max_depth, root_in_active, display_id)
        except HierarchyEmptyError: # pragma: no cover
            logger.warning("dump empty, return empty xml")
            content = '<?xml version=\'1.0\' encoding=\'UTF-8\' standalone=\'yes\' ?>\r\n<hierarchy rotation="0" />'

        if pretty:
            root = etree.fromstring(content.encode("utf-8"))
            content = etree.tostring(root, pretty_print=True, encoding='UTF-8', xml_declaration=True)
            content = content.decode("utf-8")
        return content
```
