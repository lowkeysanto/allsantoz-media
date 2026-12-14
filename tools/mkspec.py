import json,subprocess,glob
def dur(n):
    f=glob.glob(f'/home/claude/raw/ch/{n}.*')[0]
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def c(n,T,keep,title=None):
    n='IMG_'+str(n); d={"name":n,"dur":dur(n),"T":T,"keep":keep}
    if title: d["title"]=title
    return d
long=[
 c(8074,0,[[3.5,12]],"PRIMERA NOCHE EN SANTIAGO"),
 c(8075,0,[[0.8,4.4]]), c(8077,2,[[2.3,11.6]]), c(8081,2,[[0,5]]), c(8082,2,[[8.7,27.4]]),
 c(8087,0,[[3,8.6]]), c(8091,0,[[4.1,12.4]]), c(8094,0,[[0,14.4]]), c(8092,2,[[30.5,51]]), c(8095,2,[[24.3,42.1]]),
 c(8084,2,[[2.2,18.6],[27.9,30.4],[34.9,43]],"AFTER SHOW"),
 c(8103,2,[[55.3,71.3],[115.5,118.7]]), c(8104,0,[[15.3,35.5],[41.2,59.7]]), c(8112,0,[[33,40.6]]), c(8114,0,[[0,5.5]]),
 c(8117,2,[[0.8,9.2]],"DÍA 1 · SANTIAGO DE CHILE"),
 c(8118,0,[[6.5,19]]), c(8120,2,[[0,5]]), c(8121,2,[[0.6,7.5],[16.4,21.6]]), c(8124,"R",[[2.3,7.8]]), c(8127,"R",[[6,20.7]]),
 c(8130,0,[[2.2,8.8],[25.7,39],[40.9,46.1],[71.1,78.4]]),
 c(8134,1,[[0.7,13]],"PASEO POR SANTIAGO"),
 c(8135,"R",[[0,6.4]]), c(8146,2,[[0,5]]), c(8149,2,[[0.2,11.5],[36,59.1]]), c(8152,2,[[0,4.5]]), c(8153,2,[[0,15.2],[23.5,25]]),
 c(8154,2,[[0,12.1],[37.4,47.2],[61.5,63.7]]),
 c(8192,0,[[0.5,15]],"FREESTYLE EN PARQUE BUSTAMANTE"),
 c(8193,0,[[0,9]]), c(8199,2,[[0,4]]), c(8201,2,[[1.6,26]]), c(8202,2,[[0,6]]), c(8204,0,[[0,22],[22.8,36.3]]),
 c(8203,2,[[0,4]]), c(8207,2,[[0,14.4]]), c(8210,2,[[0,5.5]]),
 c(8217,0,[[0,6.6]],"CUMPLE EN EL ESTUDIO"),
]
for x in long: x['keep']=[[a,min(b,x['dur'])] for a,b in x['keep']]
json.dump({},open('/home/claude/work/empty_tr.json','w'))
s={"name":"vlog_chile_d1","transcripts":"/home/claude/work/empty_tr.json","nosubs":True,"long":long}
json.dump(s,open('/home/claude/work/spec_chile_d1.json','w'),indent=1)
print(sum(b-a for x in long for a,b in x['keep']))
