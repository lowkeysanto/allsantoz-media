import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
bg,out,tag,l1,l2=sys.argv[1:6]
FB='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
FT='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
im=Image.open(bg).convert('RGB')
W,H=1280,720
r=max(W/im.width,H/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
x=(im.width-W)//2; y=(im.height-H)//2; im=im.crop((x,y,x+W,y+H))
im=ImageEnhance.Brightness(im).enhance(0.8)
# left gradient for legibility
g=Image.new('L',(W,H))
gd=ImageDraw.Draw(g)
for i in range(W): gd.line([(i,0),(i,H)],fill=int(150*max(0,1-i/(W*0.75))))
im=Image.composite(Image.new('RGB',(W,H),(10,20,35)),im,g)
d=ImageDraw.Draw(im)
def fit(t,maxw,size):
    while size>40:
        f=ImageFont.truetype(FB,size)
        if d.textlength(t,font=f)<=maxw: return f
        size-=4
    return ImageFont.truetype(FB,size)
ft=ImageFont.truetype(FT,30)
tw=d.textlength(tag,font=ft)
d.rounded_rectangle([46,176,46+tw+44,228],radius=26,fill='white')
d.text((68,181),tag,font=ft,fill=(20,40,70))
f1=fit(l1,1180,110); f2=fit(l2,1180,110)
for t,f,yy,col in [(l1,f1,300,'white'),(l2,f2,420,(120,190,255))]:
    d.text((60,yy),t,font=f,fill=col,stroke_width=8,stroke_fill=(15,30,55))
im.save(out,quality=92)
