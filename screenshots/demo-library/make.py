# Builds the demo artwork in art/ (posters, backdrops, thumbs, logos, cast photos, library covers, avatar).
# The seven original posters/backdrops (*-poster.png) are kept as they are.
import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gen import *; from data import *
from PIL import Image, ImageDraw, ImageFilter
OLD=OUT
olds=["Echoes in Blue","Iron Valley","Midnight Express Line","Northern Lights","Paper Kingdoms","Summer of Stars","The Quiet Harbor"]
for t in olds:
    b=Image.open(f'{OLD}/{t}-backdrop.jpg').convert('RGBA').resize((960,540)); l=text_img(t,520,size=60); b.alpha_composite(l,(40,540-l.height-40)); b.convert('RGB').save(f'{OUT}/{t}-thumb.jpg',quality=88)
    logo(t).save(f'{OUT}/{t}-logo.png')
for i,(t,y,o,g,rt,oc,s) in enumerate(NEW_MOVIES):
    poster(t,s,i).save(f'{OUT}/{t}-poster.jpg',quality=88); backdrop(s,i).save(f'{OUT}/{t}-backdrop.jpg',quality=85)
    thumb(t,s,i).save(f'{OUT}/{t}-thumb.jpg',quality=88); logo(t).save(f'{OUT}/{t}-logo.png')
for i,(t,y,o,g,rt,oc,s,seasons,eps) in enumerate(SHOWS):
    k=100+i; poster(t,s,k).save(f'{OUT}/{t}-poster.jpg',quality=88); backdrop(s,k).save(f'{OUT}/{t}-backdrop.jpg',quality=85)
    thumb(t,s,k).save(f'{OUT}/{t}-thumb.jpg',quality=88); logo(t).save(f'{OUT}/{t}-logo.png')
    for si,n in enumerate(seasons):
        poster(f"{t} Season {si+1}",s,k+si*3+50).save(f'{OUT}/{t}-S{si+1}-poster.jpg',quality=88)
    for e in range(sum(seasons)):
        scene(960,540,s,k*100+e).save(f'{OUT}/{t}-E{e}.jpg',quality=85)
# people
pal=[(140,100,60),(70,50,120),(9,107,72),(120,60,140),(40,90,160),(170,90,50),(150,40,60),(60,120,120),(110,110,40),(80,80,140)]
for i,n in enumerate([p[0] for p in PEOPLE]+DIRECTORS):
    r=random.Random(i*7+3); w,h=400,600; c=pal[i%len(pal)]
    im=grad(w,h,tuple(min(255,x+60) for x in c),tuple(x//3 for x in c)); d=ImageDraw.Draw(im)
    skin=[(240,200,170),(200,150,110),(150,100,70),(110,75,55),(225,180,150)][r.randrange(5)]
    shirt=[(30,30,40),(220,220,225),(60,70,110),(110,40,40),(40,80,60)][r.randrange(5)]
    hair=[(30,20,15),(90,60,30),(200,160,90),(60,40,30),(20,20,20)][r.randrange(5)]
    d.ellipse([60,430,340,760],fill=shirt); d.rectangle([170,350,230,450],fill=skin)
    d.ellipse([120,180,280,380],fill=skin)
    if r.random()<.5: d.chord([110,160,290,330],180,360,fill=hair); 
    else: d.chord([105,160,295,340],160,380,fill=hair); d.rectangle([105,250,130,420],fill=hair); d.rectangle([270,250,295,420],fill=hair)
    im.filter(ImageFilter.GaussianBlur(1)).save(f'{OUT}/person-{i}.jpg',quality=88)
# avatar
im=grad(400,400,(30,170,120),(9,80,55)); d=ImageDraw.Draw(im); f=ImageFont.truetype(F,200); d.text((200,200),"A",font=f,anchor='mm',fill=(255,255,255)); im.save(f'{OUT}/avatar.png')
print('done')
# library covers: a collage of posters
def cover(names,out):
    W,H=960,540; im=Image.new('RGB',(W,H),(10,10,10))
    for k in range(14):
        n=names[k%len(names)]; p=f'{OUT}/{n}-poster.jpg'
        if not os.path.exists(p): p=f'{OLD}/{n}-poster.png'
        pi=Image.open(p).convert('RGB').resize((190,285)); row=k//7; col=k%7
        im.paste(pi,(col*140-40+row*70,row*270-60+(col%2)*40))
    im.save(f'{OUT}/{out}',quality=88)
cover(["Deep Field","Velvet Static","Northern Lights","Glass Horizon","Paper Kingdoms","Frostbound","Tidewater"],'library-movies.jpg')
cover([s[0] for s in SHOWS]+["The Cartographers","Neon District"],'library-shows.jpg')
