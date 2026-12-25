# A life, in last times — a nakkash test piece

67.07 s, 1920x1080, 30 fps, H.264 + AAC. Made 25-26 Dec 2026 to test whether
[lefinehq/nakkash](https://github.com/lefinehq/nakkash) (v1.1.0) can carry a real
video, not a demo.

Angle: a life told as a countdown of unnoticed lasts. Hook: "Somewhere in your
first year, someone put you down for the last time." 16 narration beats, 38 burned
caption chunks timed from edge-tts word boundaries, 24 shots averaging 2.5 s.

## What nakkash rendered

Every frame, every caption, every animation: 2012 frames, 155 layers, no browser,
no HTML, no Hyperframes. Photographs are plates inside the scene; the moves on them
(Ken Burns scale and drift, 0.3 s wipes, kinetic type, counters, grade, vignette)
are all nakkash layers and property tracks.

## What was done outside nakkash

- Narration: `edge-tts`, voice `en-US-AndrewNeural`, rate +6% (55.0 s of speech).
- Music bed: synthesised with ffmpeg (55 / 82.5 / 110 Hz drone + filtered pink
  noise). No third-party music.
- Final mux: ffmpeg, because nakkash on Linux has no AAC encoder and refuses to
  write sound into an MP4. The picture was rendered by nakkash straight to H.264.

## How to rebuild

```sh
# 1. photographs, licence-checked through the Commons API
python3 fetch_images.py            # writes assets/ and assets.json

# 2. narration, one mp3 per beat plus word timings (needs network)
pip install edge-tts
python3 synth2.py 0 8 && python3 synth2.py 8 16

# 3. scene: reads audio/*.json word timings, writes scene2.json
python3 build_scene2.py

# 4. check and render (nakkash v1.1.0, Linux x86_64)
nakkash codecs fetch                       # once: pulls Cisco OpenH264, 634 KB
nakkash check scene2.json
nakkash render scene2.json --frames 0-669    --out v2a.mp4
nakkash render scene2.json --frames 670-1340 --out v2b.mp4
nakkash render scene2.json --frames 1341-2011 --out v2c.mp4

# 5. audio + mux
python3 build_audio.py             # narration.wav, music.wav, mix.wav, then life.mp4
```

## Numbers measured on a 1-core, 1 GB box

- Photographic plates, 2012 frames at 1080p30: 2 m 50 s total (~12 fps).
- A 4 s 1080p title scene: 120 frames in 2.7 s (~44 fps).
- Binary 70 MB, glibc 2.32+, CPU only, no GPU, no API key, no network at render time.

## Files

| file | what it is |
|---|---|
| `scene.json` | the nakkash scene, 155 layers, 24 shots |
| `build_scene2.py` | generates `scene.json` from the narration timings |
| `beats.py` | the 16 narration lines |
| `synth2.py` | edge-tts synthesis with word boundaries |
| `build_audio.py` | narration assembly, music bed, mux to mp4 |
| `fetch_images.py` | Commons search, licence filter, download |
| `assets.md` | every photograph: subject, licence, author, source page |
| `plates.md` | which photograph carries which line, in order |
| `script.md` | the script with beat timings |

## Known limits found

- No subtitle layer or SRT import; captions are text layers with spans.
- No AAC on Linux: sound has to leave as `.mov`/`.wav` and be remuxed.
- A video layer plays one clip (`offset`, `stretch`); there is no timeline for
  cutting long archive footage, so footage assembly still belongs to ffmpeg.
- No 3D camera parallax in this cut: the motion is per-layer scale, drift and
  wipes, not a camera moving through the frame.
