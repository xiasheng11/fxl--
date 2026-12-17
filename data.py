from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import re
p=Path('C:/Users/admin/xwechat_files/wxid_k4k703vt6y2f22_0b87/msg/file/2026-12')
files=[next(p.glob(k)) for k in ['TIE1* (2).docx','260701*.pptx','261115*.pptx']]
import openpyxl as xl
f=p/'实验数据表.xlsx'
w=xl.load_workbook(f,read_only=True,data_only=True)
import numpy as np, math, itertools,csv
from math import exp, log, sqrt,pi,atan
def get(i):return list(w.worksheets[i].values)
cn=get(17);sheet=get(19)
def vec(i,j):return np.array(get(i)[j-1][1:13],float).reshape(4,3)
def col(k):return np.array([r[k-1] for r in cn[54:66]],float).reshape(4,3)
def stats(a):return np.stack([a.mean(1),a.std(1,ddof=1)]).T
tc,tn,apc,apn=map(col,[4,7,5,8])
fc=(apc-1.063)/(35-1.063)
fn=(apn-.6246)/(25-.6246)
dw=col(2)/.015
C,N=col(13)*1000,col(15)*1000
R=(N/14)/(C/12)
rct=col(10)
D=dict(dw=dw,C=C,N=N,Cdw=C*1000/dw,Ndw=N*1000/dw,R=R,rct=rct,tc=tc,tn=tn,fc=100*fc,fn=100*fn,NADH=vec(12,16),NADPH=vec(14,15),ATP=vec(15,44),cell=vec(6,5)/1e5,prot=vec(15,42)*1000,apc=apc,apn=apn)
def tprob(t,df):
 x,wgt=np.polynomial.legendre.leggauss(80)
 beta=atan(abs(t)/sqrt(df))
 g=lambda z:np.dot(wgt,np.cos((x+1)*z/2)**(df-1))*z/2
 return 1-g(beta)/g(pi/2)
def test(a):
 u,v=np.log(a[2]),np.log(a[3]);delta=v.mean()-u.mean()
 s=u.var(ddof=1)/3;t=v.var(ddof=1)/3;se=sqrt(s+t);df=(s+t)**2/(s*s+t*t)*2
 lo,hi=0,10
 for i in range(40):
  m=(lo+hi)/2
  if tprob(m,df)>.05:lo=m
  else:hi=m
 comb=np.r_[u,v]
 perm=sum(abs(2*comb[list(c)].mean()-2*comb.mean())>=abs(delta)-1e-10 for c in itertools.combinations(range(6),3))/20
 return np.array([exp(delta),exp(delta-m*se),exp(delta+m*se),tprob(delta/se,df),df,delta/se,perm])
spec=np.array(get(18)[1:],float)
if __name__=='__main__':
 np.set_printoptions(precision=6,suppress=True)
 print('check coefficient',C-dw*tc/100*fc,N-dw*tn/100*fn)
 print('total cn',rct,'R',R)
 for k,a in D.items():
  print(k,stats(a).round(5).tolist(),(a[3].mean()/a[2].mean()-1)*100)
 for k in ['R','rct','dw','N','C']:print(k,test(D[k]))
 print('ttest check',tprob(2.776445105,4))
 print('spec',spec[365:375])
 for j in [1,3,5,7]:
  a=spec[340:400,:];print(a[a[:,j].argmax(),[0,j,j+1]])
 print('formulas')
 z=xl.load_workbook(f,read_only=True)
 for r in list(z.worksheets[17].values)[54:66]:print(r[12],r[14])
 print('raw',list(get(5)[4:10])[0][10:])
