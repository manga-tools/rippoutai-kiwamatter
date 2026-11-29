# 立方体極マッターの OGP 画像（1200x630）。楕円・ペン入れと同じ作り
# 使い方：python3 make_ogp.py 33 -20 ogp.png 9 （横の回り込み°・見下ろし°・出力・カメラの距離）。フォントは Linux の Noto CJK のパス
import math, sys
from PIL import Image, ImageDraw, ImageFont
S=2; W,H=1200*S,630*S
BG=(18,18,28); GRID=(53,53,62); RED=(230,57,70); RED_M=(134,39,51); RED_F=(82,30,41)
im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
# 十字線
d.line([(W//2,0),(W//2,H)],fill=GRID,width=S); d.line([(0,H//2),(W,H//2)],fill=GRID,width=S)
# 立方体
ry=math.radians(float(sys.argv[1]) if len(sys.argv)>1 else 33); rx=math.radians(float(sys.argv[2]) if len(sys.argv)>2 else 20)
V=[(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)]
def rot(p):
    x,y,z=p; c,s=math.cos(ry),math.sin(ry); x,z=x*c+z*s,-x*s+z*c
    c,s=math.cos(rx),math.sin(rx); y,z=y*c-z*s,y*s+z*c
    return (x,y,z)
DIST=float(sys.argv[4]) if len(sys.argv)>4 else 9
R=[rot(v) for v in V]
P=[(x/(z+DIST),-y/(z+DIST)) for x,y,z in R]
xs=[p[0] for p in P]; ys=[p[1] for p in P]
k=440*S/(max(ys)-min(ys)); cx=(max(xs)+min(xs))/2; cy=(max(ys)+min(ys))/2
Q=[(W/2+(x-cx)*k,H/2+(y-cy)*k) for x,y in P]
E=[(i,j) for i in range(8) for j in range(i+1,8) if sum(a!=b for a,b in zip(V[i],V[j]))==1]
far=max(range(8),key=lambda i:R[i][2])   # 一番奥の角＝裏の線が集まる角
# 消失点へ向かう補助線（各方向の4本を延長）
for ax in range(3):
    es=[(i,j) for i,j in E if V[i][ax]!=V[j][ax]]
    for i,j in es:
        a,b=Q[i],Q[j]
        if R[i][2]<R[j][2]: a,b=b,a   # a=奥側
        dx,dy=a[0]-b[0],a[1]-b[1]; L=math.hypot(dx,dy)
        d.line([b,(b[0]+dx/L*1400*S,b[1]+dy/L*1400*S)],fill=RED_F,width=S)
# 裏の線（破線）
def dash(a,b,col,w,on=10,off=8):
    L=math.hypot(b[0]-a[0],b[1]-a[1]); n=int(L/((on+off)*S))+1
    for t in range(n):
        t0=t*(on+off)*S/L; t1=min(1,t0+on*S/L)
        d.line([(a[0]+(b[0]-a[0])*t0,a[1]+(b[1]-a[1])*t0),(a[0]+(b[0]-a[0])*t1,a[1]+(b[1]-a[1])*t1)],fill=col,width=w)
for i,j in E:
    if far in (i,j): dash(Q[i],Q[j],RED_M,2*S)
for i,j in E:
    if far not in (i,j): d.line([Q[i],Q[j]],fill=RED,width=2*S+1)
# 文字（文字の後ろは背景色で少し抜く）
fs=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc',56*S,index=0)
fr=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc',100*S,index=0)
fg=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',23*S,index=0)
def text(y,s,f,col,sp=0,knock=False):
    ws=[d.textlength(ch,font=f) for ch in s]; tw=sum(ws)+sp*S*(len(s)-1); x=W/2-tw/2
    for ch,w in zip(s,ws):
        if knock:
            for ox in range(-6*S,7*S,2*S):
                for oy in range(-6*S,7*S,2*S): d.text((x+ox,y+oy),ch,font=f,fill=BG,anchor='ls')
        x+=w+sp*S
    x=W/2-tw/2
    for ch,w in zip(s,ws): d.text((x,y),ch,font=f,fill=col,anchor='ls'); x+=w+sp*S
text(265*S,'マンガ　立方体',fs,(255,255,255),4,True)
text(382*S,'極マッター',fr,RED,6,True)
text(431*S,'マンガ描きのための立方体パース練習ゲーム',fg,(170,170,170),3,True)
im.resize((1200,630),Image.LANCZOS).save(sys.argv[3] if len(sys.argv)>3 else '/home/claude/ogp/ogp.png',optimize=True)
