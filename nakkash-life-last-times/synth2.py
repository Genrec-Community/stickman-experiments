import asyncio, json, subprocess, sys, time, edge_tts
from beats import BEATS

VOICE = "en-US-AndrewNeural"
RATE = "+6%"


async def one(bid, text, tries=3):
    for attempt in range(tries):
        try:
            c = edge_tts.Communicate(text, VOICE, rate=RATE, boundary="WordBoundary")
            path = "audio/%s.mp3" % bid
            words = []
            with open(path, "wb") as f:
                async for ch in c.stream():
                    if ch["type"] == "audio":
                        f.write(ch["data"])
                    elif ch["type"] == "WordBoundary":
                        words.append({"t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "w": ch["text"]})
            dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
                                                "format=duration", "-of", "csv=p=0", path]).strip())
            if dur > 0.2 and words:
                return {"id": bid, "text": text, "file": path, "dur": dur, "words": words}
            print("short/nowords", bid, dur, len(words), flush=True)
        except Exception as e:
            print("retry", bid, attempt, type(e).__name__, flush=True)
            await asyncio.sleep(1.0)
    return None


async def main():
    start = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    end = int(sys.argv[2]) if len(sys.argv) > 2 else len(BEATS)
    t0 = time.time()
    for bid, text in BEATS[start:end]:
        if time.time() - t0 > 95:
            print("time guard, stopping at", bid, flush=True)
            break
        r = await one(bid, text)
        if r is None:
            print("FAILED", bid, flush=True)
            continue
        json.dump(r, open("audio/%s.json" % bid, "w"))
        print("%-10s %6.2fs %3d words" % (bid, r["dur"], len(r["words"])), flush=True)


asyncio.run(main())
