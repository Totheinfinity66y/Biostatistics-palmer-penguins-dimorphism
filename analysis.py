# Run python -I -X utf8 analysis.py raw/penguins.csv from PlanB
import numpy as np, csv,sys,math,hashlib,pathlib
path=pathlib.Path(sys.argv[1]);assert hashlib.sha256(path.read_bytes()).hexdigest()=='3c4c14fd9d1b3466dff2e046627cc32814ab6226c0e228c55f24e896a93a89b1'
a=[r for r in list(csv.reader(path.open()))[1:] if all(r) and 'NA' not in r];assert len(a)==333
s=np.array([['Adelie','Chinstrap','Gentoo'].index(r[1]) for r in a]);m=np.array([int(r[7]=='male') for r in a]);X=np.array([[r[i] for i in (6,5,3,4)] for r in a],float);y,x=X.T[:2];g=s*2+m
# F upper tail by incomplete beta, continued fraction
from math import lgamma,log,log1p,exp
def beta(a,b,z):
 if z==0:return 0
 if z>(a+1)/(a+b+2):return 1-beta(b,a,1-z)
 c=1.;d=1/(1-(a+b)*z/(a+1));h=d
 for i in range(1,501):
  j=a+2*i
  for v in (i*(b-i)*z/((j-1)*j),-(a+i)*(a+b+i)*z/(j*(j+1))):
   d=1/(1+v*d);c=1+v/c;h*=c*d
  if abs(c*d-1)<1e-13:return h*exp(lgamma(a+b)-lgamma(a)-lgamma(b)+a*log(z)+b*log1p(-z))/a
 raise ArithmeticError
def F(f,u,v):return beta(v/2,u/2,v/(v+u*f))
assert abs(F(1,1,1)-.5)<1e-10
A=np.eye(3)[s];B=np.eye(6)[g];z=x-200;C=np.c_[B,z];D=np.c_[A,m];E=np.c_[B,B*z[:,None]]
def fit(M,Y=y):
 b=np.linalg.lstsq(M,Y,rcond=None)[0];e=Y-M@b;v=len(y)-len(b);q=e@e;return b,q,v,np.linalg.inv(M.T@M)*q/v
def test(name,L,H,Y=y):
 _,r,w,_=fit(L,Y);b,q,v,V=fit(H,Y);f=(r-q)/(w-v)*v/q;print(name,'F',w-v,v,round(f,5),'p %.6g'%F(f,w-v,v),'partial eta2 %.4f'%(1-q/r));return b,V
for i in range(3):print(i,len(y[s==i]),y[s==i].mean(),y[s==i].std(ddof=1))
test('species',A.sum(1)[:,None],A);test('Brown-Forsythe',A.sum(1)[:,None],A,abs(y-np.array([np.median(y[s==i]) for i in s])))
n=np.bincount(s);v=np.array([y[s==i].var(ddof=1) for i in range(3)]);w=n/v;r=w/w.sum();t=sum((1-r)**2/(n-1));u=fit(A)[0];f=sum(w*(u-r@u)**2)/2/(1+t/4);print('Welch',f,8/(3*t),F(f,2,8/(3*t)))
for i,j in [(0,1),(2,0),(2,1)]:
 h,k=1/w[i],1/w[j];df=(h+k)**2/(h*h/(n[i]-1)+k*k/(n[j]-1));print('Welch Bonferroni',i,j,u[i]-u[j],min(1,3*F((u[i]-u[j])**2/(h+k),1,df)))
test('interaction',D,B);test('log interaction',D,B,np.log(y));test('slopes',C,E);test('adjusted interaction',np.c_[D,z],C);test('adjusted sex joint',np.c_[A,z],C)
for M in (B,C):
 b,q,df,V=fit(M);print('model',b,'R2',1-q/sum((y-y.mean())**2));
 for i in range(3):
  l=np.eye(len(b))[2*i+1]-np.eye(len(b))[2*i];d=l@b;se=np.sqrt(l@V@l);print(i,'gap and approx 95% CI',d,d-1.968*se,d+1.968*se)
rng=np.random.default_rng(20261224);effects=[]
for i in range(3):
 a,b=[X[g==2*i+j] for j in (0,1)];df=len(a)+len(b)-2
 for h in (a,b):print('n mean sd',len(h),h[:,0].mean(),h[:,0].std(ddof=1),'flipper range',h[:,1].min(),h[:,1].max())
 def hedges(a,b):return (1-3/(4*df-1))*(b.mean(-2)-a.mean(-2))/np.sqrt((a.var(-2)*(len_a)+b.var(-2)*(len_b))/df)
 len_a,len_b=len(a),len(b);boot=hedges(*[h[rng.integers(len(h),size=(10000,len(h)))] for h in (a,b)]);effects.append(np.vstack([hedges(a,b),np.quantile(boot,[.025,.975],0)]));print('mass flipper length depth / g lower upper',effects[-1])
# post hoc comparisons of sex gaps, Bonferroni across three pairs
for i,j in [(0,1),(2,1),(2,0)]:
 b,q,df,V=fit(B);l=np.zeros(6);l[2*i:2*i+2]=[-1,1];l[2*j:2*j+2]=[1,-1];print('sex gap comparison',i,j,l@b,min(1,3*F((l@b)**2/(l@V@l),1,df)))
# separate slopes at pooled species mean flipper length (inside both ranges)
b,q,df,V=fit(E);L=[]
for i in range(3):
 t=z[s==i].mean();l=np.eye(6)[2*i+1]-np.eye(6)[2*i];l=np.r_[l,l*t];L.append(l);print('separate slopes, mm, gap, CI',200+t,l@b,l@b+np.array([-1,1])*1.968*np.sqrt(l@V@l))
H=np.diff(L,axis=0);f=(H@b)@np.linalg.solve(H@V@H.T,H@b)/2;print('separate slopes gap heterogeneity',f,F(f,2,df))
np.savez('summary.npz',X=X,g=g,effects=effects,coef=fit(C)[0])
