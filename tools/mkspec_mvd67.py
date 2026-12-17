import json,subprocess,glob
def dur(n):
    f=glob.glob(f'/home/claude/raw/ch/{n}.*')[0]
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def c(n,T,keep,title=None):
    n='IMG_'+str(n); D=dur(n); d={"name":n,"dur":D,"T":T,"keep":[[a,min(b,D)] for a,b in keep]}
    if title: d["title"]=title
    return d
long=[
 c(9376,0,[[5.2,15.9]],"CHAU MONTEVIDEO"),
 c(9356,0,[[0,8]]),
 c(9357,0,[[0,9.9]]),
 c(9358,0,[[0,4.9]]),
 c(9360,0,[[0,8]]),
 c(9361,0,[[0,5.1],[19.9,24.0],[33.3,43.2],[59.9,70.6]],"ASADO EN FAMILIA"),
 c(9365,0,[[0.2,17.2]],"DÍA DE PLAYA"),
 c(9366,0,[[0,7.1]]),
 c(9369,0,[[0,5]]),
 c(9372,0,[[0,7.3],[13.6,17.7]],"LA ÚLTIMA DESPEDIDA"),
 c(9373,0,[[0.9,17.3]]),
 c(9374,0,[[0,6.4]]),
 c(9375,0,[[0,8.1],[16,18.2]]),
 c(9376,0,[[19.5,58.2],[71.4,80.2]],"RUMBO A BUENOS AIRES"),
 c(9382,0,[[0,14.1]]),
 c(9383,0,[[0,5.3]]),
 c(9381,2,[[0,12]]),
]
def r(n,ss,to,T=0,cx=0.5): return {"name":"IMG_"+str(n),"ss":ss,"to":to,"T":T,"cx":cx}
reel=[r(9352,0,21.5),r(9353,0,3),r(9355,1.5,7.7),r(9354,0,2.7),r(9352,21.8,30.4)]
s={"name":"vlog_mvd_d67","transcripts":"/home/claude/work/tr_mvd67.json","nosubs":True,"long":long,"reel":reel}
json.dump(s,open('/home/claude/work/spec_mvd_d67.json','w'),indent=1)
print(sum(b-a for x in long for a,b in x['keep']), sum(x['to']-x['ss'] for x in reel))
