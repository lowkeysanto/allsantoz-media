import json,subprocess,glob
def dur(n):
    f=glob.glob(f'/home/claude/raw/ch/{n}.*')[0]
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def c(n,T,keep,title=None):
    n=n if not str(n).isdigit() else 'IMG_'+str(n); D=dur(n); d={"name":n,"dur":D,"T":T,"keep":[[a,min(b,D)] for a,b in keep]}
    if title: d["title"]=title
    return d
long=[
 c(8473,2,[[1.6,11.3],[29.1,36]],"DESPEDIDA DE CHILE"),
 c(8474,0,[[0.4,48.2],[53.9,83.7]]),
 c(8476,0,[[0,24]]),
 c(8494,2,[[0,21.6]],"PARADA TÉCNICA"),
 c(8496,0,[[4.3,12.1],[33,49.5],[57.6,66.8]]),
 c(8501,2,[[0,12]],"RUMBO A CÓRDOBA"),
 c(8502,0,[[0,7.4]]),
 c(8503,0,[[0,11.7]]),
 c(8505,2,[[0,8]]),
 c(8507,2,[[0,13.4]],"CRUZANDO LA CORDILLERA"),
 c(8508,2,[[0,15]]),
 c(8510,0,[[0,8.2]]),
 c(8515,0,[[0,8.8]]),
]
def r(n,ss,to,T,cx=0.5): return {"name":(n if not str(n).isdigit() else "IMG_"+str(n)),"ss":ss,"to":to,"T":T,"cx":cx}
reel=[r(8474,53.9,57.6,0),r(8473,1.6,5.7,2),r(8474,7.5,14.4,0),r("13AE7A83-3490-49B1-A526-64FF3C418733",0,5.6,0),r(8494,0,6,2),
 r(8496,57.6,62.3,0),r(8476,14.1,19,0),r(8507,0,5,2),r(8508,3,8,2),r(8510,0,8.2,0),r(8474,68.5,80.5,0)]
s={"name":"vlog_chile_desp","transcripts":"/home/claude/work/tr_od.json","nosubs":True,"long":long,"reel":reel}
json.dump(s,open('/home/claude/work/spec_chile_desp.json','w'),indent=1)
print(sum(b-a for x in long for a,b in x['keep']), sum(x['to']-x['ss'] for x in reel))
