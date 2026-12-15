import re,sys,subprocess
def ls(fid):
    h=subprocess.run(["curl","-s",f"https://drive.google.com/embeddedfolderview?id={fid}"],capture_output=True,text=True).stdout
    out=[]
    for m in re.finditer(r'id="entry-([^"]+)".*?flip-entry-title">([^<]*)',h,re.S):
        out.append((m.group(1),m.group(2)))
    return out
for fid in sys.argv[1:]:
    seen=set()
    for i,t in ls(fid):
        if i in seen: continue
        seen.add(i); print(i,t)
