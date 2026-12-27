# moviepy — VideoFileClip AudioFileClip concatenate subclip write_videofile

- Category: Media_PDF_QR_Archives
- Library ID: /zulko/moviepy
- Source: Context7 MCP

### Concatenate Multiple Video Clips with concatenate_videoclips()

Source: https://github.com/zulko/moviepy/blob/master/docs/user_guide/compositing.rst

Use concatenate_videoclips() to play clips sequentially in one final clip. Clips need not be the same size; smaller clips are centered in a frame sized to the largest clip, with an optional background color.

```python
"""Let's concatenate (play one after the other) three video clips."""

from moviepy import VideoFileClip, concatenate_videoclips

# We load all the clips we want to concatenate
clip1 = VideoFileClip("example.mp4")
clip2 = VideoFileClip("example2.mp4").subclipped(0, 1)
clip3 = VideoFileClip("example3.mp4")

# We concatenate them and write the result
final_clip = concatenate_videoclips([clip1, clip2, clip3])
final_clip.write_videofile("final_clip.mp4")
```

--------------------------------

### concatenate_videoclips(clips, method="chain", transition=None, bg_color=None, is_mask=False, padding=0)

Source: https://github.com/zulko/moviepy

Concatenates several video clips so they play one after another. Supports different methods and optional transitions.

```APIDOC
## concatenate_videoclips(clips, method="chain", transition=None, bg_color=None, is_mask=False, padding=0)

### Description
Concatenates several video clips so they play one after another. Supports different methods and optional transitions.

### Method
Function

### Endpoint
`concatenate_videoclips(clips, method="chain", transition=None, bg_color=None, is_mask=False, padding=0)`

### Parameters
- **clips** (list of VideoClip) - Required - Must have `duration` set
- **method** (str) - Optional - `"chain"` or `"compose"`. `chain`: no size corrections; `compose`: result sized to fit all clips centered. Default: `"chain"`
- **transition** (VideoClip) - Optional - Played between each pair of clips. Default: `None`
- **bg_color** (RGB tuple) - Optional - Only for `compose`; `None` = transparent. Default: `None`
- **is_mask** (bool) - Optional - Result is a mask. Default: `False`
- **padding** (float) - Optional - Overlap/gap between consecutive clips (only for `compose`; non-null forces `compose`). Default: `0`

### Response
Returns a `CompositeVideoClip`.

### Errors
Throws `Exception` if `method` is neither `'chain'` nor `'compose'`.

### Request Example
```python
from moviepy import concatenate_videoclips
final = concatenate_videoclips([a, b, c], method="chain")
crossfaded = concatenate_videoclips([a, b], padding=-1)  # fade overlap
```
```

--------------------------------

### Load and subclip a video file with VideoFileClip

Source: https://github.com/zulko/moviepy/blob/master/docs/user_guide/loading.rst

Use VideoFileClip to read a video or GIF file. The clip already has fps and duration; subclipped updates duration while keeping fps. The output video will be 1.5 seconds long and use the original fps.

```python
from moviepy import VideoFileClip


myclip = VideoFileClip("example.mp4")

# video file clips already have fps and duration
print("Clip duration: {}".format(myclip.duration))
print("Clip fps: {}".format(myclip.fps))

myclip = myclip.subclipped(0.5, 2)  # Cutting the clip between 0.5 and 2 secs.
print("Clip duration: {}".format(myclip.duration))  # Cuting will update duration
print("Clip fps: {}".format(myclip.fps))  # and keep fps
# the output video will be 1.5 sec long and use original fps
myclip.write_videofile("result.mp4")
```

--------------------------------

### moviepy.video.compositing.CompositeVideoClip.concatenate_videoclips

Source: https://github.com/zulko/moviepy/blob/master/docs/reference/reference/moviepy.video.compositing.CompositeVideoClip.concatenate_videoclips.rst

Concatenates several video clips.

Returns a video clip made by clip by concatenating several video clips.
(Concatenated means that they will be played one after another).

--------------------------------

### Write a subclipped VideoClip to a video file with write_videofile

Source: https://github.com/zulko/moviepy/blob/master/docs/reference/reference/moviepy.video.VideoClip.VideoClip.rst

Loads a video, keeps the 100–120 second segment via subclipped, and writes it to my_new_video.mp4. Call close() on the clip after writing to release resources.

```python
from moviepy import VideoFileClip
clip = VideoFileClip("myvideo.mp4").subclipped(100,120)
clip.write_videofile("my_new_video.mp4")
clip.close()
```
