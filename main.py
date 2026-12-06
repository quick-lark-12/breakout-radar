import os
from statistics import*
from math import*
from json import*
a,*i={},
for j,*r,p,w,k,m,s in map(dict.values,load(open('/input/'+os.listdir('/input')[0]))['games']):
 if 61>m<25e3>p:n=[*map(log1p,s[-m:])];r=m>2 and linear_regression(range(len(n)),n)[0];h=lambda a,r=r*(m>3)>0 and linear_regression(n,range(len(n)))[0]*r*min(r,.4):log((1e5-p)/sum(exp(r*min(a,j+1))for j in range(30)))-median_high(n[-3:]);a[j]=n[::-1].index(max(n))*(max(n)-median_high(n))+4.6*(m>3)-w*(88-2.4*k)/(p+1)+2*h(8)-.3*k+42*r*r+.21*sum(h(j/2)>0 for j in range(80))+4.2*log((sum(s[-3:])+3)/(sum(s[-6:-3])+3))*(m>5)+3.4*(m<15)
 i+=[(sum(s[-7:])+1)/(sum(s[:7])+1)]*(m>30)
dump(sorted(a,key=a.get)[:5*(median_high(i)>1.1)+2*(median_high(i)>.91)+3*(median_high(i)>1)],open('/output/'+os.listdir('/input')[0][:-2]+'out','w'))