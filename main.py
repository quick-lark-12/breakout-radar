import os
from statistics import*
from math import*
from json import*
*R,S={},
for i,*_,v,f,T,a,d in map(dict.values,load(open('/input/'+os.listdir('/input')[0]))['games']):
 if a>30:R+=(sum(d[-7:])+1)/(sum(d[:7])+1),
 if a<61>v-24939:
  l=[*map(log1p,d[-a:])]
  s=a>2 and linear_regression(range(len(l)),l)[0]
  B=lambda D,e=s*(a>3)>0 and linear_regression(l,range(len(l)))[0]*s*min(s,.4):log((1e5-v)/sum(exp(e*min(t,D))for t in range(1,31)))-median_high(l[-3:])
  S[i]=B(8)+f*(1.2*T-44)/(v+1)-.15*T+2.3*(a>3)+.105*sum(B(j/2)>0 for j in range(80))+1.7*(a<15)+l[::-1].index(max(l))*(max(l)-median_high(l))/2+2.1*(a>5)*log((sum(d[-3:])+3)/(sum(d[-6:-3])+3))+21*s*s
dump(sorted(S,key=S.get)[:5*(median_high(R)>1.1)+3*(median_high(R)>1)+2*(median_high(R)>.91)],open('/output/'+os.listdir('/input')[0][:-2]+'out','w'))