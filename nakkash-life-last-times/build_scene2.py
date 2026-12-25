import json, glob

beats = {}
for f in glob.glob("audio/*.json"):
    b = json.load(open(f))
    beats[b["id"]] = b

ORDER = ["hook", "unnoticed", "rule", "numbers", "firsts", "lasts", "carried",
         "shoes", "run", "called", "room", "warning", "tuesday", "half", "look", "close"]
GAP = {"hook": 0.9, "numbers": 0.7, "tuesday": 0.55, "close": 2.6}
LEAD = 0.9
starts = {}
t = LEAD
for bid in ORDER:
    starts[bid] = t
    t += beats[bid]["dur"] + GAP.get(bid, 0.5)
TOTAL = round(t + 0.4, 2)

AMBER = "#F0B25C"
WHITE = "#F7F3EC"
INK = "#07070A"

L = []


def add(d):
    L.append(d)
    return d


# every shot: (start, end, image, ken-burns dir, type text, size, y, accent)
SHOTS = [
    (0.15, 3.05, "assets/baby.jpg", "in", "somewhere in\nyour first year", 78, 470, "line"),
    (3.05, 5.15, "assets/u-father-1.jpg", "left", "someone put you down", 88, 520, "none"),
    (5.15, 7.60, "assets/u-father-1.jpg", "out", "for the last time", 104, 540, "dot"),
    (7.60, 9.60, "assets/city.jpg", "in", "you didn't notice", 82, 500, "none"),
    (9.60, 11.90, "assets/city.jpg", "right", "they didn't either", 82, 500, "line"),
    (11.90, 14.60, "assets/friends.jpg", "in", "the important things\nleave quietly", 84, 480, "none"),
    (14.60, 16.90, "assets/kids-2.jpg", "left", "firsts", 110, 470, "none"),
    (16.90, 19.60, "assets/walk.jpg", "right", "lasts", 110, 470, "none"),
    (19.60, 22.00, "assets/u-shoulders-1.jpg", "in", "the last time\nyou were carried", 70, 460, "line"),
    (22.00, 24.20, "assets/u-father-2.jpg", "out", "someone tied\nyour shoes", 70, 460, "none"),
    (24.20, 26.60, "assets/child.jpg", "in", "you ran for no reason", 74, 480, "dot"),
    (26.60, 29.20, "assets/friends.jpg", "right", "a friend called\njust to hear your voice", 64, 460, "none"),
    (29.20, 31.80, "assets/wedding.jpg", "in", "everyone you loved\nin one room", 64, 460, "line"),
    (31.80, 34.40, "assets/wedding.jpg", "out", "nobody took a photo", 74, 500, "none"),
    (34.40, 37.00, "assets/city.jpg", "in", "no countdown\non the screen", 74, 480, "none"),
    (37.00, 39.60, "assets/child.jpg", "right", "right now", 122, 480, "dot"),
    (39.60, 42.40, "assets/city.jpg", "out", "someone is doing\nsomething for the last time", 58, 470, "none"),
    (42.40, 45.00, "assets/work.jpg", "in", "you are there", 88, 490, "line"),
    (45.00, 47.60, "assets/work.jpg", "left", "half listening", 84, 500, "none"),
    (47.60, 50.20, "assets/walk.jpg", "right", "thinking about tomorrow", 66, 480, "none"),
    (50.20, 52.60, "assets/child.jpg", "in", "look up", 130, 500, "dot"),
    (52.60, 55.40, "assets/walk.jpg", "out", "not the length of it", 80, 490, "none"),
    (55.40, 58.60, "assets/baby.jpg", "in", "how many times\nyou noticed", 86, 480, "line"),
    (58.60, 66.40, "assets/friends.jpg", "right", "", 44, 880, "none"),
]

# ---- global: grade, vignette, caption bed
add({"id": "bg", "rect": "1920x1080", "fill": INK, "span": "0s-%.2fs" % TOTAL})

for i, (s, e, img, mv, txt, size, y, accent) in enumerate(SHOTS):
    sid = "s%02d" % i
    # image with a ken burns move, each shot a different direction and rate
    if mv == "in":
        anim = {"scale": "1.06 -> 1.17", "x": "rest -> rest", "y": "rest -> rest"}
    elif mv == "out":
        anim = {"scale": "1.17 -> 1.06", "x": "rest -> rest", "y": "rest -> rest"}
    elif mv == "left":
        anim = {"scale": "1.14 -> 1.18", "x": "rest+60 -> rest-60", "y": "rest -> rest"}
    elif mv == "right":
        anim = {"scale": "1.14 -> 1.18", "x": "rest-60 -> rest+60", "y": "rest -> rest"}
    else:
        anim = {"scale": "1.10 -> 1.16", "x": "rest -> rest", "y": "rest-40 -> rest+40"}
    anim = {k: v + " @%.2fs-%.2fs linear" % (s, e) for k, v in anim.items()}
    add({"id": "img-" + sid, "image": img, "box": [1920, 1080], "at": "center center",
         "fit": "cover", "span": "%.2fs-%.2fs" % (s, e), "anim": anim,
         "check": {"offscreen": "intended"}})
    # cold grade over the plate
    add({"id": "gr-" + sid, "rect": "1920x1080", "fill": "#0E1526", "blend": "multiply",
         "opacity": 0.62, "span": "%.2fs-%.2fs" % (s, e)})
    # a wipe that clears the shot in
    add({"id": "wipe-" + sid, "rect": "1920x1080", "fill": "#000000", "span": "%.2fs-%.2fs" % (s, s + 0.30),
         "anim": {"x": "0 -> -1980 @%.2fs-%.2fs in-out-quint" % (s, s + 0.30)}})
    # kinetic type
    add({"id": "t-" + sid, "text": txt, "font": "Inter Variable %d 700" % size, "fill": WHITE,
         "at": "center %d" % y, "span": "%.2fs-%.2fs" % (s + 0.06, e - 0.04),
         "style": {"align": "center", "caps": "normal", "tracking": -18},
         "in": "fade-up word 26px 11f out-expo stagger 1.2f",
         "out": "fade 7f in-cubic"})
    if accent == "line":
        add({"id": "ln-" + sid, "at": "center %d" % (y + size * 0.95),
             "shapes": [{"rect": [420, 3]}, {"fill": AMBER}],
             "span": "%.2fs-%.2fs" % (s + 0.15, e - 0.04),
             "anim": {"scale-x": "0 -> 1 @%.2fs-%.2fs out-expo" % (s + 0.15, s + 0.75)}})
    if accent == "dot":
        add({"id": "dt-" + sid, "shapes": [{"ellipse": [18, 18]}, {"fill": AMBER}],
             "at": "%d %d" % (1500, y - 120), "span": "%.2fs-%.2fs" % (s + 0.1, e - 0.04),
             "fx": [{"glow": 26, "intensity": 0.9}],
             "anim": {"scale": "0.4 -> 1.3 @%.2fs-%.2fs out-cubic" % (s + 0.1, s + 0.8)}})

# counters over the numbers beat, kept on top of the picture
n0 = starts["numbers"]
def count_keys(start, end, final, steps=22):
    times = [start + (end - start) * i / (steps - 1) for i in range(steps)]
    vals = []
    for i in range(steps):
        f = i / (steps - 1)
        e = 1 - (1 - f) ** 3
        vals.append("{:,}".format(int(round(final * e))))
    vals[-1] = "{:,}".format(final)
    return vals, times

add({"id": "num-dim", "rect": "1920x1080", "fill": "#05070C", "blend": "multiply", "opacity": 0.55,
     "span": "%.2fs-%.2fs" % (n0 - 0.1, n0 + 5.6)})
for j, (off0, off1, final, label) in enumerate([(0.05, 1.5, 2500000000, "heartbeats"),
                                                (1.7, 3.1, 600000000, "breaths"),
                                                (3.3, 4.6, 4000, "weeks")]):
    v, tt = count_keys(n0 + off0, n0 + off1, final)
    add({"id": "cnt%d" % j, "text": v[-1], "font": "Inter Variable 132 700", "fill": WHITE,
         "at": "center 500", "span": "%.2fs-%.2fs" % (n0 + off0, n0 + off1 + 0.45),
         "style": {"align": "center"},
         "anim": {"text": [[round(x, 2), y] for x, y in zip(tt, v)]}})
    add({"id": "cntl%d" % j, "text": label, "font": "Inter Variable 32 600", "fill": AMBER,
         "at": "center 606", "span": "%.2fs-%.2fs" % (n0 + off0, n0 + off1 + 0.45),
         "style": {"align": "center", "tracking": 420, "caps": "all"}})

# caption legibility bed + vignette, over everything
add({"id": "bed", "at": "center 896", "span": "0s-%.2fs" % TOTAL,
     "shapes": [{"rect": [1920, 260]},
                {"gradient-fill": [{"stop": "#000000", "opacity": 0.0},
                                   {"stop": "#000000", "opacity": 0.62, "offset": 0.55},
                                   {"stop": "#000000", "opacity": 0.0, "offset": 1}],
                 "type": "linear", "start": [0, -130], "end": [0, 130]}]})
add({"id": "vig", "span": "0s-%.2fs" % TOTAL, "at": "center center",
     "shapes": [{"rect": [1920, 1080]},
                {"gradient-fill": [{"stop": "#000000", "opacity": 0.0},
                                   {"stop": "#000000", "opacity": 0.0, "offset": 0.5},
                                   {"stop": "#000000", "opacity": 0.72, "offset": 1}],
                 "type": "radial", "start": [0, 0], "end": [1500, 0]}]})

# ---- captions from word timings
def caption_chunks(bid, maxchars=34, maxwords=6):
    b = beats[bid]
    words = b["words"]
    base = starts[bid]
    out, cur, cur_t = [], [], None
    for w in words:
        cand = " ".join([c["w"] for c in cur] + [w["w"]])
        if cur and (len(cand) > maxchars or len(cur) >= maxwords):
            out.append((cur_t, cur))
            cur, cur_t = [], None
        if cur_t is None:
            cur_t = w["t"]
        cur.append(w)
    if cur:
        out.append((cur_t, cur))
    res = []
    for i, (st, ws) in enumerate(out):
        end = ws[-1]["t"] + ws[-1]["d"] + 0.18
        if i + 1 < len(out):
            end = min(end + 0.05, out[i + 1][0] - 0.04)
        res.append((base + st - 0.05, base + end, " ".join(c["w"] for c in ws)))
    return res

cap_id = 0
for bid in ORDER:
    for (s, e, txt) in caption_chunks(bid):
        cap_id += 1
        add({"id": "cap-%02d" % cap_id, "text": txt, "font": "Inter Variable 40 600", "fill": WHITE,
             "at": "center 962", "span": "%.2fs-%.2fs" % (s, e),
             "style": {"align": "center", "tracking": -4, "stroke": "#05060A", "stroke-width": 6}})

# credit line for the CC BY / CC BY-SA photographs
add({"id": "credit", "text": "photographs: Wikimedia Commons (see assets.md)", "font": "Inter Variable 22 500",
     "fill": "#8D95A4", "at": "center 1046", "span": "%.2fs-%.2fs" % (TOTAL - 3.2, TOTAL - 0.3),
     "style": {"align": "center", "caps": "normal"}})

scene = {"nakkash": 1, "size": "1080p", "fps": 30, "dur": "%.2fs" % TOTAL, "bg": INK, "layers": L}
json.dump(scene, open("scene2.json", "w"), indent=1)
print("shots", len(SHOTS), "layers", len(L), "dur", TOTAL, "captions", cap_id)
