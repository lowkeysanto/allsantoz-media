import json,subprocess,glob
def dur(n):
    f=glob.glob(f'/home/claude/raw/ch/{n}.*')[0]
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def c(n,T,keep,title=None):
    n='IMG_'+str(n); D=dur(n); d={"name":n,"dur":D,"T":T,"keep":[[a,min(b,D)] for a,b in keep]}
    if title: d["title"]=title
    return d
long=[
 c(8867,0,[[2.2,5.3],[13,15.9],[34.7,38.7],[43.1,47.5]],"LLEGAMOS A ROSARIO"),
 c(8865,0,[[0,8]]),
 c(8866,0,[[0,8]]),
 c(8869,"R",[[2.4,7.0],[14,22.4],[37.3,48.9],[58.3,78.7]]),
 c(8873,2,[[2,9]],"SOMOS MÚSICA"),
 c(8871,"R",[[0,2.4],[17.9,26],[28.9,40.7]]),
 c(8874,0,[[0,3]]),
 c(8875,0,[[0,29.2],[43.7,56.8]]),
 c(8876,0,[[2.6,15.3],[17.8,28.7]]),
 c(8877,0,[[0.2,12.3],[59.2,72.6]]),
 c(8880,0,[[0,12.7]],"OPEN MIC ROSARIO"),
 c(8886,0,[[0,19.3]],"EL DÍA DESPUÉS"),
 c(8902,0,[[0,23.3]]),
]
def r(n,ss,to,T,cx=0.5): return {"name":"IMG_"+str(n),"ss":ss,"to":to,"T":T,"cx":cx}
reel=[r(8869,45.4,48.9,"R"),r(8867,2.2,5.3,0),r(8873,2,9,2),r(8871,0,2.4,"R"),r(8875,7.6,14.5,0),r(8876,2.6,13.4,0),
 r(8877,63.4,70.9,0),r(8880,0,8,0),r(8882,3,9,0),r(8886,0,13.7,0)]
s={"name":"vlog_rosario","transcripts":"/home/claude/work/tr_ros.json","nosubs":True,"long":long,"reel":reel}
json.dump(s,open('/home/claude/work/spec_rosario.json','w'),indent=1)
print(sum(b-a for x in long for a,b in x['keep']), sum(x['to']-x['ss'] for x in reel))
