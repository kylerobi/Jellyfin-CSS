# Draws simple, made-up artwork for the demo library.
import random, math, os, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'art'); os.makedirs(OUT,exist_ok=True)
def grad(w,h,top,bot):
    im=Image.new('RGB',(w,h)); d=ImageDraw.Draw(im)
    for y in range(h):
        t=y/(h-1); d.line([(0,y),(w,y)],fill=tuple(int(top[i]+(bot[i]-top[i])*t) for i in range(3)))
    return im
def scene(w,h,s,seed):
    r=random.Random(seed); im=grad(w,h,s['top'],s['bot']); d=ImageDraw.Draw(im,'RGBA')
    m=s['motif']
    if m in('stars','space','city','aurora','snow'):
        for _ in range(int(w*h/2500)): x,y=r.random()*w,r.random()*h*.7; a=r.randint(80,255); d.point((x,y),fill=(255,255,255,a))
    if m=='aurora':
        g=Image.new('RGBA',(w,h)); gd=ImageDraw.Draw(g)
        for i in range(5):
            y0=h*(.25+.06*i); pts=[(x,y0+math.sin(x/w*6+i)*h*.05) for x in range(0,w+20,20)]
            gd.line(pts,fill=(60,230,160,90),width=int(h*.05))
        im.paste(g.filter(ImageFilter.GaussianBlur(h*.03)),(0,0),g.filter(ImageFilter.GaussianBlur(h*.03)))
        d=ImageDraw.Draw(im,'RGBA')
    if m in('sun','sea','desert','harbor','canyon'):
        c=s.get('sun',(255,220,170)); R=min(w,h)*.08; cx,cy=w*s.get('sx',.6),h*s.get('sy',.38)
        d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=c+(255,))
    if m=='space':
        R=min(w,h)*.3; cx,cy=w*.7,h*.6
        d.ellipse([cx-R,cy-R,cx+R,cy+R],fill=s['planet']+(255,))
        d.ellipse([cx-R*1.6,cy-R*.2,cx+R*1.6,cy+R*.2],outline=(255,255,255,120),width=max(2,int(R*.04)))
        return im
    if m in('sea','harbor'):
        hz=h*.62; d.rectangle([0,hz,w,h],fill=s['water']+(255,))
        for i in range(30): y=hz+i*(h-hz)/30; d.line([(w*.45,y),(w*.75,y)],fill=(255,240,210,60),width=2)
        if m=='harbor':
            x=w*.2; d.rectangle([x,hz-h*.25,x+w*.04,hz],fill=(25,25,35,255)); d.polygon([(x-w*.01,hz-h*.25),(x+w*.05,hz-h*.25),(x+w*.02,hz-h*.3)],fill=(25,25,35,255))
            d.ellipse([x-w*.005,hz-h*.245,x+w*.045,hz-h*.215],fill=(255,230,150,255))
        return im
    if m=='desert':
        for i,c in enumerate([(200,120,70),(170,90,55),(130,65,45)]):
            y0=h*(.6+.12*i); pts=[(0,h)]+[(x,y0+math.sin(x/w*3+i*2)*h*.05) for x in range(0,w+20,20)]+[(w,h)]
            d.polygon(pts,fill=c+(255,))
        return im
    if m=='city':
        x=0
        while x<w:
            bw=r.randint(int(w*.05),int(w*.12)); bh=r.randint(int(h*.2),int(h*.55))
            d.rectangle([x,h-bh,x+bw,h],fill=s.get('bld',(20,18,35))+(255,))
            for wy in range(int(h-bh+6),h,9):
                for wx in range(x+4,x+bw-4,7):
                    if r.random()<.35: d.rectangle([wx,wy,wx+3,wy+4],fill=s.get('win',(255,210,120))+(230,))
            x+=bw+r.randint(0,6)
        return im
    if m=='forest':
        for layer,c in enumerate(s['trees']):
            base=h*(.55+.13*layer)
            for _ in range(int(w/25)):
                tx=r.random()*w; th=h*r.uniform(.15,.3)
                d.polygon([(tx,base-th),(tx-th*.25,base),(tx+th*.25,base)],fill=c+(255,))
            d.rectangle([0,base,w,h],fill=c+(255,))
        return im
    # mountains (default/snow/stars/aurora/canyon/sun)
    cols=s.get('mtn',[(40,40,60),(25,25,40)])
    for li,c in enumerate(cols):
        y0=h*(.55+.12*li); pts=[(0,h)]; x=0
        while x<=w: pts.append((x,y0-r.random()*h*.15)); x+=w/r.randint(4,8)
        pts+=[(w,y0),(w,h)]; d.polygon(pts,fill=c+(255,))
        if m=='snow':
            for p in pts[1:-2]:
                d.polygon([(p[0],p[1]),(p[0]-w*.03,p[1]+h*.04),(p[0]+w*.03,p[1]+h*.04)],fill=(235,240,250,255))
    return im
def text_img(title,width,color=(255,250,240),size=None):
    size=size or int(width/9); words=title.upper().split()
    while size>10 and max(ImageFont.truetype(F,size).getlength(w) for w in words)>width*.9: size-=2
    f=ImageFont.truetype(F,size); lines=[]; cur=''
    for wd in words:
        t=(cur+' '+wd).strip()
        if f.getlength(t)>width*.86 and cur: lines.append(cur); cur=wd
        else: cur=t
    lines.append(cur); lh=int(size*1.1)
    im=Image.new('RGBA',(width,lh*len(lines)+size//3)); d=ImageDraw.Draw(im)
    for i,l in enumerate(lines):
        d.text(((width-f.getlength(l))/2,i*lh),l,font=f,fill=color+(255,),stroke_width=max(2,size//14),stroke_fill=(0,0,0,170))
    return im
def poster(title,s,seed):
    im=scene(600,900,s,seed).convert('RGBA'); t=text_img(title,600)
    im.alpha_composite(t,(0,int(900*.72)-t.height//2)); return im.convert('RGB')
def backdrop(s,seed): return scene(1920,1080,s,seed+7)
def thumb(title,s,seed):
    im=scene(960,540,s,seed+3).convert('RGBA'); t=text_img(title,520,size=60); im.alpha_composite(t,(40,540-t.height-40)); return im.convert('RGB')
def logo(title):
    t=text_img(title,800,size=110); return t
