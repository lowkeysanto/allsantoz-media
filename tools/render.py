import subprocess, json, os, glob

RAW = "/home/claude/raw"
SEG = "/home/claude/work/seg"
OUT = "/home/claude/out"
os.makedirs(SEG, exist_ok=True); os.makedirs(OUT, exist_ok=True)
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
SIZE = {"v": (1080, 1920), "h": (1920, 1080)}

HDR = "zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv"
_paths = {}


def path(name):
    if name in _paths: return _paths[name]
    for d in ["ch", "d1", "d2", "tb", "ida", "yas", "trz"]:
        g = glob.glob(f"{RAW}/{d}/{name}.*")
        if g:
            _paths[name] = g[0]; return g[0]
    raise FileNotFoundError(name)


def probe(f):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,color_transfer:stream_side_data=rotation", "-of", "json", f],
                       capture_output=True, text=True).stdout
    s = json.loads(o)["streams"][0]
    rot = 0
    for sd in s.get("side_data_list", []) or []:
        if "rotation" in sd: rot = int(sd["rotation"])
    w, h = s["width"], s["height"]
    if abs(rot) == 90: w, h = h, w
    return w, h, s.get("color_transfer") == "arib-std-b67"


def seg(name, ss, to, T=0, cx=0.5, orient="v", cy=0.5):
    """T: 0 none, 1/2 transpose, True->2, 'R' rotate 180"""
    if T is True: T = 2
    W, H = SIZE[orient]
    key = f"{orient}_{name}_{ss}_{to}_{T}_{cx}_{cy}".replace(".", "p")
    out = f"{SEG}/{key}.mp4"
    if os.path.exists(out): return out
    f = path(name)
    w, h, hdr = probe(f)
    vf = []
    if T in (1, 2):
        vf.append(f"transpose={T}"); w, h = h, w
    elif T == "R":
        vf.append("hflip,vflip")
    if w / h > W / H + 0.01:
        cw = int(h * W / H) // 2 * 2
        x = int(min(max(cx * w - cw / 2, 0), w - cw)) // 2 * 2
        vf.append(f"crop={cw}:{h}:{x}:0")
    elif w / h < W / H - 0.01:
        ch = int(w * H / W) // 2 * 2
        y = int(min(max(cy * h - ch / 2, 0), h - ch)) // 2 * 2
        vf.append(f"crop={w}:{ch}:0:{y}")
    vf.append(f"scale={W}:{H}:flags=lanczos")
    if hdr: vf.append(HDR)
    if name.startswith("C00"): vf.append("eq=contrast=1.12:saturation=1.06:gamma=0.97")
    vf += ["fps=30", "format=yuv420p", "setsar=1"]
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-to", str(to), "-i", f,
           "-vf", ",".join(vf), "-af", "aresample=48000,aformat=channel_layouts=stereo",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-c:a", "aac", "-b:a", "192k",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out + ".part.mp4"]
    subprocess.run(cmd, check=True)
    os.replace(out + ".part.mp4", out)
    return out


def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


def build(name, segs, texts, orient="v"):
    """segs: list of seg() arg tuples/dicts; texts: (start,end,[lines],size,ycenter)"""
    files = []
    for s in segs:
        if isinstance(s, dict): files.append(seg(orient=orient, **s))
        else:
            s = list(s)
            kw = {}
            if len(s) > 3: kw["T"] = s[3]
            if len(s) > 4: kw["cx"] = s[4]
            files.append(seg(s[0], s[1], s[2], orient=orient, **kw))
    lst = f"{SEG}/{name}.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in files))
    cat = f"{SEG}/{name}_cat.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", cat], check=True)
    dt = []
    for (a, b, lines, size, yc) in texts:
        lh = int(size * 1.22)
        y0 = yc - lh * len(lines) / 2
        for i, ln in enumerate(lines):
            bw = max(3, size // 22)
            dt.append(f"drawtext=fontfile={FONT}:text='{esc(ln)}':fontsize={size}:fontcolor=white:"
                      f"borderw={bw}:bordercolor=black@0.9:x=(w-text_w)/2:y={int(y0 + i * lh)}:"
                      f"enable='between(t,{a},{b})'")
    out = f"{OUT}/{name}.mp4"
    tmpf = f"{SEG}/{name}_vf.txt"
    open(tmpf, "w").write(",".join(dt) if dt else "null")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cat, "-filter_script:v", tmpf,
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], check=True)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout)
    print(f"OK {name} {d:.1f}s", flush=True)
    return out


def seg_av(*a, **k):
    raise NotImplementedError("seg_av")
