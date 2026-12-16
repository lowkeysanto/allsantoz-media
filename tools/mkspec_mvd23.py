import json,subprocess,glob
def dur(n):
    f=glob.glob(f'/home/claude/raw/ch/{n}.*')[0]
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def c(n,T,keep,title=None):
    n='IMG_'+str(n); D=dur(n); d={"name":n,"dur":D,"T":T,"keep":[[a,min(b,D)] for a,b in keep]}
    if title: d["title"]=title
    return d
long=[
 c(9192,2,[[0.7,6],[15.7,24.2]],"RUMBO A MONTEVIDEO"),
 c(9193,0,[[0,10]]),
 c(9196,0,[[0,10]]),
 c(9195,0,[[0,9]]),
 c(9199,"R",[[1.5,8.2],[47,56.2]]),
 c(9204,0,[[4,10]]),
 c(9207,0,[[0,8]]),
 c(9208,0,[[3.7,9.2],[11.1,12.3],[16.6,24.6]],"PRIMER DÍA EN MONTEVIDEO"),
 c(9209,0,[[0,6.4]]),
 c(9211,1,[[6,27.7]]),
 c(9217,0,[[5,24]]),
 c(9221,0,[[26,31.6]]),
 c(9224,0,[[0,17]],"PICNIC EN EL PRADO"),
 c(9225,0,[[0,4.3]]),
 c(9226,0,[[4.5,18.9],[24.3,31.8]]),
 c(9239,0,[[0.6,30.1],[60.1,63.8],[137.1,154.1]],"EN EL ESTUDIO"),
 c(9241,0,[[0,20]]),
 c(9249,0,[[0.5,9.2],[23.7,35.7],[37,40.6]],"LA RAMBLA"),
 c(9250,0,[[0,16]]),
 c(9251,0,[[5.8,17.2],[50,62]]),
 c(9253,0,[[0,6.7]]),
 c(9257,0,[[21.6,34.5],[38,46.7],[57.5,60.7]]),
 c(9258,0,[[0,6.5]]),
 c(9261,2,[[1.5,4.4],[11.3,16.3],[38.2,47.7],[60.4,68.5],[78.3,79.7],[93,95.4]],"FERIA DE EMPRENDEDORES"),
]
def r(n,ss,to,T,cx=0.5): return {"name":"IMG_"+str(n),"ss":ss,"to":to,"T":T,"cx":cx}
reel=[r(9254,0,7.7,0),r(9192,15.7,24.2,2),r(9199,5.1,8.2,"R"),r(9208,3.7,9.2,0),r(9211,13,20.6,1),r(9224,0,6,0),
 r(9234,0,5,0),r(9239,11.5,21.2,0),r(9253,0,6.7,0),r(9255,0,7.1,0),r(9257,21.6,27,0),r(9261,1.5,4.4,2),r(9264,10,15,0)]
s={"name":"vlog_mvd_d23","transcripts":"/home/claude/work/tr_mvd23.json","nosubs":True,"long":long,"reel":reel}
json.dump(s,open('/home/claude/work/spec_mvd_d23.json','w'),indent=1)
print(sum(b-a for x in long for a,b in x['keep']), sum(x['to']-x['ss'] for x in reel))
