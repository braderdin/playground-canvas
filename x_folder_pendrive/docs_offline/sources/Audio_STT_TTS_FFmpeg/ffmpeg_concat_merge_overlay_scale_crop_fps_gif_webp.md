# ffmpeg — concat merge overlay scale crop fps gif webp

- Category: Audio_STT_TTS_FFmpeg
- Library ID: /websites/ffmpeg_documentation
- Source: Context7 MCP

### Concatenate two parts with movie sources and resolution adjustment

Source: https://ffmpeg.org/ffmpeg-all.html

Concatenate two video parts and two audio parts separately using movie and amovie sources, scaling video to 512x288. The concat filter is used with v=0 and a=1 to handle audio only.

```text
movie=part1.mp4, scale=512:288 [v1] ; amovie=part1.mp4 [a1] ;
movie=part2.mp4, scale=512:288 [v2] ; amovie=part2.mp4 [a2] ;
[v1] [v2] concat [outv] ; [a1] [a2] concat=v=0:a=1 [outa]
```

--------------------------------

### Use paletteuse filter to encode GIF with palette

Source: https://ffmpeg.org/ffmpeg-all.html

Use a palette (generated for example with palettegen) to encode a GIF using ffmpeg. The filter takes two inputs: one video stream and a palette (256 pixels image).

```bash
ffmpeg -i input.mkv -i palette.png -lavfi paletteuse output.gif
```

--------------------------------

### FFmpeg command to split, crop, vflip, and overlay video

Source: https://ffmpeg.org/ffmpeg-all.html

Runs the filtergraph that splits the input, crops and vertically flips one branch, then overlays it onto the bottom half of the original video. The result mirrors the top half onto the bottom half of the output.

```bash
ffmpeg -i INPUT -vf "split [main][tmp]; [tmp] crop=iw:ih/2:0:0, vflip [flip]; [main][flip] overlay=0:H/2" OUTPUT
```

--------------------------------

### Overlay infinitely looping GIF on video with ffmpeg

Source: https://ffmpeg.org/ffmpeg-all.html

Use -ignore_loop 0 to allow the GIF to loop infinitely, and overlay=shortest=1 to end the output at the length of the shortest input (input.mp4).

```bash
ffmpeg -i input.mp4 -ignore_loop 0 -i input.gif -filter_complex overlay=shortest=1 out.mkv
```

--------------------------------

### Scale subtitle stream to match main video before overlaying

Source: https://ffmpeg.org/ffmpeg-all.html

Use scale2ref to scale a subtitle stream (sub) to match the main video (main) size before overlaying.

```ffmpeg
'[main]split[a][b]; [ref][a]scale=rw:rh[c]; [b][c]overlay'
```
