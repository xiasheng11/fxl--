from data import *
from html import escape
folder=Path('Figures');folder.mkdir(exist_ok=True)
ink='#192c3a';cols=['#637482','#3976B4','#00866C','#C35426'];labs=['OCP','−0.1 V','−0.3 V','−0.5 V']
def start(W,H):
 global s
 s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="100%" height="100%" fill="#fff"/>']
def end(n): (folder/(n+'.svg')).write_text(''.join(s)+'</svg>',encoding='utf-8')
def txt(x,y,t,sz=19,w=400,c=ink,align='middle',rot=0):
 s.append(f'<text x="{x}" y="{y}" transform="rotate({rot},{x},{y})" font-family="Arial, sans-serif" font-size="{sz}" font-weight="{w}" fill="{c}" text-anchor="{align}">{escape(str(t))}</text>')
def line(x,y,a,b,c=ink,l=1.6,ds='none'):
 s.append(f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="{c}" stroke-width="{l}" stroke-dasharray="{ds}"/>')
def poly(points,col,width=2,fill='none',opacity=1):
 s.append(f'<polyline points="{" ".join("%.2f,%.2f"%(a,b) for a,b in points)}" fill="{fill}" stroke="{col}" stroke-width="{width}" opacity="{opacity}"/>')
def dot(x,y,c,sz=6):
 s.append(f'<circle cx="{x}" cy="{y}" r="{sz}" fill="{c}" stroke="white" stroke-width="1.3"/>')
def plot(n,keys,cc=2):
 w=510 if cc==2 else 439;h=350 if cc==2 else 335
 start(w*cc,2*h)
 for idx,(k,title,yl,ticks) in enumerate(keys):
  xx=w*(idx%cc); yy=h*(idx//cc)
  l=xx+82;r=xx+w-18;u=yy+58;b=yy+h-51
  def y(z):return b-(b-u)*(z-ticks[0])/(ticks[-1]-ticks[0])
  txt(xx+9,yy+31,chr(97+idx),28,700,ink,'start')
  txt(xx+59,yy+31,title,23,700,ink,'start')
  txt(xx+18,(u+b)/2+2,yl,19,400,ink,'middle',-90)
  for t in ticks:
   tick=f'{t:g}' if ticks[-1]>.5 else f'{t:.2f}'
   txt(l-10,y(t)+6,tick,18)
   s[-1]=s[-1].replace('anchor="middle"','anchor="end"')
   line(l,y(t),r,y(t),'#dae1e5',1.2)
  line(l,u,l,b);line(l,b,r,b)
  if k=='mem':
   line(l,y(1),r,y(1),cols[0],1.6,'6 5')
  for g in range(4):
   if k=='cell' and not g:continue
   x=l+(g-.5)*(r-l)/3 if k=='cell' else l+(g+.5)*(r-l)/4;col=cols[g]
   txt(x,b+29,labs[g],19,600,col)
   if k=='mem':
    if g==0:
     txt(x,y(1)-10,'Ref.',16,500,cols[0]);continue
    a=[0,.722,.897,.536][g];sig=[0,.113,.133,.067][g]
   else:
    d=D[k][g];a=d.mean();sig=d.std(ddof=1)
    for dx,v in zip([-15,0,15],d):dot(x+dx,y(v),col,7)
   for off in [sig,-sig]:line(x-8,y(a+off),x+8,y(a+off),ink,1.9)
   line(x,y(a-sig),x,y(a+sig),ink,1.8)
   line(x-22,y(a),x+22,y(a),ink,3.4)
   if k=='mem':dot(x,y(a),col,7)
 end(n)
plot('Fig1',[
 ('cell','Cell density','10⁸ cells per mL',[0,1,2,3,4,5]),
 ('dw','Recovered dry mass','mg DW per L',[0,50,100,150,200,250]),
 ('tc','Total carbon content','% of dry mass',[44,46,48,50,52,54,56]),
 ('tn','Total nitrogen content','% of dry mass',[8,9,10,11,12,13,14])])
plot('Fig2',[
 ('C','C from inorganic carbon','mg C per L',[0,30,60,90,120]),
 ('N','N from ammonium','mg N per L',[0,8,16,24,32]),
 ('R','Source N/C','mol N per mol C',[.12,.15,.18,.21,.24,.27]),
 ('Cdw','Source C per dry mass','mg C per g DW',[0,100,200,300,400,500,600]),
 ('Ndw','Source N per dry mass','mg N per g DW',[0,30,60,90,120,150]),
 ('rct','Bulk biomass C/N','mol C per mol N',[4,4.5,5,5.5,6,6.5,7])],3)
plot('Fig3',[
 ('NADH','NADH / NAD⁺','Molar ratio',[0,.15,.30,.45,.60,.75]),
 ('NADPH','NADPH / NADP⁺','Molar ratio',[0,1,2,3,4,5]),
 ('ATP','ATP content','nmol per mg protein',[0,8,16,24,32]),
 ('mem','DiOC₂(3) fluorescence','Red/green relative to OCP',[0,.2,.4,.6,.8,1,1.2])])
plot('FigS1',[
 ('apc','Biomass ¹³C enrichment','¹³C (atom %)',[0,10,20,30,40]),
 ('apn','Biomass ¹⁵N enrichment','¹⁵N (atom %)',[0,5,10,15,20,25,30]),
 ('fc','C from inorganic carbon','% of total carbon',[0,20,40,60,80,100]),
 ('fn','N from ammonium','% of total nitrogen',[0,20,40,60,80,100])])
start(960,435)
def axes(l,r,b,u,xt,yt,xname,yname):
 X=lambda t:l+(r-l)*(t-xt[0])/(xt[-1]-xt[0])
 Y=lambda t:b-(b-u)*(t-yt[0])/(yt[-1]-yt[0])
 for t in xt:txt(X(t),b+25,f'{t:g}',18);line(X(t),b,X(t),b+5)
 for t in yt:txt(l-10,Y(t)+6,f'{t:g}',18,400,ink,'end');line(l,Y(t),r,Y(t),'#dce3e9',1)
 line(l,u,l,b);line(l,b,r,b)
 txt((l+r)/2,b+54,xname,20);txt(l-60,(u+b)/2,yname,19,400,ink,'middle',-90)
 return X,Y
X,Y=axes(98,926,365,66,[720,740,760,780,800,820],[-.02,0,.02,.04,.06,.08,.10],'Wavelength (nm)','Absorbance (a.u.)')
z=spec[320:421]
for g,j in enumerate([7,1,3,5]):
 x=135+g*206;line(x,26,x+40,26,cols[g],4);txt(x+50,33,labs[g],21,600,cols[g],'start')
 pts=lambda k:list(zip(X(z[:,0]),Y(z[:,j]+k*z[:,j+1])))
 poly(pts(1)+pts(-1)[::-1],'none',0,cols[g],.13)
 poly(pts(0),cols[g],3)
end('FigS2')
start(1050,480)
z=np.array(get(10)[2:],float)
for j,(sym,letter,cc) in enumerate([(5,'a',1),(1,'b',2),(3,'c',3)]):
 l=80+j*345;r=l+239
 txt(l-66,33,letter,26,700);txt((l+r)/2,33,labs[cc],23,700,cols[cc])
 X,Y=axes(l,r,404,85,[0,24,48,72,96],[[ -5,0,5,10,15,20],[0,5,10,15,20,25],[0,10,20,30,40]][j],'Time (h)','Current (µA)')
 points=[]
 for t,v in zip(z[:,0]/3600,z[:,sym]*1e6):
  if j==0 and v>20:
   if points:poly(points,cols[cc],1.25)
   points=[];continue
  points.append((X(t),Y(v)))
 poly(points,cols[cc],1.25)
 if j==0:txt(l-10,65,'6 readings above scale',17,400,ink,'start')
end('FigS3')
with open(folder/'source_data.csv','w',newline='',encoding='utf-8-sig') as out:
 wr=csv.writer(out)
 wr.writerow(['Sample','Potential','DW_mg_L','Source_C_mg_L','Source_N_mg_L','Source_C_mg_gDW','Source_N_mg_gDW','Source_N_C_mol','Bulk_C_N_mol','C_mass_pct','N_mass_pct','C_source_pct','N_source_pct','13C_at_pct','15N_at_pct'])
 for i in range(12):wr.writerow([cn[54+i][0],labs[i//3]]+[round(D[k].flat[i],8) for k in ['dw','C','N','Cdw','Ndw','R','rct','tc','tn','fc','fn','apc','apn']])
with open(folder/'physiology.csv','w',newline='',encoding='utf-8-sig') as out:
 wr=csv.writer(out);wr.writerow(['Variable','Treatment','Within_assay_index','Value'])
 for k in ['cell','NADH','NADPH','ATP']:
  for i in range(1*3 if k=='cell' else 0,12):wr.writerow([k,labs[i//3],i%3+1,D[k].flat[i]])

with open(folder/'spectra.csv','w',newline='',encoding='utf-8-sig') as out:
 wr=csv.writer(out);wr.writerows(get(18))
with open(folder/'abiotic.csv','w',newline='',encoding='utf-8-sig') as out:
 wr=csv.writer(out);wr.writerow(['Time_s','-0.1V_F_A','-0.3V_B_A','-0.5V_D_A']);wr.writerows(z[:,[0,5,1,3]])
with open(folder/'membrane_summary.csv','w',newline='',encoding='utf-8-sig') as out:
 wr=csv.writer(out);wr.writerows([['Group','DiOC2_relative_mean','sd'],['OCP reference',1,None],['-0.1 V',.722,.113],['-0.3 V',.897,.133],['-0.5 V',.536,.067]])

