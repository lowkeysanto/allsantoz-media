# transcribe every raw clip as it appears; out json {name:[{t, w:[[s,e,word]]}]}
import sys,os,json,time,glob,subprocess
from faster_whisper import WhisperModel
d,out,lst=sys.argv[1],sys.argv[2],sys.argv[3]
names=[l.split()[1].rsplit('.',1)[0] for l in open(lst)]
T=json.load(open(out)) if os.path.exists(out) else {}
m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=1)
while True:
    todo=[n for n in names if n not in T]
    if not todo: break
    did=False
    for n in todo:
        f=glob.glob(f"{d}/{n}.MOV")+glob.glob(f"{d}/{n}.mp4")
        if not f: continue
        wav=f"/tmp/{n}.wav"
        subprocess.run(["ffmpeg","-v","error","-y","-i",f[0],"-vn","-ac","1","-ar","16000",wav])
        segs=[]
        if os.path.exists(wav) and os.path.getsize(wav)>2000:
            s,_=m.transcribe(wav,language="es",vad_filter=True,word_timestamps=True,initial_prompt="All Santoz, Lowkey, Lu, Borja, Yaz, Santiago de Chile, Open Mic.")
            for x in s:
                segs.append({"t":x.text.strip(),"w":[[round(w.start,2),round(w.end,2),w.word.strip()] for w in (x.words or [])]})
        try: os.remove(wav)
        except: pass
        T[n]=segs; json.dump(T,open(out,"w"),ensure_ascii=False); print("tr",n,flush=True); did=True
    if not did: time.sleep(30)
