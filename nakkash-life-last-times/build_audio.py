import json, subprocess, glob, sys

beats = {}
for f in glob.glob("audio/*.json"):
    b = json.load(open(f))
    beats[b["id"]] = b

ORDER = ["hook", "unnoticed", "rule", "numbers", "firsts", "lasts", "carried",
         "shoes", "run", "called", "room", "warning", "tuesday", "half", "look", "close"]
GAP_AFTER = {"hook": 0.9, "numbers": 0.7, "tuesday": 0.55, "close": 2.6}
LEAD = 0.9

starts = {}
t = LEAD
for bid in ORDER:
    starts[bid] = t
    t += beats[bid]["dur"] + GAP_AFTER.get(bid, 0.5)
TOTAL = 67.06

inputs = []
filters = []
labels = []
for i, bid in enumerate(ORDER):
    inputs += ["-i", "audio/%s.mp3" % bid]
    ms = int(round(starts[bid] * 1000))
    filters.append("[%d:a]aresample=48000,aformat=channel_layouts=stereo,adelay=%d|%d[a%d]" % (i, ms, ms, i))
    labels.append("[a%d]" % i)
filters.append("%samix=inputs=%d:normalize=0:duration=longest,apad=whole_dur=%.2f,alimiter=limit=0.95[narr]"
               % ("".join(labels), len(ORDER), TOTAL + 0.4))

cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + ["-filter_complex", ";".join(filters),
                                                   "-map", "[narr]", "-ar", "48000", "out/narration.wav"]
print("narration...")
subprocess.run(cmd, check=True)

# music bed: low drone, slow pulse, faint air
music = ("ffmpeg -y -v error "
         "-f lavfi -i \"sine=frequency=55:duration=%.2f\" "
         "-f lavfi -i \"sine=frequency=82.5:duration=%.2f\" "
         "-f lavfi -i \"sine=frequency=110:duration=%.2f\" "
         "-f lavfi -i \"anoisesrc=d=%.2f:c=pink:a=0.5\" "
         "-filter_complex \""
         "[0:a]volume=0.5[a0];[1:a]volume=0.35[a1];[2:a]volume=0.12,tremolo=f=0.6:d=0.7[a2];"
         "[a0][a1][a2]amix=inputs=3:normalize=0,lowpass=f=260,"
         "tremolo=f=1.15:d=0.35,volume=0.5[drone];"
         "[3:a]lowpass=f=900,highpass=f=180,volume=0.05,"
         "afade=t=in:d=3,afade=t=out:st=%.2f:d=4[air];"
         "[drone][air]amix=inputs=2:normalize=0,afade=t=in:d=1.5,afade=t=out:st=%.2f:d=4[out]\" "
         "-map \"[out]\" -ar 48000 out/music.wav" % (TOTAL + 0.4, TOTAL + 0.4, TOTAL + 0.4, TOTAL + 0.4,
                                                     TOTAL - 2.4, TOTAL - 2.6))
print("music...")
subprocess.run(music, shell=True, check=True)

print("mix...")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "out/narration.wav", "-i", "out/music.wav",
                "-filter_complex",
                "[0:a]volume=1.0[n];[1:a]volume=0.30[m];[n][m]amix=inputs=2:normalize=0:duration=longest,"
                "alimiter=limit=0.95,loudnorm=I=-16:TP=-1.5:LRA=11[out]",
                "-map", "[out]", "-ar", "48000", "out/mix.wav"], check=True)

print("concat video...")
open("out/list.txt", "w").write("file 'seg1.mp4'\nfile 'seg2.mp4'\n")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", "out/list.txt",
                "-c", "copy", "out/video.mp4"], check=True)

print("mux...")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "out/video.mp4", "-i", "out/mix.wav",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                "-shortest", "out/life.mp4"], check=True)
print(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                      "format=duration,size:stream=codec_name,width,height,r_frame_rate,channels",
                      "-of", "default=nw=1", "out/life.mp4"], capture_output=True, text=True).stdout)
