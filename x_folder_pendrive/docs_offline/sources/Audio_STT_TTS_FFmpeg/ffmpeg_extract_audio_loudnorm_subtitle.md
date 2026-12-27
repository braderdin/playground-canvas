# ffmpeg — extract audio loudnorm subtitle

- Category: Audio_STT_TTS_FFmpeg
- Library ID: /websites/ffmpeg_documentation
- Source: Context7 MCP

### loudnorm

Source: https://ffmpeg.org/ffmpeg-all.html

EBU R128 loudness normalization filter. Supports dynamic and linear normalization modes, single and double pass. Targets integrated loudness (I), loudness range (LRA), and maximum true peak (TP).

```APIDOC
## loudnorm

### Description
EBU R128 loudness normalization filter. Supports dynamic and linear normalization modes, single and double pass. Targets integrated loudness (I), loudness range (LRA), and maximum true peak (TP).

### Options
- **I, i** (float) - Optional - Set integrated loudness target. Range: -70.0 to -5.0. Default: -24.0.
- **LRA, lra** (float) - Optional - Set loudness range target. Range: 1.0 to 50.0. Default: 7.0.
- **TP, tp** (float) - Optional - Set maximum true peak. Range: -9.0 to +0.0. Default: -2.0.
- **measured_I, measured_i** (float) - Optional - Measured IL of input file. Range: -99.0 to +0.0.
- **measured_LRA, measured_lra** (float) - Optional - Measured LRA of input file. Range: 0.0 to 99.0.
- **measured_TP, measured_tp** (float) - Optional - Measured true peak of input file. Range: -99.0 to +99.0.
- **measured_thresh** (float) - Optional - Measured threshold of input file. Range: -99.0 to +0.0.
- **offset** (float) - Optional - Set offset gain. Gain is applied before the true-peak limiter. Range: -99.0 to +99.0. Default: +0.0.
- **linear** (bool) - Optional - Normalize by linearly scaling the source audio. `measured_I`, `measured_LRA`, `measured_TP`, and `measured_thresh` must all be specified. Target LRA shouldn't be lower than source LRA and the change in integrated loudness shouldn't result in a true peak which exceeds the target TP. If any of these conditions aren't met, normalization mode will revert to dynamic. Options: `true` or `false`. Default: `true`.
- **dual_mono** (bool) - Optional - Treat mono input files as "dual-mono". If a mono file is intended for playback on a stereo system, its EBU R128 measurement will be perceptually incorrect. If set to `true`, this option will compensate for this effect. Multi-channel input files are not affected by this option. Options: true or false. Default: false.
- **print_format** (string) - Optional - Set print format for stats. Options: summary, json, or none. Default: none.
- **stats_file** (string) - Optional - Write stats to specified file. Format is controlled by print_format, which must be set. Specify `-` to write to standard output. Default: unset.
```

--------------------------------

### 36.97 loudnorm

Source: https://ffmpeg.org/ffmpeg-all.html

EBU R128 loudness normalization. Includes both dynamic and linear normalization modes. Support for both single pass (livestreams, files) and double pass (files) modes. This algorithm can target IL, LRA, and maximum true peak. In dynamic mode, to accurately detect true peaks, the audio stream will be upsampled to 192 kHz. Use the `-ar` option or `aresample` filter to explicitly set an output sample rate.

--------------------------------

### 36.97 loudnorm

Source: https://ffmpeg.org/ffmpeg-all.html

linear

Normalize by linearly scaling the source audio. `measured_I`, `measured_LRA`, `measured_TP`, and `measured_thresh` must all be specified. Target LRA shouldn’t be lower than source LRA and the change in integrated loudness shouldn’t result in a true peak which exceeds the target TP. If any of these conditions aren’t met, normalization mode will revert to dynamic. Options are `true` or `false`. Default is `true`.

--------------------------------

### Apply mov2textsub bitstream filter to output subtitle stream

Source: https://ffmpeg.org/ffmpeg-all.html

Applies the mov2textsub bitstream filter to the output subtitle stream, extracting text from MOV subtitles. Uses -c:s copy to avoid re-encoding.

```bash
ffmpeg -i file.mov -an -vn -bsf:s mov2textsub -c:s copy -f rawvideo sub.txt
```

--------------------------------

### Extract EIA-608/CTA-708 closed captions from MP4 to MCC at 29.97 fps

Source: https://ffmpeg.org/ffmpeg-all.html

Use this command to extract closed captions from an MP4 file and write them to a MCC file at 29.97 fps. The lavfi movie filter with [out+subcc] extracts the closed captions, and -map 0:s selects the subtitle stream.

```bash
ffmpeg -f lavfi -i "movie=input.mp4[out+subcc]" -c:s copy -map 0:s -override_time_code_rate 30000/1001 out.mcc
```
