import json,subprocess,glob
def dur(n):
    f=glob.glob(f'/home/claude/raw/ch/{n}.*')[0]
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def c(n,T,keep,title=None):
    n='IMG_'+str(n); d={"name":n,"dur":dur(n),"T":T,"keep":[[a,min(b,dur(n))] for a,b in keep]}
    if title: d["title"]=title
    return d
long=[
 c(8221,2,[[2.3,24.6]],"DÍA 2 · LA FECHA EN SANTIAGO"),
 c(8220,2,[[12,24.8],[31,36.8]]),
 c(8222,0,[[0,6]]),
 c(8221,2,[[88.8,94.1],[146,153.5],[220.3,227.3]]),
 c(8225,2,[[10,21.5]]),
 c(8227,0,[[0,12.5]],"JUAN Y MEDIO"),
 c(8228,0,[[0,18.6]]),
 c(8242,2,[[41.7,81.2]]),
 c(8247,0,[[0,4]]),
 c(8248,2,[[0,8.6]],"VISITA AL ESTUDIO"),
 c(8249,0,[[54,99.9],[114.5,121.7],[156.8,172.5]]),
 c(8250,"R",[[5,12]]),
 c(8252,0,[[0,12]]),
 c(8253,0,[[5,20]]),
 c(8256,0,[[0,10]]),
 c(8257,0,[[0,13.7]]),
 c(8258,2,[[2.3,20.5],[29.9,31.9]]),
 c(8260,0,[[0,12.9]]),
 c(8263,2,[[13.9,17.8]],"LLEGÓ EL DÍA DE LA FECHA"),
 c(8267,2,[[1,18.5]]),
 c(8269,0,[[0,8]]),
 c(8270,0,[[0,5.2]]),
 c(8271,0,[[28.5,49.7]]),
 c(8272,2,[[19.8,36.9]]),
 c(8282,2,[[0.4,9.6]]),
 c(8283,0,[[0,8.5]]),
 c(8293,0,[[0.3,36.9]],"OPEN MIC SANTIAGO"),
 c(8297,2,[[0.3,9.2],[75.7,79.3]]),
 c(8298,2,[[5,25]]),
 c(8304,2,[[0,15]]),
 c(8302,0,[[0,25.8]]),
 c(8305,0,[[0,8]]),
]
def r(n,ss,to,T,cx=0.5): return {"name":"IMG_"+str(n),"ss":ss,"to":to,"T":T,"cx":cx}
reel=[r(8267,1.0,5.8,2),r(8221,6.3,14.8,2),r(8231,3.4,5.1,0),r(8230,0,3,0),r(8242,67.6,73.6,2),
 r(8258,2.3,9.5,2),r(8253,8,12,0),r(8263,13.9,17.8,2),r(8271,43.1,49.7,0),r(8282,1.6,6.6,2),
 r(8293,26.1,36.9,0),r(8297,75.7,79.3,2),r(8289,5,11,0),r(8300,5,11,0),r(8302,19.3,25.8,0)]
s={"name":"vlog_chile_d2","transcripts":"/home/claude/work/tr_d2.json","nosubs":True,"long":long,"reel":reel}
json.dump(s,open('/home/claude/work/spec_chile_d2.json','w'),indent=1)
print(sum(b-a for x in long for a,b in x['keep']), sum(x['to']-x['ss'] for x in reel))
