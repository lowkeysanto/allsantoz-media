"""Final pass: auto subtitles (whisper medium on the edited audio), swear muting, titles, loudness."""
import subprocess, json, os, re, wave, sys
import numpy as np

FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
SEG = "/home/claude/work/seg"
OUT = "/home/claude/out"
BAD = re.compile(r"^(boludo|boluda|boludos|boludez|pelotudo|pelotuda|puta|puto|putos|putas|mierda|carajo|concha|pija|verga|cagué|cague|cagó|cago|cagada|cagar|joder|forro|forra|chota|culo|tetas|garchar|coger|cogí|pajero|choto|orto|hdp|mierdas)$", re.I)
_model = None


def model():
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel(os.environ.get("WMODEL","small"), device="cpu", compute_type="int8", cpu_threads=2)
    return _model


def words_of(video):
    wav = video + ".wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
    w = wave.open(wav); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    segs, _ = model().transcribe(a, language="es", vad_filter=True, word_timestamps=True,
                                 initial_prompt="All Santoz Tour, San Juan, Lowkey, Lu, Lusan, Borja, Yaz, Ekiss, Brenda, Trenzas San Juan, Foals, Open Mic, Bodega Santiago Graffigna, Museo del Vino, Barbería Escobar, Barreal, El Leoncito, Ischigualasto, UNESCO.")
    W = []
    for s in segs:
        for x in s.words:
            W.append([round(x.start, 2), round(x.end, 2), x.word.strip()])
    os.remove(wav)
    return W


FIX = [(r"\bAll Sant[oa]s\b", "All Santoz"), (r"\bAll Santo's\b", "All Santoz"), (r"\bal [Ff]ajor\b", "alfajor"), (r"\b6 ?-?7\b", "six seven"),
       (r"\bgirófono\b", "micrófono"), (r"\bFouls\b", "Foals"), (r"\bFowls\b", "Foals"), (r"\bLoki\b", "Lowkey"), (r"\bLow ?key\b", "Lowkey"),
       (r"\bopen mic\b", "Open Mic"), (r"\bSan Juan Sea\b", "San Juan"), (r"\b(Arafiña|Graffiña|Grafiña|Grafinia|Grafigna)\b", "Graffigna"), (r"\bChihuahalastos?\b", "Ischigualasto"), (r"\blunesco\b", "la UNESCO"), (r"\bbinotecas?\b", "vinotecas"), (r"(\d) \.(\d{3})", r"\1.\2"), (r"\bAmigos? del Santos\b", "Amigos, All Santoz"), (r"\b(?:Ol|Al|Oel|Duel|Hol|Ols|Als|Olsanto|Alsanto)\s?Santo[sz]?\b", "All Santoz"), (r"\bOlsanto[sz]?\b", "All Santoz"), (r"\bdel Santo[sz]\b", "de All Santoz"), (r"\b[Rr]opa de pel[ií]c\w* de las vacas", "alfajor de Felices las Vacas"), (r"\bde pel[ií]c\w* (?:de )?las vacas", "de Felices las Vacas"), (r"\bSantos\b", "Santoz"), (r"\bBea Plotter\b", "BA Plotter"), (r"\bel X\b", "el Ekiss"), (r"\bvas X\?", "vas, Ekiss?"), (r"\bYas\b", "Yaz"), (r"\b[Oo]bra de [Tt]eatro\b", "obra de teatro"), (r"\bHora de Teatro\b", "obra de teatro"), (r"\bFranklin (?:Rouser|House|Rauson)\b", "Franklin Rawson"), (r"\b[SZ]a[bp]atillas? de Sosiris?\b", "Zapatillas Osiris"), (r"\bAnita Pap(?:[aá]|as)\b", "Anita Pau"), (r"\bH ?&I\b", "chain"), (r"\bAlbum\b", "Álbum"), (r"\balbum\b", "álbum"), (r"\bMorja\b", "Borja"), (r"\bLoki Santo\b", "Lowkey Santo"), (r"\bVinotecas\b", "vinotecas")]


def fix(t):
    for a, b in FIX: t = re.sub(a, b, t, flags=re.I)
    return t


def clean(w):
    return re.sub(r"[^\wáéíóúñü]", "", w.lower())


def chunks(W, maxc, maxdur=3.2):
    out, cur = [], []
    for w in W:
        if BAD.match(clean(w[2])):
            if cur: out.append(cur); cur = []
            continue
        if cur and ((len(w) > 3 and len(cur[-1]) > 3 and w[3] != cur[-1][3]) or len(" ".join(x[2] for x in cur + [w])) > maxc or w[1] - cur[0][0] > maxdur or w[0] - cur[-1][1] > 0.7):
            out.append(cur); cur = []
        cur.append(w)
        if w[2].endswith((".", "?", "!")) and len(" ".join(x[2] for x in cur)) > maxc * 0.45:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def ass(W, orient, path):
    if orient == "v":
        hdr = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\n"
               "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
               "Style: S,Poppins,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,4,0,8,70,70,1090,1\n")
        maxc = 26
    else:
        hdr = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\n\n[V4+ Styles]\n"
               "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
               "Style: S,Poppins,68,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,3.5,0,2,160,160,60,1\n")
        maxc = 46
    ev = "\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    lines = []
    prev = ""
    CH = chunks(W, maxc)
    for i, c in enumerate(CH):
        txt = " ".join(x[2] for x in c).strip()
        if not txt: continue
        txt = fix(txt)
        if not txt.strip(): continue
        if not prev or prev[-1] in ".?!¡¿" or c[0][0] - CH[i - 1][-1][1] > 1.2: txt = txt[0].upper() + txt[1:]
        prev = txt
        a, b = c[0][0], max(c[-1][1] + 0.15, c[0][0] + 0.6)
        if i + 1 < len(CH): b = min(b, CH[i + 1][0][0] - 0.02)
        lines.append(f"Dialogue: 0,{ts(a)},{ts(b)},S,,0,0,0,,{txt}")
    open(path, "w").write(hdr + ev + "\n".join(lines) + "\n")
    return len(lines)


def esc(t):
    return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%").replace(",", "\\,")


def finalize(name, cat, orient, titles, W=None, extrafix=None, nosubs=False, target_mib=370):
    """titles: list of (start, end, [lines], size, ycenter)"""
    wj = f"{SEG}/{name}_words.json"
    if W is None:
        W = json.load(open(wj)) if os.path.exists(wj) and (os.environ.get("REUSE_WORDS") or os.path.getmtime(wj) > os.path.getmtime(cat)) else words_of(cat)
    global FIX
    if extrafix: FIX = FIX + [tuple(x) for x in extrafix]
    json.dump(W, open(f"{SEG}/{name}_words.json", "w"), ensure_ascii=False)
    sub = f"{SEG}/{name}.ass"
    n = ass(W, orient, sub)
    vf = [] if nosubs else [f"subtitles={sub}:fontsdir=/usr/share/fonts/truetype/google-fonts"]
    if nosubs: n = 0
    for (a, b, ls, size, yc) in titles:
        lh = int(size * 1.22); y0 = yc - lh * len(ls) / 2
        for i, ln in enumerate(ls):
            if orient == "h":
                xy = f"x=70:y=h-{int(lh * (len(ls) - i)) + 70}"
            else:
                xy = f"x=(w-text_w)/2:y={int(y0 + i * lh)}"
            vf.append(f"drawtext=fontfile={FONT}:text='{esc(ln)}':fontsize={size}:fontcolor=white:borderw={max(3, size // 22)}:"
                      f"bordercolor=black@0.9:{xy}:enable='between(t\\,{a}\\,{b})'")
    mutes = [w for w in W if BAD.match(clean(w[2]))]
    af = [f"volume=enable='between(t,{w[0] - 0.05},{w[1] + 0.05})':volume=0" for w in mutes]
    af += ["loudnorm=I=-16:TP=-1.5:LRA=11", "aresample=48000"]
    if not vf: vf = ["null"]
    vfp = f"{SEG}/{name}_final_vf.txt"; open(vfp, "w").write(",".join(vf))
    afp = f"{SEG}/{name}_final_af.txt"; open(afp, "w").write(",".join(af))
    out = f"{OUT}/{name}.mp4"
    extra = ["-maxrate", "6M", "-bufsize", "12M"] if orient == "h" else []
    cd = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", cat], capture_output=True, text=True).stdout)
    vb = int((target_mib * 8 * 1048576 / cd - 170000) / 1000)
    if vb < 6000: extra = ["-maxrate", f"{vb}k", "-bufsize", f"{2 * vb}k"]
    preset, crf = "veryfast", "20"
    if os.environ.get("HQ") and orient == "h":
        extra, preset, crf = ["-maxrate", "12M", "-bufsize", "24M"], os.environ.get("HQPRESET", "medium"), "18"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cat, "-filter_script:v", vfp, "-filter_script:a", afp,
                    "-c:v", "libx264", "-preset", preset, "-crf", crf, *extra, "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out + ".part.mp4"], check=True)
    os.replace(out + ".part.mp4", out)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout)
    print(f"OK {name} {d:.1f}s subs={n} muted={len(mutes)} size={os.path.getsize(out) // 1_000_000}MB", flush=True)
    return out
