import json,subprocess,glob
def dur(n):
    f=glob.glob(f'/home/claude/raw/ch/{n}.*')[0]
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def c(n,T,keep,title=None):
    n='IMG_'+str(n); D=dur(n); d={"name":n,"dur":D,"T":T,"keep":[[a,min(b,D)] for a,b in keep]}
    if title: d["title"]=title
    return d
long=[
 c(8678,0,[[0,8]]),
 c(8680,2,[[1.6,18.2]],"DÍA DE LA FECHA EN CÓRDOBA"),
 c(8682,0,[[0.1,12.8],[35.3,61.2]]),
 c(8689,0,[[0,10]]),
 c(8691,0,[[0,11.9]]),
 c(8694,0,[[0,29.9],[35.2,37.3]],"LLEGAN LOS ARTISTAS"),
 c(8695,0,[[1.4,14.2]]),
 c(8696,0,[[0,8.1]]),
 c(8700,2,[[0,15.9],[51.7,84.9],[126.8,154.6],[204.4,227.7]]),
 c(8701,0,[[3,26.2],[137.2,148.2]]),
 c(8702,0,[[0,16],[55,65.5],[133.1,148.2]]),
 c(8704,0,[[20.4,33.2],[47.1,58.2]]),
 c(8707,0,[[1.5,15]],"OPEN MIC CÓRDOBA"),
 c(8699,0,[[0,12.4]]),
 c(8703,0,[[0,6]]),
 c(8710,0,[[0,15]]),
 c(8726,0,[[14.1,33.3]]),
 c(8716,0,[[0.4,14.6]],"DESPUÉS DEL SHOW"),
 c(8718,0,[[13.4,24.6]]),
 c(8731,0,[[2.3,12.4]]),
]
def r(n,ss,to,T,cx=0.5): return {"name":"IMG_"+str(n),"ss":ss,"to":to,"T":T,"cx":cx}
reel=[r(8682,43.8,51.7,0),r(8680,11.3,18.2,2),r(8694,0,5.9,0),r(8695,1.4,7.9,0),r(8700,126.7,138.2,2),
 r(8701,139,143.9,0),r(8707,4.5,10.6,0),r(8699,2,8,0),r(8710,3,9,0),r(8726,17.4,25.2,0),r(8731,2.3,12.4,0)]
s={"name":"vlog_cba_d3","transcripts":"/home/claude/work/tr_cba3.json","nosubs":True,"long":long,"reel":reel}
json.dump(s,open('/home/claude/work/spec_cba_d3.json','w'),indent=1)
print(sum(b-a for x in long for a,b in x['keep']), sum(x['to']-x['ss'] for x in reel))
