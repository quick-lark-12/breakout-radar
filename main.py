import os
from statistics import*
from math import*
from json import*
a,*n={},
for j,*c,p,h,c,m,s in map(dict.values,load(open('/input/'+os.listdir('/input')[0]))['games']):
 if m<61<25e3>p:r=[*map(log1p,s[-m:])];d=m>2 and linear_regression(range(len(r)),r)[0];e=lambda a,d=d*(m>3)>0 and linear_regression(r,range(len(r)))[0]*d*min(d,.4):log((1e5-p)/sum(exp(d*min(a,r))for r in range(1,31)))-median_high(r[-3:]);a[j]=r[::-1].index(max(r))*(max(r)-median_high(r))+4.6*(m>3)-3.4*(m>14)-h*(88-2.4*c)/(p+1)+2*e(8)+42*d*d+.21*sum(e(r/2)>0 for r in range(80))+4.2*log((sum(s[-3:])+3)/(sum(s[-6:-3])+3))*(m>5)-.3*c
 if m>30:n+=(sum(s[-7:])+1)/(sum(s[:7])+1),
dump(sorted(a,key=a.get)[:5*(median_high(n)>1.1)+2*(median_high(n)>.91)+3*(median_high(n)>1)],open('/output/'+os.listdir('/input')[0][:-2]+'out','w'))