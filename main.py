import os
from statistics import*
from math import*
from json import*
R=[]
S={}
for i,*_,v,f,T,a,d in map(dict.values,load(open('/input/'+os.listdir('/input')[0]))['games']):
 if a>30:R+=[(sum(d[-7:])+1)/(sum(d[:7])+1)]
 if v<25000 and a<61:
  x=d[-a:]
  n=len(x)
  l=[*map(log1p,x)]
  s=r=0
  if n>2:
   s=linear_regression(range(n),l)[0]
   if max(x)>min(x):r=s*linear_regression(l,range(n))[0]
  e=min(max(s,0),.4)*r*(n>3)
  V=1+median_high(d[-min(a,3):])
  P=lambda D:V*sum(exp(e*min(t,D))for t in range(1,31))
  D=[j/2 for j in range(61)if P(j/2)>=1e5-v]+[40]
  S[i]=-(log(P(8)/(1e5-v))+44*f/(v+1)+.15*T+2.3*(a<4)-.21*D[0]-1.7*(a<15)-1.2*f/(v+1)*T-6.5*x[::-1].index(max(x))/13*log((max(x)+1)/(1+median_high(x)))-2.1*(a>5)*log((sum(d[-3:])/3+1)/(sum(d[-6:-3])/3+1))-21*s*s)
w=median_high(R)
dump(sorted(S,key=S.get)[:10*(w>1.1)or 5*(w>1)or 2*(w>.91)],open('/output/'+os.listdir('/input')[0][:-2]+'out','w'))