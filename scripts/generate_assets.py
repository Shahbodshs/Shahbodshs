from pathlib import Path
import json, math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageColor

ROOT = Path(__file__).resolve().parents[1]
cfg = json.loads((ROOT/'config/profile.json').read_text(encoding='utf-8-sig'))
palette = cfg['palette']
W, H = 1200, 600
BG = ImageColor.getrgb(palette['background'])
CY = ImageColor.getrgb(palette['cyan'])
VI = ImageColor.getrgb(palette['violet'])
WHITE = ImageColor.getrgb(palette['white'])
MUTED = ImageColor.getrgb(palette['muted'])

def font(size, bold=False, mono=False):
    paths = ([r'C:\Windows\Fonts\consolab.ttf' if bold else r'C:\Windows\Fonts\consola.ttf',
              '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'] if mono else
             [r'C:\Windows\Fonts\arialbd.ttf' if bold else r'C:\Windows\Fonts\arial.ttf',
              '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'])
    for path in paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def mix(a, b, t):
    return tuple(round(x*(1-t)+y*t) for x, y in zip(a, b))

def cubic(a, b, c, d, t):
    u=1-t
    return (u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*c[0]+t**3*d[0],
            u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*c[1]+t**3*d[1])

def background():
    im=Image.new('RGB',(W,H), BG)
    pixels=im.load()
    for y in range(H):
        for x in range(W):
            violet=math.exp(-(((x-1000)/410)**2+((y-160)/300)**2)*2)*.24
            cyan=math.exp(-(((x-750)/380)**2+((y-500)/300)**2)*2)*.12
            pixels[x,y]=tuple(min(255,int(BG[k]+VI[k]*violet+CY[k]*cyan)) for k in range(3))
    d=ImageDraw.Draw(im)
    for x in range(40,W,48): d.line((x,0,x,H),fill=(18,28,45),width=1)
    for y in range(24,H,48): d.line((0,y,W,y),fill=(18,28,45),width=1)
    d.rounded_rectangle((3,3,W-4,H-4),radius=26,outline=(48,63,86),width=2)
    d.line((50,73,W-50,73),fill=(42,56,77))
    d.line((50,H-63,W-50,H-63),fill=(42,56,77))
    d.text((54,43),'BEYOND THE TOKEN',font=font(15,mono=True),fill=CY,anchor='lm')
    d.text((W-54,43),'A STUDY IN LANGUAGE',font=font(14,mono=True),fill=MUTED,anchor='rm')
    d.text((52,160),'HELLO, WORLD',font=font(16,mono=True),fill=VI)
    d.text((47,192),cfg['name']+'.',font=font(91,True),fill=WHITE)
    d.rounded_rectangle((51,326,378,367),radius=20,fill=(21,42,62),outline=(45,92,112))
    d.ellipse((68,343,78,353),fill=CY)
    d.text((91,346),cfg['role'].upper(),font=font(14,mono=True),fill=CY,anchor='lm')
    d.text((52,399),'Exploring language, intelligence,',font=font(23),fill=(195,211,231))
    d.text((52,433),'and the ideas that connect them.',font=font(23),fill=(195,211,231))
    d.text((54,H-34),'LANGUAGE  /  LEARNING  /  TRANSFORMERS',font=font(12,mono=True),fill=MUTED,anchor='lm')
    d.text((W-54,H-34),'SHAHBODSHS',font=font(12,mono=True),fill=MUTED,anchor='rm')
    return im

def make_frame(base, n, count):
    im=base.copy()
    d=ImageDraw.Draw(im)
    words=['attention','is','all','you','need']
    xs=[630,735,840,945,1050]
    ys=[392,333,383,315,376]
    points=list(zip(xs,ys))
    cycle=n/count
    for i in range(5):
        for j in range(i):
            a=points[j]; z=points[i]
            a=(a[0],a[1]-24); z=(z[0],z[1]-24)
            lift=70+(i-j)*28
            b=(a[0]+35,a[1]-lift); c=(z[0]-35,z[1]-lift)
            path=[cubic(a,b,c,z,k/56) for k in range(57)]
            color=CY if (i+j)%2==0 else VI
            strength=.28+.12*math.sin(cycle*2*math.pi+(i+j))
            d.line(path,fill=mix(BG,color,strength),width=2)
            phase=(cycle+((i*5+j)*.13))%1
            p=cubic(a,b,c,z,phase)
            d.ellipse((p[0]-7,p[1]-7,p[0]+7,p[1]+7),fill=mix(BG,color,.23))
            d.ellipse((p[0]-3,p[1]-3,p[0]+3,p[1]+3),fill=color)
    for i,(x,y) in enumerate(points):
        label=words[i]
        width=108 if i==0 else 75
        box=(x-width/2,y-22,x+width/2,y+22)
        d.rounded_rectangle(box,radius=12,fill=(19,32,52),outline=mix(CY,VI,i/4),width=2)
        d.text((x,y),label,font=font(16,True),fill=WHITE,anchor='mm')
    d.text((840,478),'ATTENTION  ·  LANGUAGE  ·  IDEAS',font=font(13,mono=True),fill=MUTED,anchor='mm')
    return im

def write_readme():
    projects='\n'.join(f"- **[{x['name']}]({x['url']})** — {x['description']}" for x in cfg['projects'])
    content=f"""![Shahbod — AI student focused on natural language processing. Animated abstract language tokens and flowing connections.](https://raw.githubusercontent.com/{cfg['username']}/{cfg['username']}/main/assets/profile.gif)

I'm an **{cfg['role']}**, curious about language models, Transformers, and the ideas that bring language and machine learning together.

**Currently exploring** · {' · '.join(cfg['interests'])}

### Featured project

{projects}

### Let's connect

[Email me](mailto:{cfg['email']}) · [GitHub](https://github.com/{cfg['username']})
"""
    (ROOT/'README.md').write_text(content,encoding='utf-8')

def main():
    (ROOT/'assets').mkdir(exist_ok=True)
    write_readme()
    base=background()
    frames=[make_frame(base,i,100).quantize(colors=128,method=Image.Quantize.FASTOCTREE) for i in range(100)]
    make_frame(base,0,100).save(ROOT/'assets/profile-static.png',optimize=True)
    frames[0].save(ROOT/'assets/profile.gif',save_all=True,append_images=frames[1:],
                   duration=100,loop=0,optimize=True,disposal=2)

if __name__ == '__main__':
    main()
