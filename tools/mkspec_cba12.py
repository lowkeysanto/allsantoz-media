import json,subprocess,glob
def dur(n):
    f=glob.glob(f'/home/claude/raw/ch/{n}.*')[0]
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def c(n,T,keep,title=None):
    n='IMG_'+str(n); D=dur(n); d={"name":n,"dur":D,"T":T,"keep":[[a,min(b,D)] for a,b in keep]}
    if title: d["title"]=title
    return d
long=[
 c(8517,0,[[0.5,18.8],[25.8,39.5],[47.1,78.8]],"LLEGAMOS A CÓRDOBA"),
 c(8519,"R",[[19,31]]),
 c(8521,2,[[13.5,19.5]]),
 c(8522,0,[[0,18],[40.4,49]],"EN EL ESTUDIO"),
 c(8524,2,[[0.7,23.4]]),
 c(8537,2,[[0,17.4],[33.6,35.5]]),
 c(8538,2,[[0,17.5]]),
 c(8541,2,[[0.3,15.5]],"PATIO OLMOS"),
 c(8546,2,[[2,7]]),
 c(8547,0,[[0,15]],"NOCHE DE JUEGOS"),
 c(8549,0,[[0,6.9]]),
 c(8550,0,[[0,6.1]]),
 c(8551,0,[[0,9.1]]),
 c(8570,2,[[0,6.9]]),
 c(8580,2,[[0,10]]),
 c(8575,0,[[0,3.8]]),
 c(8576,0,[[0,9.5]]),
 c(8597,0,[[0,19.9]],"DÍA 2 EN CÓRDOBA"),
 c(8598,2,[[5.9,15.2],[21.1,29.8],[40.4,46.7]],"CAFETERÍA PINK"),
 c(8599,2,[[0,3.1],[12.7,16.5],[20.3,27.5],[31.2,34.5]]),
 c(8603,0,[[0,8],[40,47],[60.5,64]]),
 c(8610,0,[[1,16],[36,41.2]],"PODCAST EN CÓRDOBA"),
 c(8611,0,[[0.5,22.3],[33.8,38],[61.3,70.9]]),
 c(8616,2,[[0,10]]),
 c(8628,0,[[0,6.2]]),
 c(8631,0,[[0,12.4]]),
 c(8640,0,[[0.3,5.7]],"BOWLING"),
 c(8641,0,[[30.7,49.4]]),
 c(8647,2,[[1,13.4]]),
 c(8648,0,[[0,7.8]]),
 c(8649,0,[[0,9.3]]),
 c(8653,0,[[0,10]]),
 c(8661,0,[[0,6.5]]),
]
def r(n,ss,to,T,cx=0.5): return {"name":"IMG_"+str(n),"ss":ss,"to":to,"T":T,"cx":cx}
reel=[r(8517,16.2,18.8,0),r(8131,0,9.8,0),r(8517,57.5,62.4,0),r(8522,40.4,48.9,0),r(8524,12.2,17.3,2),
 r(8541,0.3,7,2),r(8547,2,6,0),r(8597,0,7,0),r(8598,5.9,9.9,2),r(8636,2.4,12.8,0),r(8636,27.2,31.8,0),
 r(8611,17,21.9,0),r(8641,42.7,49.4,0),r(8649,0,9.3,0)]
s={"name":"vlog_cba_d12","transcripts":"/home/claude/work/tr_cba.json","nosubs":True,"long":long,"reel":reel}
json.dump(s,open('/home/claude/work/spec_cba_d12.json','w'),indent=1)
print(sum(b-a for x in long for a,b in x['keep']), sum(x['to']-x['ss'] for x in reel))
