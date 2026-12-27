# ffmpeg — convert audio video codec bitrate trim

- Category: Audio_STT_TTS_FFmpeg
- Library ID: /websites/ffmpeg_documentation
- Source: Context7 MCP

### 9 Codec Options TOC

Source: https://ffmpeg.org/ffmpeg-all.html

b integer (_encoding,audio,video_)

Set bitrate in bits/s. Default value is 200K.

--------------------------------

### Set output video bitrate to 64 kbit/s

Source: https://ffmpeg.org/ffmpeg-all.html

Sets the video bitrate of the output file to 64 kbit/s using -b:v and -bufsize. Use when you need to control the output video quality and size.

```bash
ffmpeg -i input.avi -b:v 64k -bufsize 64k output.mp4
```

--------------------------------

### trim

Source: https://ffmpeg.org/ffmpeg-all.html

Trim the input so that the output contains one continuous subpart of the input. The filter accepts parameters to specify start and end times, durations, and frame counts.

```APIDOC
## trim

### Description
Trim the input so that the output contains one continuous subpart of the input.

### Parameters
- **start** (duration) - Optional - Specify the time of the start of the kept section, i.e. the frame with the timestamp start will be the first frame in the output.
- **end** (duration) - Optional - Specify the time of the first frame that will be dropped, i.e. the frame immediately preceding the one with the timestamp end will be the last frame in the output.
- **start_pts** (integer) - Optional - This is the same as start, except this option sets the start timestamp in timebase units instead of seconds.
- **end_pts** (integer) - Optional - This is the same as end, except this option sets the end timestamp in timebase units instead of seconds.
- **duration** (duration) - Optional - The maximum duration of the output in seconds.
- **start_frame** (integer) - Optional - The number of the first frame that should be passed to the output.
- **end_frame** (integer) - Optional - The number of the first frame that should be dropped.

start, end, and duration are expressed as time duration specifications; see the Time duration section in the ffmpeg-utils(1) manual for the accepted syntax.

Note that the first two sets of the start/end options and the duration option look at the frame timestamp, while the _frame variants simply count the frames that pass through the filter. Also note that this filter does not modify the timestamps. If you wish for the output timestamps to start at zero, insert a setpts filter after the trim filter.

If multiple start or end options are set, this filter tries to be greedy and keep all the frames that match at least one of the specified constraints. To keep only the part that matches all the constraints at once, chain multiple trim filters.

The defaults are such that all the input is kept. So it is possible to set e.g. just the end values to keep everything before the specified time.

### Examples
- Drop everything except the second minute of input:

    ```
    ffmpeg -i INPUT -vf trim=60:120
    ```

- Keep only the first second:

    ```
    ffmpeg -i INPUT -vf trim=duration=1
    ```

The read-only AVOption duration_end_pts reports the exclusive cutoff established by duration, in input-link ticks. It returns `AV_NOPTS_VALUE` until a representable duration cutoff is established.

#### Commands

The end_pts command replaces the timestamp end boundary, including one initialized with end. Other end constraints, such as duration, continue to apply.
```

--------------------------------

### Apply bitrate to all audio streams with -b:a 128k

Source: https://ffmpeg.org/ffmpeg-all.html

A stream specifier can match multiple streams. The specifier a matches all audio streams, so the bitrate option applies to all of them.

```bash
ffmpeg -b:a 128k
```

--------------------------------

### Convert audio to CBR 64k AAC with HE-AAC profile using libfdk_aac

Source: https://ffmpeg.org/ffmpeg-all.html

Use ffmpeg to convert an audio file to CBR 64k kbps AAC using the High-Efficiency AAC profile. The profile is set with -profile:a aac_he and bitrate with -b:a 64k.

```bash
ffmpeg -i input.wav -c:a libfdk_aac -profile:a aac_he -b:a 64k output.m4a
```
