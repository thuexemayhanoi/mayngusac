# ghép nhãn vào bảng: python3 nhan.py <png bảng> <cot> <tl> <tiêu đề> <ra> <tệp nhãn json: [[mã, tên1, tên2]]>
import sys,json
from PIL import Image,ImageDraw,ImageFont
f,cot,tl,td,ra,nh=sys.argv[1:7];cot=int(cot);tl=float(tl);im=Image.open(f).convert('RGB');o=im.width//cot;h=round(o*tl);L=json.load(open(nh));hang=-(-len(L)//cot);bn=round(o*.23);pad=round(o*.045);td_h=round(o*.62)
import glob
def F(k,s):
    for p in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True)+glob.glob('/root/.fonts/**/*.ttf',recursive=True):
        if k in p:
            try:return ImageFont.truetype(p,s)
            except: pass
    return ImageFont.truetype('DejaVuSans-Bold.ttf',s)
W=cot*(o+pad)+pad;H=td_h+hang*(h+bn+pad)+pad;K=Image.new('RGB',(W,H),'#fff8ea');D=ImageDraw.Draw(K)
ft=F('Baloo2',round(o*.30)) if glob.glob('/usr/share/fonts/**/Baloo2*',recursive=True) else F('DejaVuSans-Bold',round(o*.24));f1=F('DejaVuSans-Bold',round(o*.066));f2=F('DejaVuSans.ttf',round(o*.056))
a,_,b=td.partition('|');D.text((pad*2,td_h*.14),a,font=ft,fill='#23324a');D.text((pad*2,td_h*.62),b,font=F('DejaVuSans.ttf',round(o*.095)),fill='#6a7488')
def cat(s,ft,w):
    while D.textlength(s,font=ft)>w and len(s)>3:s=s[:-2].rstrip()+'…'
    return s
for i,(k,n1,n2) in enumerate(L):
    x=pad+i%cot*(o+pad);y=td_h+i//cot*(h+bn+pad);c=im.crop((i%cot*o,i//cot*h,i%cot*o+o,i//cot*h+h));m=Image.new('L',(o,h+bn),0);ImageDraw.Draw(m).rounded_rectangle((0,0,o-1,h+bn-1),round(o*.05),fill=255);t=Image.new('RGB',(o,h+bn),'#ffffff');t.paste(c,(0,0));K.paste(t,(x,y),m);D.text((x+o*.05,y+h+bn*.14),cat(n1,f1,o*.9),font=f1,fill='#23324a');D.text((x+o*.05,y+h+bn*.54),cat(n2,f2,o*.9),font=f2,fill='#6a7488')
K.save(ra);print(ra,K.size)
