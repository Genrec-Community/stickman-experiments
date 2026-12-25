# A life, in last times — a nakkash test piece

67.07 s, 1920x1080, 30 fps, H.264 + AAC. Made 25 Dec 2026 to test whether
[lefinehq/nakkash](https://github.com/lefinehq/nakkash) (v1.1.0) can carry a real
video, not a demo.

Angle: a life told as a countdown of unnoticed lasts. Hook: "Somewhere in your
first year, someone put you down for the last time." 16 narration beats, 38 burned
caption chunks, every one timed from edge-tts word boundaries.

## What nakkash rendered

Everything you see: all 2012 frames, every caption, every animation, the counters,
the glow, the vignette. `scene.json` is the whole picture. No browser, no HTML, no
Hyperframes.

## What was done outside nakkash

- Narration: `edge-tts`, voice `en-US-AndrewNeural`, rate +6% (55.0 s of speech).
- Music bed: synthesised with ffmpeg (55 / 82.5 / 110 Hz drone + filtered pink
  noise), no licensed music.
- Final mux: ffmpeg, because nakkash on Linux has no AAC encoder and refuses to
  write sound into an MP4. The picture was rendered by nakkash straight to H.264.

## How to rebuild

```sh
# 1. narration, one mp3 per beat plus word timings (needs network)
pip install edge-tts
python3 synth2.py 0 8 && python3 synth2.py 8 16

# 2. scene: reads audio/*.json word timings, writes scene.json
python3 build_scene.py

# 3. check and render (nakkash v1.1.0, Linux x86_64)
nakkash codecs fetch          # once: pulls Cisco OpenH264, 634 KB
nakkash check scene.json
nakkash render scene.json --frames 0-999    --out seg1.mp4
nakkash render scene.json --frames 1000-2011 --out seg2.mp4

# 4. audio + mux
python3 build_audio.py        # narration.wav, music.wav, mix.wav, then life.mp4
```

## Numbers measured on a 1-core, 1 GB box

- 2012 frames at 1080p30 with glow, vignette and 40 caption layers: 57 s total.
- A 4 s 1080p title scene: 120 frames in 2.7 s (~44 fps).
- Binary 70 MB, glibc 2.32+, CPU only, no GPU, no API key, no network at render time.

## Files

| file | what it is |
|---|---|
| `scene.json` | the nakkash scene, 95 layers |
| `build_scene.py` | generates `scene.json` from the narration timings |
| `beats.py` | the 16 narration lines |
| `synth2.py` | edge-tts synthesis with word boundaries |
| `build_audio.py` | narration assembly, music bed, mux to mp4 |
| `script.md` | the script with beat timings |
| `assets.md` | what every asset is and where it came from |

## Known limits found

- No subtitle layer or SRT import; captions are text layers with spans.
- No AAC on Linux: sound has to leave as `.mov`/`.wav` and be remuxed.
- A video layer plays one clip (`offset`, `stretch`); there is no timeline for
  cutting long archive footage, so footage assembly still belongs to ffmpeg.
