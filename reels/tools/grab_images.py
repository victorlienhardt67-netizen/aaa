import re,html,sys,subprocess,os,io
from PIL import Image,ImageDraw
D=sys.argv[1]; pages=sys.argv[3:]; tag=sys.argv[2]
urls=[]
for p in pages:
    s=html.unescape(open(f'{D}/{p}.html',errors='ignore').read()).replace('\\/','/').replace('\\u002F','/').replace('\\u0026','&')
    for u in re.findall(r'https://(?:dnm\.nflximg\.net/api/v6|www\.whats-on-netflix\.com/wp-content/uploads|www\.motionpictures\.org/wp-content/uploads|s\.yimg\.com)/[^\s"\'<>\\),]+',s):
        if re.search(r'-\d+x\d+\.|\.webp$|avatar|logo|icon|homepage|nebula|\.js|\.css',u): continue
        if u not in urls: urls.append(u)
print(tag,len(urls)); keep=[]
for i,u in enumerate(urls[:70]):
    f=f'{D}/img/{tag}_{i:02d}'
    subprocess.run(['curl','-sSL','-m','25','-A','Mozilla/5.0 Chrome/130','-o',f,u],stderr=subprocess.DEVNULL)
    try:
        im=Image.open(f); im.load(); im=im.convert('RGB')
        if min(im.size)<450: os.remove(f); continue
        im.save(f+'.jpg',quality=95); os.remove(f); keep.append((i,im.size,f+'.jpg'))
    except Exception:
        if os.path.exists(f): os.remove(f)
W=300;H=230;c=Image.new('RGB',(W*6,H*max(1,(len(keep)+5)//6)));d=ImageDraw.Draw(c)
for k,(i,sz,f) in enumerate(keep):
    im=Image.open(f); im.thumbnail((W-4,H-18)); x,y=k%6*W,k//6*H; c.paste(im,(x,y+16)); d.text((x+2,y+2),f'{tag}{i} {sz}',fill='yellow')
c.save(f'{D}/{tag}.jpg'); print(len(keep))
