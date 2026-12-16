import json,subprocess,glob
def dur(n):
    f=glob.glob(f'/home/claude/raw/ch/{n}.*')[0]
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def c(n,T,keep,title=None):
    n='IMG_'+str(n); D=dur(n); d={"name":n,"dur":D,"T":T,"keep":[[a,min(b,D)] for a,b in keep]}
    if title: d["title"]=title
    return d
long=[
 c(8735,2,[[1.3,4.7],[30.9,44.6]],"ÚLTIMOS DÍAS EN CÓRDOBA"),
 c(8737,0,[[0,9]]),
 c(8738,2,[[0.3,13.4]]),
 c(8739,0,[[0,8.5]]),
 c(8760,0,[[0.7,10.9]]),
 c(8762,0,[[0,20.4]]),
 c(8764,2,[[0,8]]),
 c(8765,0,[[0,13.4]]),
 c(8768,2,[[8,14.4]]),
 c(8769,0,[[0,19.9]]),
 c(8770,0,[[0,11.5]]),
 c(8782,0,[[2.3,26.4]]),
 c(8786,0,[[0,15]]),
 c(8793,0,[[0,16.9]],"LA ÚLTIMA NOCHE"),
 c(8794,0,[[0,8]]),
 c(8797,0,[[0,10]]),
 c(8802,0,[[1.1,27.3],[50,72.7],[129.3,137.1],[256,262.5]]),
 c(8819,0,[[0.4,8.7],[19.5,36.9]]),
 c(8825,0,[[0,17.2]]),
]
def r(n,ss,to,T,cx=0.5): return {"name":"IMG_"+str(n),"ss":ss,"to":to,"T":T,"cx":cx}
reel=[r(8782,5.4,11.4,0),r(8738,0.3,8.1,2),r(8735,39.6,44.6,2),r(8760,0.7,6.2,0),r(8764,3.9,8,2),r(8768,8,14.4,2),
 r(8793,0,6,0),r(8802,17.1,27.3,0),r(8817,0.8,2.7,0),r(8819,19.5,36.9,0)]
s={"name":"vlog_cba_d47","transcripts":"/home/claude/work/tr_cba47.json","nosubs":True,"long":long,"reel":reel}
json.dump(s,open('/home/claude/work/spec_cba_d47.json','w'),indent=1)
print(sum(b-a for x in long for a,b in x['keep']), sum(x['to']-x['ss'] for x in reel))
