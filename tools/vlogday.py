"""Build day vlogs: auto long (horizontal, speech-based trimming) + manual reel. Usage: vlogday.py <spec.json> long|reel"""
import sys, json, subprocess
sys.path.insert(0, "/home/claude/scripts")
from render import seg, seg_av, SEG
from finalize import finalize

PAD_A, PAD_B, GAP = 0.25, 0.4, 1.3


def speech_intervals(tr, dur):
    iv = []
    for s in tr:
        for w in s["w"]:
            a, b = max(0, w[0] - PAD_A), min(dur, w[1] + PAD_B)
            if iv and a - iv[-1][1] < GAP: iv[-1][1] = max(iv[-1][1], b)
            else: iv.append([a, b])
    return [x for x in iv if x[1] - x[0] > 0.6]


def concat(name, files):
    lst = f"{SEG}/{name}.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in files))
    cat = f"{SEG}/{name}_cat.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", cat], check=True)
    return cat


def long_plan(spec):
    T = json.load(open(spec["transcripts"]))
    plan, t, titles = [], 0.0, []
    for c in spec["long"]:          # c: {name, dur, T, cx, broll(optional), skip(list of [a,b]), title, keep(list) }
        name, dur = c["name"], c["dur"]
        if "keep" in c: iv = [list(x) for x in c["keep"]]
        else:
            iv = speech_intervals(T.get(name, []), dur)
            if not iv: iv = [[max(0, dur / 2 - 2), min(dur, dur / 2 + 2)]] if dur >= 2 else [[0, dur]]
        for sk in c.get("skip", []):
            new = []
            for a, b in iv:
                if sk[1] <= a or sk[0] >= b: new.append([a, b]); continue
                if sk[0] > a: new.append([a, sk[0]])
                if sk[1] < b: new.append([sk[1], b])
            iv = [x for x in new if x[1] - x[0] > 0.6]
        if c.get("title") and iv: titles.append((round(t + 0.3, 2), round(t + 4.0, 2), [c["title"]], 52, 110))
        for a, b in iv:
            plan.append((name, round(a, 2), round(b, 2), c.get("T", 0), c.get("cx", 0.5)))
            t += b - a
    return plan, titles, t


if __name__ == "__main__":
    spec = json.load(open(sys.argv[1])); what = sys.argv[2]
    if what == "plan":
        plan, titles, t = long_plan(spec); print(len(plan), "pieces", round(t / 60, 1), "min")
    elif what == "long":
        plan, titles, t = long_plan(spec)
        print("long", round(t / 60, 1), "min", flush=True)
        files = [seg(n, a, b, T=TT, cx=cx, orient="h") for (n, a, b, TT, cx) in plan]
        cat = concat(spec["name"] + "_youtube", files)
        finalize(spec["name"] + "_youtube", cat, "h", titles, nosubs=spec.get("nosubs", False))
    elif what == "reel":
        files, titles, t = [], [], 0.0
        for it in spec["reel"]:     # {name, ss, to, T, cx, title} or {audio, videos}
            if "audio" in it: f = seg_av(tuple(it["audio"]), [tuple(v) for v in it["videos"]], orient="v"); d = it["audio"][2] - it["audio"][1]
            else: f = seg(it["name"], it["ss"], it["to"], T=it.get("T", 0), cx=it.get("cx", 0.5), orient="v"); d = it["to"] - it["ss"]
            if it.get("title"): titles.append((round(t, 2), round(t + d, 2), it["title"], 70, 760))
            files.append(f); t += d
        print("reel", round(t, 1), flush=True)
        cat = concat(spec["name"] + "_reel", files)
        finalize(spec["name"] + "_reel", cat, "v", titles, nosubs=spec.get("nosubs", False))
