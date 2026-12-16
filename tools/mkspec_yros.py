import json,subprocess,glob
def dur(n):
    f=glob.glob(f'/home/claude/raw/ch/{n}.*')[0]
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def c(n,T,keep,title=None):
    n='IMG_'+str(n); D=dur(n); d={"name":n,"dur":D,"T":T,"keep":[[a,min(b,D)] for a,b in keep]}
    if title: d["title"]=title
    return d
long=[
 c(8827,2,[[5.7,9.6]],"RUMBO A ROSARIO"),
 c(8829,2,[[0,5.2],[11.3,19.4]]),
 c(8830,0,[[0.6,27.8]]),
 c(8833,0,[[0.6,10]]),
 c(8834,0,[[0,11.3]]),
 c(8835,0,[[0,10]]),
 c(8836,2,[[3.2,15.2]],"SE NOS QUEDÓ EL AUTO"),
 c(8837,0,[[0,4.9]]),
 c(8840,0,[[0,8]]),
 c(8841,0,[[0,21.3]]),
 c(8843,0,[[0,19.3]]),
 c(8844,0,[[0,18.8]]),
 c(8838,2,[[0.4,9.7]]),
 c(8847,2,[[0,9.9]]),
 c(8846,"R",[[0,15]]),
 c(8848,0,[[0,12.9]]),
 c(8856,2,[[1.1,12.4]]),
 c(8860,2,[[2.2,49.5]],"VARADOS EN RÍO SEGUNDO"),
 c(8861,0,[[0,16]]),
 c(8862,0,[[0,32.4]],"LLEGAMOS A ROSARIO"),
 c(8863,0,[[0,20]]),
]
def r(n,ss,to,T,cx=0.5): return {"name":"IMG_"+str(n),"ss":ss,"to":to,"T":T,"cx":cx}
reel=[r(8836,3.2,10,2),r(8829,0,5.2,2),r(8838,0.4,9.7,2),r(8847,0,5,2),r(8848,5.9,10.4,0),r(8841,0,8,0),
 r(8856,1.1,12.4,2),r(8860,8.3,16.4,2),r(8860,46.8,49.5,2),r(8862,20,24,0),r(8863,15.9,18.8,0)]
s={"name":"vlog_yendo_rosario","transcripts":"/home/claude/work/tr_yros.json","nosubs":True,"long":long,"reel":reel}
json.dump(s,open('/home/claude/work/spec_yendo_rosario.json','w'),indent=1)
print(sum(b-a for x in long for a,b in x['keep']), sum(x['to']-x['ss'] for x in reel))
