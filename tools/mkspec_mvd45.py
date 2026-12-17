import json,subprocess,glob
def dur(n):
    f=glob.glob(f'/home/claude/raw/ch/{n}.*')[0]
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def c(n,T,keep,title=None):
    n='IMG_'+str(n); D=dur(n); d={"name":n,"dur":D,"T":T,"keep":[[a,min(b,D)] for a,b in keep]}
    if title: d["title"]=title
    return d
long=[
 c(9289,1,[[0,24.7]],"LA MANSIÓN"),
 c(9288,2,[[2,9]]),
 c(9290,0,[[17.0,27.6]]),
 c(9292,0,[[0,5.4]]),
 c(9295,0,[[0,16.4],[17.6,22.7],[24.9,28.5]],"STREAM EN MONTEVIDEO"),
 c(9297,0,[[0,5]]),
 c(9302,0,[[0,14]]),
 c(9303,1,[[0,8.2]]),
 c(9305,0,[[0,9]],"LA SEXTA FECHA"),
 c(9306,0,[[0,12.5]]),
 c(9307,0,[[3.4,18.2]]),
 c(9308,0,[[1.4,24.1]],"MISIONES SECUNDARIAS"),
 c(9330,0,[[0,4.9]]),
 c(9336,0,[[0,6.3]]),
 c(9337,0,[[0,11.1]],"LLEGAN LOS ARTISTAS"),
 c(9338,0,[[0,6]]),
 c(9344,0,[[0,9.9],[18.7,25.1],[41.5,53.5],[54.6,91.0]]),
 c(9346,0,[[0,7.4],[7.6,16.8],[26.5,34.9]]),
 c(9347,0,[[0,5.8],[7.2,12.8],[13.0,15.6],[17.7,33.1]]),
 c(9348,0,[[2.5,25.1],[94.6,125.9],[158.2,163.0]],"ANTES DEL OPEN MIC"),
 c(9349,0,[[0,3.9],[9.6,23.4],[25.2,29.0]]),
]
def r(n,ss,to,T=0,cx=0.5): return {"name":"IMG_"+str(n),"ss":ss,"to":to,"T":T,"cx":cx}
reel=[r(9334,0,9.8),r(9309,0,4),r(9312,0,3),r(9318,2,6),r(9311,0,4),r(9320,0,4),r(9329,6.5,16),
      r(9331,0.4,12.2),r(9331,25.8,38.2),r(9333,0,9.0),r(9335,0,11.2),r(9327,0,3)]
s={"name":"vlog_mvd_d45","transcripts":"/home/claude/work/tr_mvd45all.json","nosubs":True,"long":long,"reel":reel}
json.dump(s,open('/home/claude/work/spec_mvd_d45.json','w'),indent=1)
print(sum(b-a for x in long for a,b in x['keep']), sum(x['to']-x['ss'] for x in reel))
