from pathlib import Path
import json, math, random, os
from PIL import Image, ImageDraw, ImageFont, ImageColor

ROOT=Path(__file__).resolve().parents[1]
config=json.loads((ROOT/'config/profile.json').read_text(encoding='utf-8-sig'))
data=json.loads((ROOT/'assets/data/attention.json').read_text(encoding='utf-8'))
ASSETS=ROOT/'assets'
W,H=1100,620
BG=ImageColor.getrgb(config['palette']['background']); CY=ImageColor.getrgb(config['palette']['cyan']); VI=ImageColor.getrgb(config['palette']['violet']); WHITE=ImageColor.getrgb(config['palette']['white']); MUT=ImageColor.getrgb(config['palette']['muted'])
def font(size, bold=False, mono=False):
    names=([r'C:\Windows\Fonts\consolab.ttf' if bold else r'C:\Windows\Fonts\consola.ttf'] if mono else
           [r'C:\Windows\Fonts\arialbd.ttf' if bold else r'C:\Windows\Fonts\arial.ttf'])
    names += ['/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf' if mono else
              ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')]
    for name in names:
        if os.path.exists(name): return ImageFont.truetype(name,size)
    return ImageFont.load_default()
F={n:font(n) for n in (12,14,16,18,20,24,28,34)}
FB={n:font(n,True) for n in (14,16,18,24,28,38,46)}
FM={n:font(n,mono=True) for n in (11,12,13,14,16)}
def mix(a,b,t): return tuple(int(x*(1-t)+y*t) for x,y in zip(a,b))
def base():
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    for x in range(25,W,44): d.line((x,0,x,H),fill=(15,24,41),width=1)
    for y in range(0,H,44): d.line((0,y,W,y),fill=(15,24,41),width=1)
    d.rounded_rectangle((16,16,W-16,H-16),radius=24,outline=(42,59,82),width=1)
    d.line((38,68,W-38,68),fill=(36,53,74),width=1)
    d.text((42,38),'BEYOND THE TOKEN',font=FM[13],fill=CY,anchor='lm')
    d.ellipse((W-235,34,W-229,40),fill=VI)
    d.text((W-218,38),'A VISUAL STUDY',font=FM[12],fill=MUT,anchor='lm')
    d.line((38,H-52,W-38,H-52),fill=(36,53,74))
    d.text((42,H-30),'CAUSAL DECODER  /  SYNTHETIC DATA',font=FM[11],fill=MUT,anchor='lm')
    d.text((W-42,H-30),f"{config['name'].upper()}  /  NLP",font=FM[11],fill=MUT,anchor='rm')
    return im,d
def card(d,box,stroke=(49,70,98),fill=(17,27,45),r=13):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=stroke,width=1)
def title(d,number,label,sub):
    d.text((45,95),number,font=FM[13],fill=CY)
    d.text((45,120),label,font=FB[28],fill=WHITE)
    d.text((45,157),sub,font=F[16],fill=MUT)
def pill(d,x,y,text,active=False,w=180):
    card(d,(x,y,x+w,y+50),CY if active else (54,75,104),(23,47,68) if active else (17,27,45),10)
    d.text((x+w/2,y+25),text,font=F[20],fill=WHITE,anchor='mm')
def curve(points,steps=45):
    a,b,c,d=points; result=[]
    for i in range(steps+1):
        t=i/steps; u=1-t
        result.append((u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t**3*d[0],
                       u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t**3*d[1]))
    return result
def scene(t):
    im,d=base()
    if t<5:
        title(d,'01  /  INPUT','From language to vectors','A toy sequence enters a causal decoder.')
        d.text((550,238),'attention is all you need',font=FB[28],fill=WHITE,anchor='mm')
        d.text((550,274),'TOKENIZATION  /  ILLUSTRATIVE SPLIT',font=FM[12],fill=MUT,anchor='mm')
        for i,token in enumerate(data['tokens']):
            x=50+i*205
            pill(d,x,310,token,True,180)
            if t>2.3:
                d.line((x+90,365,x+90,402),fill=(61,95,122),width=2)
                dot_y=365+int(37*((t*.75+i*.21)%1))
                d.ellipse((x+87,dot_y-3,x+93,dot_y+3),fill=CY)
                for j in range(8):
                    h=14+int(20*(.5+.5*math.sin(i*2+j*1.8)))
                    d.rounded_rectangle((x+12+j*20,452-h,x+26+j*20,452),radius=3,fill=mix(VI,CY,(j+i)%8/8))
        if t>3.3:
            for i,label in enumerate(('Q','K','V')):
                x=453+i*68
                card(d,(x,475,x+52,515),(76,110,142),(20,37,57),8)
                d.text((x+26,495),label,font=FB[16],fill=CY if i==0 else VI,anchor='mm')
        else:
            d.text((550,505),'EMBEDDINGS  /  VECTOR REPRESENTATIONS' if t>2.3 else 'WORDS  →  TOKEN CHIPS',font=FM[13],fill=CY,anchor='mm')
    elif t<11:
        title(d,'02  /  SELF-ATTENTION','Every token looks backward','Edge intensity and the heatmap share one causal attention matrix.')
        tokens=data['tokens']; A=data['attention']; active=min(4,int((t-5)/1.2))
        left,right=218,620; y0=230; dy=60
        d.text((138,202),'QUERIES',font=FM[12],fill=MUT,anchor='mm');d.text((700,202),'KEYS',font=FM[12],fill=MUT,anchor='mm')
        d.text((908,202),'ATTENTION',font=FM[12],fill=MUT,anchor='mm')
        for i in range(len(tokens)):
            for j in range(i+1):
                weight=A[i][j]; y=y0+i*dy; yy=y0+j*dy
                pts=curve([(left,y),(365,y),(475,yy),(right,yy)])
                strength=(.22+weight*.64) if i==active else (.10+weight*.26)
                col=mix(BG,CY if i==active else VI,strength)
                if i==active:
                    d.line(pts,fill=mix(BG,CY,.08+weight*.08),width=max(3,int(11+weight*11)))
                    d.line(pts,fill=mix(BG,CY,.17+weight*.12),width=max(2,int(5+weight*7)))
                d.line(pts,fill=col,width=max(1,int(1+weight*5)))
                if i==active:
                    pos=((t-5)*.75+j*.27)%1
                    p=pts[int(pos*(len(pts)-1))]
                    d.ellipse((p[0]-9,p[1]-9,p[0]+9,p[1]+9),fill=mix(BG,CY,.18))
                    d.ellipse((p[0]-5,p[1]-5,p[0]+5,p[1]+5),fill=CY)
                    d.ellipse((p[0]-2,p[1]-2,p[0]+2,p[1]+2),fill=WHITE)
        for i,token in enumerate(tokens):
            pill(d,49,y0+i*dy-22,token,i==active,169)
            pill(d,620,y0+i*dy-22,token,False,160)
        x0,hy,cell=808,210,39
        for i in range(len(tokens)):
            for j in range(len(tokens)):
                v=A[i][j]; fill=(15,23,37) if j>i else mix((23,30,53),VI,.2+.64*v)
                card(d,(x0+j*cell,hy+i*cell,x0+j*cell+35,hy+i*cell+35),(46,59,83),fill,5)
                d.text((x0+j*cell+17,hy+i*cell+18),'—' if j>i else f'{v:.2f}',font=FM[11],fill=MUT if j>i else WHITE,anchor='mm')
        d.text((906,452),'MASKED FUTURE',font=FM[11],fill=MUT,anchor='mm')
        d.text((906,480),'A = softmax(QKᵀ/√d + M)',font=FM[11],fill=CY,anchor='mm')
    elif t<13:
        title(d,'03  /  TRANSFORMER BLOCK','From attention to representation','Schematic of a single decoder block.')
        labels=[('01','WEIGHTED','VALUES  AV'),('02','OUTPUT','PROJECTION'),('03','RESIDUAL','+ NORM'),('04','FEED','FORWARD'),('05','RESIDUAL','+ NORM')]
        for i,(n,a,b) in enumerate(labels):
            x=45+i*203
            card(d,(x,270,x+180,392),CY if int((t-11)*2)%5==i else (54,75,104))
            d.text((x+16,285),n,font=FM[12],fill=VI)
            d.text((x+16,320),a,font=FB[16],fill=WHITE);d.text((x+16,345),b,font=FB[16],fill=WHITE)
            if i<4: d.line((x+181,330,x+202,330),fill=CY,width=2)
        d.text((550,478),'Multi-head combination and normalisation are simplified.',font=F[16],fill=MUT,anchor='mm')
    else:
        title(d,'04  /  NEXT TOKEN','A distribution, then a choice','Independent toy illustration; no trained model was queried.')
        card(d,(50,210,1050,290),(53,78,108),(14,25,42),16)
        phrase='attention is all you need' + ('.' if t>15.2 else '') + (' ▏' if int(t*2)%2==0 else '')
        d.text((90,250),phrase,font=FB[28],fill=WHITE,anchor='lm')
        d.text((80,330),'TOY NEXT-TOKEN DISTRIBUTION',font=FM[12],fill=VI)
        for i,(label,value) in enumerate(data['generation']['candidates']):
            y=365+i*43
            d.text((82,y),label,font=F[18],fill=WHITE,anchor='lm')
            d.rounded_rectangle((235,y-8,835,y+8),radius=8,fill=(27,40,61))
            d.rounded_rectangle((235,y-8,235+int(600*value*min(1,(t-13)*1.4)),y+8),radius=8,fill=CY if i==0 else VI)
            d.text((900,y),f'{value:.0%}',font=FM[14],fill=MUT,anchor='lm')
    return im
def fade(im,amount):
    if amount<=0:return im
    return Image.blend(im,Image.new('RGB',(W,H),BG),min(1,amount))
def write_svg():
    p=config['palette']; name=config['name']; role=config['role']; tag=config['tagline']
    import html
    name,role,tag=map(html.escape,(name,role,tag))
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="300" viewBox="0 0 1100 300" role="img" aria-label="{name}, {role}">
<defs><linearGradient id="g"><stop stop-color="{p['cyan']}"/><stop offset="1" stop-color="{p['violet']}"/></linearGradient></defs>
<rect width="1100" height="300" rx="20" fill="{p['background']}"/><path d="M0 244 H1100 M0 72 H1100 M790 0 V300 M880 0 V300 M970 0 V300" stroke="#1a273d" fill="none"/>
<text x="48" y="60" fill="{p['cyan']}" font-family="monospace" font-size="14" letter-spacing="2">BEYOND THE TOKEN</text>
<text x="48" y="143" fill="{p['white']}" font-family="Arial,sans-serif" font-size="68" font-weight="700">{name}</text>
<text x="50" y="184" fill="{p['violet']}" font-family="monospace" font-size="20">{role}</text>
<text x="50" y="224" fill="{p['muted']}" font-family="Arial,sans-serif" font-size="18">{tag}</text>
<g fill="none" stroke="url(#g)" stroke-width="2" opacity=".7"><path d="M750 212 C840 212 835 70 938 70"/><path d="M750 212 C840 212 860 155 1010 155"/><path d="M750 150 C850 150 855 70 938 70"/><path d="M750 150 C850 150 860 155 1010 155"/><path d="M750 88 C840 88 860 70 938 70"/></g>
<g fill="{p['cyan']}"><circle cx="750" cy="88" r="5"/><circle cx="750" cy="150" r="5"/><circle cx="750" cy="212" r="5"/><circle cx="938" cy="70" r="5"/><circle cx="1010" cy="155" r="5"/></g>
</svg>'''
    (ASSETS/'hero.svg').write_text(svg,encoding='utf-8')
def readme():
    projects='\n'.join(f"- **[{x['name']}]({x['url']})** — {x['description']}" for x in config['projects'])
    interests=' · '.join(config['interests'])
    content=f"""![{config['name']} — {config['role']}](assets/hero.svg)

# Hi, I'm {config['name']}.

I'm an **{config['role']}**, interested in the ways language models represent context, direct attention, and generate text.

### A closer look at attention

[![Animated illustration of causal self-attention: token embeddings and Q, K, V projections, a masked attention matrix, weighted values, and a toy next-token distribution.](assets/attention.gif)](assets/attention.gif)

*Illustrative synthetic data, not output from a trained model. The arrows and matrix use the same causal attention weights. [View the static diagram](assets/attention-static.png) · [How the data is made](CUSTOMIZATION.md#the-attention-example).*

### Areas of interest

{interests}

### Featured project

{projects}

### Get in touch

[Email {config['name']}](mailto:{config['email']}) · [GitHub](https://github.com/{config['username']})

---
<sub>Built with curiosity about language, context, and the systems behind them.</sub>
"""
    (ROOT/'README.md').write_text(content,encoding='utf-8')
def main():
    write_svg(); readme()
    frames=[]
    for i in range(180):
        t=i/10
        im=scene(t)
        for cut in (5,11,13,18):
            if cut-.4 <= t < cut:
                next_time=0.0 if cut==18 else cut+.01
                im=Image.blend(im,scene(next_time),(t-(cut-.4))/.4)
                break
        frames.append(im.quantize(colors=128,method=Image.Quantize.FASTOCTREE))
    frames[65].convert('RGB').save(ASSETS/'attention-static.png',optimize=True)
    frames[0].save(ASSETS/'attention.gif',save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=True,disposal=2)
if __name__=='__main__': main()
