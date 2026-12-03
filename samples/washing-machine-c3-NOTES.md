# C3 source handoff — How a washing machine works

## Style

- Style: **C3 Animated3D-world Cartoon** (Three.js sets + Remotion, drawn 2D characters placed in the 3D world).
- Format: native **1080×1920**, **30 fps**, vertical Short. Composition `Short` only.
- Engine: preserved the supplied `src/engine/Stage.tsx`, `Toon.tsx`, `kit.tsx`, `draw.ts`, `tex.ts` and `Captions.tsx` grammar (camera glides, ink/depth pass, warm/cool grade, depth-of-field, one-or-two-word captions).
- Topic: **How a washing machine works**.
- Narration: **145 words**, measured **51.73 s** (within the 40–52 s target and the 55 s hard ceiling).
- Music bed: `"Wholesome"` by Kevin MacLeod (incompetech.com), CC-BY 4.0, mixed quietly under the narration with `/home/runner/w/music-mix.sh` into `public/ep1/mix.wav`. The attribution line is in `metadata.json`'s description.

## Part A — Clean TTS voiceover script (verbatim)

Your favorite shirt is stained with grass and grease. You toss it in a metal drum, add a scoop of powder, and walk away. Forty minutes later, it's clean. The secret isn't soap alone—it's a partnership: chemistry and spin. Water soaks the fabric. Detergent molecules, called surfactants, grab the grease at one end and water at the other, lifting dirt off the fibers. Then the drum tumbles the clothes, so fabric rubs against fabric and knocks the loosened dirt away. The dirty water drains out. Finally, the drum spins fast. That spin uses centrifugal force—spinning pushes water outward—flinging droplets through the holes in the drum and down the drain. A quick rinse repeats the cycle. So a washing machine doesn't scrub the way your hands do. It lets water, chemistry, and spin do the work—then hands your shirt back, almost dry.

Word count: 145. Measured narration: 51.73 s (TTS at the channel's +12% rate).

## Part B — Scene-by-scene visual & timing breakdown (JSON)

```json
{
  "title_card": "WASHING MACHINE",
  "opening_style": "Present-Tense Drop",
  "word_count": 145,
  "estimated_seconds": 52,
  "target_wpm": 168,
  "loop_check": "then hands your shirt back, almost dry -> Your favorite shirt is stained with grass and grease",
  "beats": [
    {
      "stage": "Scenario",
      "time": "0:00-0:03",
      "narration": "Your favorite shirt is stained with grass and grease.",
      "visual_cue": "Laundry room, wide: a warm home laundry with a front-load washer, a basket, and Maya holding up a stained shirt."
    },
    {
      "stage": "Scenario",
      "time": "0:03-0:07",
      "narration": "You toss it in a metal drum, add a scoop of powder, and walk away.",
      "visual_cue": "Washer door close-up: the open round drum, a scoop of white powder on the lid, and a shirt card arcing into the drum."
    },
    {
      "stage": "Scenario",
      "time": "0:07-0:09",
      "narration": "Forty minutes later, it's clean.",
      "visual_cue": "Sunlit laundry corner: a wall clock's hands spin while a clean shirt hangs on a hanger by the window."
    },
    {
      "stage": "Escalation & Name-Drop",
      "time": "0:09-0:11",
      "narration": "The secret isn't soap alone—",
      "visual_cue": "Diagram stage, wide: a giant soap molecule stands beside a slowly turning drum ring on an indigo stage."
    },
    {
      "stage": "Escalation & Name-Drop",
      "time": "0:11-0:13",
      "narration": "it's a partnership: chemistry and spin.",
      "visual_cue": "Diagram stage, split: a chemistry flask on the left and the turning drum ring on the right, joined by a bright beam."
    },
    {
      "stage": "Mechanism",
      "time": "0:13-0:15",
      "narration": "Water soaks the fabric.",
      "visual_cue": "Drum interior cutaway: blue water rises over folded fabric inside the round drum."
    },
    {
      "stage": "Mechanism",
      "time": "0:15-0:18",
      "narration": "Detergent molecules, called surfactants,",
      "visual_cue": "Lab bench parade: rows of surfactant molecules with round heads and wavy tails line up under a bright teal light."
    },
    {
      "stage": "Mechanism",
      "time": "0:18-0:23",
      "narration": "grab the grease at one end and water at the other, lifting dirt off the fibers.",
      "visual_cue": "Fiber macro: a thick rope-like fiber with a brown grease blob; surfactants swim in and lift the blob away."
    },
    {
      "stage": "Mechanism",
      "time": "0:23-0:29",
      "narration": "Then the drum tumbles the clothes, so fabric rubs against fabric and knocks the loosened dirt away.",
      "visual_cue": "Drum tumble cutaway: coloured cloths rotate and rub against each other in a warm soapy cross-section, bubbles drifting."
    },
    {
      "stage": "Mechanism",
      "time": "0:29-0:31",
      "narration": "The dirty water drains out.",
      "visual_cue": "Drain pipe cutaway: brown-grey water swirls down a green pipe and through a valve toward a sewer grate."
    },
    {
      "stage": "Mechanism",
      "time": "0:31-0:33",
      "narration": "Finally, the drum spins fast.",
      "visual_cue": "Spin cutaway: the perforated drum blurs into motion, water beads gathering at the holes."
    },
    {
      "stage": "Mechanism",
      "time": "0:33-0:38",
      "narration": "That spin uses centrifugal force—spinning pushes water outward—",
      "visual_cue": "Outer tub cutaway: droplets leave the spinning drum and streak outward to the tub wall, arrows showing the outward push."
    },
    {
      "stage": "Mechanism",
      "time": "0:38-0:41",
      "narration": "flinging droplets through the holes in the drum and down the drain.",
      "visual_cue": "Droplet drain close-up: blue beads stream through drum holes and fall down a clear drain pipe."
    },
    {
      "stage": "Mechanism",
      "time": "0:41-0:43",
      "narration": "A quick rinse repeats the cycle.",
      "visual_cue": "Rinse drum: clean aqua water sloshes over fresh clothes, bubbles settling in a bright cutaway."
    },
    {
      "stage": "Punch & Loop",
      "time": "0:43-0:47",
      "narration": "So a washing machine doesn't scrub the way your hands do.",
      "visual_cue": "Laundry room return: Maya stands by the washer holding the clean shirt, warm morning light."
    },
    {
      "stage": "Punch & Loop",
      "time": "0:47-0:52",
      "narration": "It lets water, chemistry, and spin do the work—then hands your shirt back, almost dry.",
      "visual_cue": "Laundry room close: Maya hands the clean shirt toward the camera, a few water beads still on it."
    }
  ]
}
```

## Backdrops

Sixteen distinct lit 3D sets/compositions (set changes every 1.8–6.4 s; no backdrop held longer than 6.4 s):

1. Home laundry room, wide (washer, basket, shelf, Maya).
2. Washer door close-up, open drum with powder scoop.
3. Sunlit laundry corner with spinning wall clock and hanging clean shirt.
4. Indigo molecule diagram stage, wide (soap molecule + drum ring).
5. Indigo split diagram stage (chemistry flask + drum ring + beam).
6. Washer drum interior cutaway with rising blue water.
7. Bright lab-bench surfactant parade with detergent box.
8. Fiber macro with grease blob and attaching surfactants.
9. Warm drum-tumble cutaway with rotating cloths and bubbles.
10. Green drain-pipe cutaway with valve and sewer grate.
11. Steel-blue spin cutaway with motion streaks and droplets.
12. Outer-tub cutaway with outward arrows and flung droplets.
13. Drum-hole droplet-drain close-up.
14. Bright aqua rinse drum.
15. Laundry room return with Maya and the clean shirt.
16. Laundry room close-up, shirt handed back to camera.

## What worked

- The channel TTS route (`python3 /home/runner/w/tts.py`) produced clean per-shot WAVs; all 16 shots synthesized on the first pass.
- `public/ep1/voice.wav` was assembled from the measured per-shot WAVs with 0.03 s gaps; `episodes/ep1/timing.json` carries the measured shot starts/ends and per-word `w/start/end` entries in the existing schema.
- `music-mix.sh` succeeded and wrote a 52.43 s stereo 44.1 kHz `public/ep1/mix.wav` under the narration.
- `npx tsc --noEmit` passes on the final source.
- Cast is minimal and useful: Maya appears only in the opening, loading and closing beats; the mechanism shots are objects/cutaways.
- Captions use the existing `Captions` component (large white type, dark stroke, ~80% down the frame).

## Renderer complaints

- This agent session's headless Chromium could not create a WebGL context (`Error creating WebGL context`) for both default GL and `--gl=swiftshader`, so no still or MP4 was rendered here. This is an environment limitation, not a source error.
- Per the C3 exception, the full MP4 was intentionally not rendered in this session. A later deterministic step renders and validates the saved project.

## Bypassed gates (no approval fabricated)

- The Skill's human preview / design-approval gate was impossible in headless CI; the most conservative choices were used (no invented facts, no presenter, no medical advice).
- The Skill's visual still review was skipped because WebGL is unavailable here; a separate workflow step performs pixel QA after the deterministic render.
- Full-resolution render/ffprobe validation of the MP4 is deferred to that later step, per the C3 handoff rule.

## Render time

- Source preparation, narration, timing, sets, shots and music mix: approximately 25 minutes of session time.
- Full MP4 render: **not run** in this session (C3 handoff).

## Fact check

- Surfactants have a water-loving head and an oil-loving tail and lift grease into water — widely supported (Britannica "Surfactant"; American Chemical Society).
- Agitation/tumbling helps dislodge soil and keeps it suspended for rinsing — widely supported (Britannica "Detergent"; Explain That Stuff "Washing machines").
- The spin cycle uses centrifugal force to fling water through the drum holes — widely supported (Britannica "Centrifugal force").
- No studies, researchers, numbers or medical claims were invented.
