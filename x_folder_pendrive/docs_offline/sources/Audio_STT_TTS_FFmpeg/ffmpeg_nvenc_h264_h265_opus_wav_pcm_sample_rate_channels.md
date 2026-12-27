# ffmpeg — nvenc h264 h265 opus wav pcm sample rate channels

- Category: Audio_STT_TTS_FFmpeg
- Library ID: /websites/ffmpeg_documentation
- Source: Context7 MCP

### Capture Primary Screen with ddagrab and Encode with NVENC

Source: https://ffmpeg.org/ffmpeg-all.html

Capture the primary screen using the ddagrab filter and encode with h264_nvenc. The filter outputs D3D11 hardware frames, so no explicit hwdownload is needed for hardware encoding.

```bash
ffmpeg -f lavfi -i ddagrab -c:v h264_nvenc -cq 18 output.mp4
```

--------------------------------

### Stream to WHIP with Low Latency H.264 and Opus

Source: https://ffmpeg.org/ffmpeg-all.html

Use this command to convert an input file to WebRTC using the WHIP muxer. It requires H.264 without B frames and Opus audio; the example uses libx264 with baseline profile, zerolatency tune, and libopus at 48 kHz stereo. The output URL points to a WHIP endpoint and achieves approximately 150 ms end-to-end latency.

```bash
ffmpeg -re -i input.mp4 -acodec libopus -ar 48000 -ac 2 \
  -vcodec libx264 -profile:v baseline -tune zerolatency -threads 1 -bf 0 \
  -f whip "http://localhost:1985/rtc/v1/whip/?app=live&stream=livestream"
```

--------------------------------

### Resample audio to 44100Hz with aresample

Source: https://ffmpeg.org/ffmpeg-all.html

Use the aresample filter to resample input audio to a specified sample rate. The example sets the output sample rate to 44100 Hz.

```ffmpeg
aresample=44100
```

--------------------------------

### abuffer source with named sample format and channel layout

Source: https://ffmpeg.org/ffmpeg-all.html

Configures the abuffer audio source to accept planar 16-bit signed stereo at 44100 Hz. Use this when you need to specify the sample format and channel layout by name.

```ffmpeg
abuffer=sample_rate=44100:sample_fmt=s16p:channel_layout=stereo
```

--------------------------------

### 36.53 asetrate

Source: https://ffmpeg.org/ffmpeg-all.html

Set the sample rate without altering the PCM data. This will result in a change of speed and pitch.

The filter accepts the following options:

sample\_rate, r

Set the output sample rate. Default is 44100 Hz.
