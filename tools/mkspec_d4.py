import json,subprocess,glob
def dur(n):
    f=glob.glob(f'/home/claude/raw/ch/{n}.*')[0]
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def c(n,T,keep,title=None):
    n='IMG_'+str(n); D=dur(n); d={"name":n,"dur":D,"T":T,"keep":[[a,min(b,D)] for a,b in keep]}
    if title: d["title"]=title
    return d
long=[
 c(8308,2,[[4,12.3],[39.1,49.7]],"EL DÍA DESPUÉS DE LA FECHA"),
 c(8309,2,[[11.6,18.8],[54,58.2],[60.3,63.5]]),
 c(8317,2,[[0.2,5.9],[16.8,21.3]]),
 c(8320,2,[[0,6]]),
 c(8326,0,[[18.7,24.1],[57,84.4]],"PROJAZZ · EL PROCESO DEL ARTISTA"),
 c(8330,0,[[0,10]]),
 c(8331,0,[[0,15]]),
 c(8333,0,[[2.4,21.2]]),
 c(8339,0,[[0,6]]),
 c(8343,2,[[1.2,9.8],[14.4,22.5]],"NUEVO DÍA"),
 c(8338,2,[[0,6]]),
 c(8350,0,[[0,10.9],[17.2,36.9]],"BUSCANDO ARTISTAS EN PROVIDENCIA"),
 c(8351,0,[[0,5.4]]),
 c(8352,0,[[0,3.7]]),
 c(8354,"R",[[0.5,17]]),
 c(8358,2,[[2.8,7.5],[14.1,15.7]]),
 c(8366,2,[[3,5.6]]),
 c(8367,0,[[0,41.6]]),
 c(8400,0,[[0,21.3]],"EL TELEFÉRICO"),
 c(8401,2,[[0.5,7]]),
 c(8402,2,[[18.5,20.8]]),
 c(8409,0,[[18.4,33.9]]),
 c(8410,0,[[0,10]]),
 c(8411,2,[[1,15.2]]),
 c(8412,2,[[0.7,12.5]]),
 c(8418,2,[[0.6,7.1]]),
 c(8420,0,[[0,12.1],[32.4,43.3],[53.8,56.9]]),
 c(8422,0,[[0,8.6]]),
 c(8423,0,[[0,6]]),
 c(8426,0,[[0,25]]),
 c(8427,2,[[0,8]]),
 c(8438,2,[[0.3,10.4]]),
 c(8415,2,[[74.3,81.3]]),
 c(8461,2,[[20.2,32.3]],"ÚLTIMA NOCHE EN SANTIAGO"),
 c(8463,0,[[0.4,23.9]]),
]
def r(n,ss,to,T,cx=0.5): return {"name":"IMG_"+str(n),"ss":ss,"to":to,"T":T,"cx":cx}
reel=[r(8400,16,21.3,0),r(8407,6.8,18.9,0),r(8343,14.4,22.5,2),r(8326,57,65.7,0),r(8333,18.7,21.2,0),
 r(8350,17.2,23.6,0),r(8367,0,3.4,0),r(8358,14.1,15.7,2),r(8409,20.3,28.9,0),r(8420,53.8,56.9,0),
 r(8454,21.1,26.6,0),r(8415,74.3,81.3,2),r(8463,17.6,23.9,0)]
s={"name":"vlog_chile_d4","transcripts":"/home/claude/work/tr_d4.json","nosubs":True,"long":long,"reel":reel}
json.dump(s,open('/home/claude/work/spec_chile_d4.json','w'),indent=1)
print(sum(b-a for x in long for a,b in x['keep']), sum(x['to']-x['ss'] for x in reel))
