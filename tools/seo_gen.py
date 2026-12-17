import json,sys
def gen(key,spec,ch,intro,hashtags,title,tags,reel,short):
    s=json.load(open(spec)); t=0;seen=set();out=[]
    for c in s['long']:
        if c['name'] in ch and c['name'] not in seen: out.append(f"{int(t//60)}:{int(t%60):02d} {ch[c['name']]}"); seen.add(c['name'])
        t+=sum(b-a for a,b in c['keep'])
    if out: out[0]="0:00 "+out[0].split(" ",1)[1]
    chap="\n".join(out)
    desc=f"""{intro}

📍 Capítulos
{chap}

🎤 ALL SANTOZ TOUR 2026: una gira de Open Mics por Argentina, Chile y Uruguay con artistas independientes.
📲 Instagram: @all.santoz
🔔 Suscribite y activá la campanita para no perderte ningún día de la gira.

{hashtags}"""
    open(f'desc_{key}.txt','w').write(desc)
    json.dump({"title":title,"desc":desc,"tags":tags,"reel":reel,"short_title":short},open(f'seo_{key}.json','w'),ensure_ascii=False,indent=1)
    print(key, round(t/60,1)); print(chap)
gen('cba_d3','spec_cba_d3.json',{"IMG_8680":"Día de la fecha en Córdoba","IMG_8682":"La cuarta fecha","IMG_8694":"Llegan los artistas","IMG_8700":"Charlas con los artistas","IMG_8707":"Open Mic Córdoba","IMG_8726":"Un consejo para artistas","IMG_8716":"Después del show"},
 "La cuarta fecha del ALL SANTOZ TOUR en Córdoba: preparación, los artistas que llegaron a Club 990, charlas sobre el camino del artista, el Open Mic y la noche después del show.",
 "#AllSantozTour #Cordoba #OpenMic #ArtistasIndependientes #Vlog #GiraMusical #Argentina",
 "Open Mic en Córdoba: la cuarta fecha del tour 🎤 | ALL SANTOZ TOUR",["All Santoz","All Santoz Tour","Lowkey Santo","Córdoba","Open Mic Córdoba","artistas de Córdoba","Club 990","vlog de gira"],
 "Fecha 4 en Córdoba 🎤 los artistas, las charlas y el Open Mic del ALL SANTOZ TOUR #AllSantozTour #OpenMic #Cordoba","Open Mic en Córdoba 🎤 | ALL SANTOZ TOUR #Shorts")
gen('cba_d47','spec_cba_d47.json',{"IMG_8735":"Últimos días en Córdoba","IMG_8760":"Ronda de risas","IMG_8764":"De compras","IMG_8782":"La última noche se acerca","IMG_8793":"La última noche","IMG_8802":"El local de zapas","IMG_8819":"Chau Córdoba"},
 "Los últimos días del ALL SANTOZ TOUR en Córdoba: paseo por Nueva Córdoba, risas con el equipo, la última noche y una visita a un local de zapatillas antes de seguir viaje a Rosario.",
 "#AllSantozTour #Cordoba #Vlog #GiraMusical #Argentina",
 "Últimos días en Córdoba antes de Rosario | ALL SANTOZ TOUR",["All Santoz","All Santoz Tour","Lowkey Santo","Córdoba","Nueva Córdoba","vlog Córdoba","vlog de gira"],
 "Últimos días en Córdoba 🌙 paseo, risas y la última noche antes de Rosario #AllSantozTour #Cordoba","Últimos días en Córdoba | ALL SANTOZ TOUR #Shorts")
gen('yendo_rosario','spec_yendo_rosario.json',{"IMG_8827":"Rumbo a Rosario","IMG_8836":"Se nos quedó el auto","IMG_8838":"Llega la grúa","IMG_8860":"Varados en Río Segundo","IMG_8862":"Llegamos a Rosario"},
 "Salimos de Córdoba rumbo a Rosario y se nos quedó el auto en la ruta: grúa, un micro que nos dejó varados en Río Segundo, vuelta a la terminal y, por fin, llegada a Rosario a las 5 de la mañana.",
 "#AllSantozTour #Rosario #Cordoba #RoadTrip #Vlog #GiraMusical",
 "Se nos rompió el auto camino a Rosario 🚗 | ALL SANTOZ TOUR",["All Santoz","All Santoz Tour","Lowkey Santo","Córdoba a Rosario","road trip","auto roto","vlog de gira"],
 "Se nos rompió el auto camino a Rosario 🚗 grúa, micro varado y llegada a las 5 AM #AllSantozTour #Rosario","Se nos rompió el auto 🚗 | ALL SANTOZ TOUR #Shorts")
gen('rosario','spec_rosario.json',{"IMG_8867":"Llegamos a Rosario","IMG_8873":"Somos Música","IMG_8875":"Los artistas de Rosario","IMG_8880":"Open Mic Rosario","IMG_8886":"El día después"},
 "La quinta fecha del ALL SANTOZ TOUR en Rosario: llegamos a las 5 de la mañana, armamos todo en Somos Música, conocimos a los artistas y se hizo el Open Mic. Al otro día, paseo por Rosario mientras arreglaban el auto.",
 "#AllSantozTour #Rosario #OpenMic #ArtistasIndependientes #Vlog #GiraMusical #Argentina",
 "Open Mic en Rosario: la quinta fecha 🎤 | ALL SANTOZ TOUR",["All Santoz","All Santoz Tour","Lowkey Santo","Rosario","Open Mic Rosario","Somos Música","artistas de Rosario","vlog de gira"],
 "Fecha 5 en Rosario 🎤 llegamos a las 5 AM y se hizo el Open Mic en Somos Música #AllSantozTour #OpenMic #Rosario","Open Mic en Rosario 🎤 | ALL SANTOZ TOUR #Shorts")
gen('mvd_d23','spec_mvd_d23.json',{"IMG_9192":"Rumbo a Montevideo","IMG_9199":"Tercer país","IMG_9208":"Primer día en Montevideo","IMG_9211":"La Favorita","IMG_9224":"Picnic en el Prado","IMG_9239":"Visita al estudio","IMG_9249":"La rambla","IMG_9257":"Parque Rodó","IMG_9261":"Feria de emprendedores"},
 "Cruzamos a Uruguay: el tercer país del ALL SANTOZ TOUR. Primer día en Montevideo con comida de La Favorita, picnic en el Prado, visita a un estudio, atardecer en la rambla y una feria de emprendedores buscando artistas.",
 "#AllSantozTour #Montevideo #Uruguay #Vlog #GiraMusical #ArtistasIndependientes",
 "Llegamos a Montevideo: el tercer país del tour 🇺🇾 | ALL SANTOZ TOUR",["All Santoz","All Santoz Tour","Lowkey Santo","Montevideo","Uruguay","Rambla de Montevideo","Parque Rodó","vlog de gira"],
 "Tercer país del tour 🇺🇾 primer día en Montevideo: rambla, atardecer y búsqueda de artistas #AllSantozTour #Montevideo #Uruguay","Llegamos a Montevideo 🇺🇾 | ALL SANTOZ TOUR #Shorts")
gen('mvd_d45','spec_mvd_d45.json',{"IMG_9289":"La mansión","IMG_9295":"Stream en Montevideo","IMG_9305":"La sexta fecha","IMG_9308":"Misiones secundarias","IMG_9337":"Llegan los artistas","IMG_9348":"Antes del Open Mic"},
 "La sexta fecha del ALL SANTOZ TOUR en Montevideo: stream en La Mansión, misiones secundarias antes del show (comida de Burger Time para artistas y jurado, planillas y la costa de Punta Carrasco) y los artistas uruguayos que llegaron al Open Mic.",
 "#AllSantozTour #Montevideo #Uruguay #OpenMic #ArtistasIndependientes #Vlog #GiraMusical",
 "La sexta fecha en Montevideo 🇺🇾🎤 | ALL SANTOZ TOUR",["All Santoz","All Santoz Tour","Lowkey Santo","Montevideo","Open Mic Montevideo","artistas uruguayos","Uruguay","vlog de gira"],
 "Misiones secundarias del día de la fecha en Montevideo 🇺🇾 comida para los artistas y el jurado antes del Open Mic #AllSantozTour #Montevideo #Uruguay","Misiones secundarias en Montevideo 🇺🇾 | ALL SANTOZ TOUR #Shorts")
gen('mvd_d67','spec_mvd_d67.json',{"IMG_9376":"Chau Montevideo","IMG_9361":"Asado en familia","IMG_9365":"Día de playa","IMG_9372":"La última despedida"},
 "Los últimos días del ALL SANTOZ TOUR en Uruguay: festejo después de la fecha, asado en familia, un día de playa en Montevideo, la despedida de los amigos uruguayos y la vuelta a Buenos Aires para el cierre de la gira.",
 "#AllSantozTour #Montevideo #Uruguay #BuenosAires #Vlog #GiraMusical",
 "Chau Montevideo: la despedida de Uruguay 🇺🇾 | ALL SANTOZ TOUR",["All Santoz","All Santoz Tour","Lowkey Santo","Montevideo","Uruguay","playa Montevideo","Buenos Aires","vlog de gira"],
 "Chau Montevideo 🇺🇾 la fecha fue increíble, gracias a todos por ser parte. Nos vemos en Buenos Aires 🎤 #AllSantozTour #Montevideo #Uruguay","Chau Montevideo 🇺🇾 | ALL SANTOZ TOUR #Shorts")
