import json, os, re, urllib.parse, urllib.request

UA = {"User-Agent": "instinct-video/1.0 (video test; contact shyam@example.org)"}
OUT = "assets"
os.makedirs(OUT, exist_ok=True)

QUERIES = [
    ("newborn", "newborn baby"),
    ("carried", "man carrying child"),
    ("child", "child running"),
    ("shoes", "tying shoelaces"),
    ("school", "children classroom"),
    ("teen", "teenagers"),
    ("friends", "friends laughing"),
    ("wedding", "wedding couple"),
    ("family", "family dinner"),
    ("work", "office people"),
    ("elder", "elderly hands"),
    ("crowd", "crowd street"),
    ("portrait", "old man portrait"),
    ("mother", "mother baby"),
    ("walk", "people walking"),
    ("baby", "baby feet"),
    ("hands", "holding hands"),
    ("city", "city street people"),
]

API = "https://commons.wikimedia.org/w/api.php"


def api(params):
    params["format"] = "json"
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def lic_of(meta):
    return ((meta.get("LicenseShortName") or {}).get("value", "") + " " +
            (meta.get("License") or {}).get("value", "")).strip()


def rank(lic):
    s = lic.lower().replace("-", " ")
    if "public domain" in s or "cc0" in s or s.startswith("pd"):
        return 0
    if "cc by" in s:
        return 1
    if "cc by-sa" in s:
        return 2
    return 9


rows = []
for key, q in QUERIES:
    try:
        d = api({"action": "query", "generator": "search",
                 "gsrsearch": "filetype:bitmap " + q, "gsrnamespace": "6", "gsrlimit": "12",
                 "prop": "imageinfo", "iiprop": "url|extmetadata|size", "iiurlwidth": "2000",
                 "iiextmetadatafilter": "LicenseShortName|License|Artist|Credit|ImageDescription"})
    except Exception as e:
        print("query failed", key, e)
        continue
    cands = []
    for pid, p in (d.get("query") or {}).get("pages", {}).items():
        ii = (p.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata") or {}
        lic = lic_of(meta)
        r = rank(lic)
        if r > 2:
            continue
        url = ii.get("thumburl") or ii.get("url")
        if not url:
            continue
        ext = os.path.splitext(url.split("?")[0])[1].lower()
        if ext not in (".jpg", ".jpeg", ".png"):
            continue
        cands.append((r, p.get("title", ""), url, lic, meta, ii))
    cands.sort(key=lambda c: c[0])
    if not cands:
        print("%-9s none" % key)
        continue
    r, title, url, lic, meta, ii = cands[0]
    name = "%s%s" % (key, os.path.splitext(url.split("?")[0])[1].lower())
    path = os.path.join(OUT, name)
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=90) as resp, open(path, "wb") as f:
            f.write(resp.read())
    except Exception as e:
        print("dl failed", name, e)
        continue
    artist = re.sub("<[^>]+>", "", (meta.get("Artist") or {}).get("value", "")).strip()
    rows.append({"key": key, "file": path, "title": title, "license": lic,
                 "artist": artist[:160],
                 "page": "https://commons.wikimedia.org/wiki/" + title.replace(" ", "_"),
                 "w": ii.get("width"), "h": ii.get("height"), "bytes": os.path.getsize(path)})
    print("%-9s %-28s %-14s %s" % (key, lic, "%dx%d" % (ii.get("width") or 0, ii.get("height") or 0), title[:55]))

json.dump(rows, open("assets.json", "w"), indent=1)
print("total", len(rows))
