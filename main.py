import os
from statistics import*
from math import*
from json import*
a,*i={},
for j,*r,o,w,k,p,s in map(dict.values,load(open('/input/'+os.listdir('/input')[0]))['games']):
 if 61>p<25e3>o:n=[*map(log1p,s[-p:])];r=p>2 and linear_regression(range(len(n)),n)[0];h=lambda a,r=r*(p>3)>0 and linear_regression(n,range(len(n)))[0]*r*min(r,.4):log((1e5-o)/sum(exp(r*min(a,j+1))for j in range(30)))-median_high(n[-3:]);a[j]=n[::-1].index(max(n))*(max(n)-median_high(n))+4.6*(p>3)-w*(88-2.4*k)/(o+1)+2*h(8)-.3*k+42*r*r+.21*sum(h(j/2)>0 for j in range(80))+4.2*log((sum(s[-3:])+3)/(sum(s[-6:-3])+3))*(p>5)+3.4*(p<15)
 i+=[(sum(s[-7:])+1)/(sum(s[:7])+1)]*(p>30)
dump(sorted(a,key=a.get)[:5*(median_high(i)>1.1)+2*(median_high(i)>.91)+3*(median_high(i)>1)],open('/output/'+os.listdir('/input')[0][:-2]+'out','w'))