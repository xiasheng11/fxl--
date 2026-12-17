from data import *
from html import escape
folder=Path('Addendum');folder.mkdir(exist_ok=True)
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

start(790,490)
def Y(v):return 420-375*v/.25
for t in np.linspace(0,.25,6):
 y=Y(t);line(96,y,108,y,'black',2); txt(86,y+7,'%.2f'%t,23,400,'black','end')
for i,c in enumerate(['#848484','#a50042','#e7524a','#ffce18']):
 x=202+151*i
 a,sig=stats(R)[i];y=Y(a)
 s.append(f'<rect x="{x-75.5}" y="{y}" width="151" height="{420-y}" fill="{c}" stroke="black" stroke-width="1.2"/>')
 line(x,Y(a-sig),x,Y(a+sig),'black',2.4)
 for off in [-sig,sig]:line(x-12,Y(a+off),x+12,Y(a+off),'black',2.4)
 for dx,j in zip([-47,-25,39],R[i]):s.append(f'<circle cx="{x+dx}" cy="{Y(j)}" r="5.8" fill="white" stroke="black" stroke-width="1.7"/>')
 txt(x,457,labs[i],24,400,'black')
txt(30,233,'Source-derived N:C molar ratio',25,400,'black','middle',-90)
poly([(108,45),(749,45),(749,420),(108,420),(108,45)],'black',2)
end('FigS5')
with open(folder/'FigS5_data.csv','w',newline='',encoding='utf-8-sig') as fi:
 wcsv=csv.writer(fi)
 wcsv.writerow(['Sample','Potential','C_mg_L','N_mg_L','N_C_mol_mol','Group_mean','Group_sample_SD'])
 for i in range(12): wcsv.writerow([cn[54+i][0],labs[i//3],C.flat[i],N.flat[i],R.flat[i],*stats(R)[i//3]])
from PIL import Image
import io
z=ZipFile(files[1])
r={el.get('Id'):el.get('Target') for el in E.fromstring(z.read('ppt/slides/_rels/slide12.xml.rels'))}
for j,a in enumerate(E.fromstring(z.read('ppt/slides/slide12.xml')).findall('.//{*}pic')):
 path=r[a.find('.//{*}blip').get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed')].replace('../','ppt/')
 (folder/('gene%d.png'%j)).write_bytes(z.read(path))

