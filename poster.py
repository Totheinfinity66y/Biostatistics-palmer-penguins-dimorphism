# python -I -X utf8 poster.py
from PIL import Image,ImageDraw,ImageFont
import numpy as np,functools,pymupdf
r=np.load('summary.npz');X,g,e,b=[r[k] for k in ('X','g','effects','coef')];y,x=X.T[:2]
S=3;navy='#0B3044';ink='#102E41';gray='#405F70';ice='#E1F2F3';white='#FFFFFF';mint='#88EBDF';gold='#FFC661';colors=['#2663BC','#BA5214'];grid='#D9E5EA';names=['阿德利','帽带','巴布亚'];latin=['ADÉLIE','CHINSTRAP','GENTOO']
im=Image.new('RGB',(1600*S,2400*S),ice);d=ImageDraw.Draw(im)
def box(a):return tuple(round(i*S) for i in a)
def rect(a,c,r=0):d.rounded_rectangle(box(a),r*S,c)
def oval(a,c):d.ellipse(box(a),c)
def line(a,c,w=2):d.line(box(a),c,round(w*S),joint='curve')
def poly(a,c):d.polygon(box(a),c)
@functools.lru_cache(None)
def font(n,h):return ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if h else '')+'.ttc',n*S)
def T(u,v,t,n=25,c=ink,h=False,a='lm'):
 f=font(n,h);p=box((u,v));bb=d.textbbox(p,str(t),font=f,anchor=a);assert bb[0]>=0 and bb[2]<=im.width,t;d.text(p,str(t),font=f,fill=c,anchor=a)
def mid(u,v,t,n=25,h=False,c=ink):T(u,v,t,n,c,h,'mm')
def mark(u,v,j,k=8):
 for size,col in [(k+2,white),(k,colors[j])]:
  if j:poly((u,v-size,u+size,v,u,v+size,u-size,v),col)
  else:oval((u-size,v-size,u+size,v+size),col)
def bird(u,v,i):
 # side profile, local coordinates
 def p(*a):return tuple(t+(u if j%2==0 else v) for j,t in enumerate(a))
 dark='#092034';beak=['#CE6536',dark,'#FF9E33'][i]
 oval(p(-84,91,90,112),'#AAD4DB');oval(p(-43,83,8,103),gold);oval(p(6,83,52,103),gold)
 poly(p(-37,-44,-93,33,-90,48,-39,15),dark);oval(p(-59,-82,61,95),dark);oval(p(-31,-58,60,91),white);oval(p(-48,-119,51,-26),dark)
 poly(p(34,-85,93,-67,40,-60),beak);line(p(46,-70,85,-67),dark,3)
 if i==1:
  oval(p(-19,-89,48,-38),white);line(p(-24,-77,3,-43,31,-35,46,-49),dark,4)
 if i==2:poly(p(-34,-101,-5,-117,19,-110,-7,-83,-25,-80),white)
 oval(p(9,-94,32,-71),white);oval(p(13,-90,29,-74),dark);oval(p(21,-88,26,-83),white)
 poly(p(-34,-41,-8,-19,-17,30,-43,60,-48,25), '#1B4056');line(p(-25,-24,-22,9,-34,38),'#396075',3)
rect((0,0,1600,405),navy)
for u,v in [(866,40),(1492,55),(1076,86),(1295,112),(826,198),(1540,192),(1180,36)]:
 line((u-8,v,u+8,v),mint);line((u,v-8,u,v+8),mint)
T(63,51,'PALMER ARCHIPELAGO    /    64° S     •     2007 – 2009',24,mint,True)
T(56,143,'体重相近，',76,white,True);T(56,237,'雌雄差距也相近吗？',76,white,True)
T(63,332,'三种南极企鹅的性二型   /   333 只成年企鹅',32,gold,True)
poly((770,405,853,318,969,289,1080,310,1240,288,1430,307,1600,261,1600,405),ice)
for i,u in enumerate([938,1190,1442]):
 bird(u,201,i);mid(u,346,names[i],27,True);mid(u,380,latin[i],18,True,gray)
T(58,457,'阿德利与帽带的平均体重只差 27 克，雄雌体重差却相差 263 克。',37,ink,True)
mark(1335,457,0,11);T(1357,457,'雌',27);mark(1450,457,1,12);T(1473,457,'雄',27)
def card(l,t,r,b,num,title):
 rect((l,t,r,b),white,26);rect((l+30,t+29,l+95,t+80),navy,12);mid(l+62,t+54,num,26,True,mint);T(l+113,t+54,title,34,ink,True)
card(44,512,785,1110,'01','哪种企鹅更重？');card(811,512,1556,1110,'02','雌雄体重差有多大？')
T(76,628,'体重（kg）  /  宽度代表密度，点为均值',24,gray);T(843,628,'平均体重（kg）  /  连线展示物种间的变化',24,gray)
Y=lambda z:965-(z-2500)*.07
for off in [0,767]:
 for k in [3,4,5,6]:
  v=Y(k*1000);line((off+146,v,off+750,v),grid);T(off+126,v,k,22,gray,False,'rm')
U=[241,447,653];means=[]
for i,u in enumerate(U):
 mid(u,984,names[i],25,True);mid(u,1017,'n = '+str(sum(g//2==i)),21,False,gray);mid(u+767,984,names[i],25,True);mid(u+767,1019,'差 %.0f g'% (b0:=y[g==i*2+1].mean()-y[g==i*2].mean()),24,True)
 for j in range(2):
  h=y[g==i*2+j];z=np.linspace(min(h),max(h),120);dens=np.exp(-.5*((z[:,None]-h)/140)**2).mean(1);w=dens/dens.max()*36;u0=u-44+j*88
  poly(np.column_stack((np.r_[u0-w,u0+w[::-1]],Y(np.r_[z,z[::-1]]))).flatten(),['#BED9FA','#F7CBAB'][j]);mark(u0,Y(h.mean()),j,10);means.append(h.mean())
for j in range(2):
 pts=[(u+767,Y(means[2*i+j])) for i,u in enumerate(U)];line(np.ravel(pts),colors[j],4)
 for u,v in pts:mark(u,v,j,11)
 T(1498,pts[-1][1],['雌','雄'][j],22,ink,True)
mid(414,1066,'Welch F = 316.50，p < 0.001  ·  巴布亚最重',24,True);mid(1183,1066,'物种 × 性别   F(2, 327) = 8.76，p < 0.001',24,True)
card(44,1134,1556,1672,'03','鳍长相同时，雄性还更重吗？');T(806,1189,'共同斜率模型   /   每增加 1 mm 鳍长，体重平均增加 20.5 g',23,gray)
for i,u in enumerate([161,656,1151]):
 mid(u+165,1260,names[i]+'   ·   校正后差 %.0f g'%(b[2*i+1]-b[2*i]),26,True)
 left=[170,175,200][i];xx=lambda a:u+(a-left)*8.6;yy=lambda a:1537-(a-2500)*.06
 for k in [3,4,5,6]:
  v=yy(k*1000);line((u,v,u+344,v),grid);T(u-14,v,str(k),21,gray,False,'rm')
 for k in range(left,left+41,10):mid(xx(k),1562,k,20,False,gray)
 for j in range(2):
  mask=g==2*i+j
  for a,h in zip(x[mask],y[mask]):mark(xx(a),yy(h),j,6)
  ends=[min(x[mask]),max(x[mask])];line([t for a in ends for t in [xx(a),yy(b[i*2+j]+b[-1]*(a-200))]],colors[j],3)
mid(800,1600,'横轴  鳍长（mm）    /    纵轴  体重（kg）    /    每个点代表一只企鹅，实线为模型拟合值',22,False,gray)
mid(800,1640,'校正后，三种企鹅的雌雄差距仍有差异。物种 × 性别   F(2, 326) = 10.54，p < 0.001',25,True)
card(44,1696,1556,2184,'04','哪个特征的雌雄差异最突出？');T(832,1751,'Hedges’ g（雄 − 雌）   /   横线为 95% 自助法置信区间',23,gray)
for i,u in enumerate([229,678,1127]):
 mid(u+145,1817,names[i],26,True)
 for k in range(4):
  line((u+94*k,1850,u+94*k,2050),grid);mid(u+94*k,2073,k,21,False,gray)
 for j,label in enumerate(['体重','鳍长','喙长','喙深']):
  v=1870+j*53
  if not i:T(88,v,label,26,ink,True)
  a,l,h=e[i,:,j];win=a==max(e[i,0]);line((u+94*l,v,u+94*h,v),navy,3);k=u+94*a;oval((k-10,v-10,k+10,v+10),navy)
  if win:oval((k-6,v-6,k+6,v+6),gold)
  T(u+325,v,'%.2f'%a,22,ink,win)
mid(800,2132,'金心点标出各物种最大的效应量估计值。阿德利和巴布亚为体重，帽带为喙深。',27,True)
rect((0,2212,1600,2400),navy);T(60,2255,'解读边界',27,mint,True);T(231,2255,'鳍长仅近似反映体型。区间有重叠，不能认定排名第一的性状显著强于其余性状。',25,white)
T(60,2311,'方法    344 条记录中保留 333 条完整观测。按物种和性别分层重抽样 10,000 次，取百分位数区间。',23,white)
T(60,2361,'BIO3502    /    Palmer Penguins     •     Gorman et al. (2014)   doi:10.1371/journal.pone.0090081     •     palmerpenguins',21,mint)
im.resize((1080,1620),Image.Resampling.LANCZOS).save('preview.png');im.save('poster.png');doc=pymupdf.open();p=doc.new_page(width=1700,height=2550);p.insert_image(p.rect,filename='poster.png');doc.save('poster.pdf',deflate=True)
for i,a in enumerate([(44,512,785,1110),(811,512,1556,1110),(44,1134,1556,1672),(44,1696,1556,2184)]):
 fig=im.crop(box(a));out=Image.new('RGB',(fig.width,fig.height+65*S),white);out.paste(fig);d=ImageDraw.Draw(out);mid(fig.width/2/S,fig.height/S+30,'蓝圆  雌性     /     橙菱  雄性' if i<3 else '按物种和性别分层重抽样 10,000 次',24,True);out.save('fig%d.png'%(i+1))
