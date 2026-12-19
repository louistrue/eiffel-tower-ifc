from tower import *
from html import escape
f=open('Elevation.svg','w')
def emit(x):print(x,file=f)
emit('''<svg xmlns="http://www.w3.org/2000/svg" width="1560" height="2160" viewBox="0 0 780 1080"><rect width="780" height="1080" fill="#f7f4ea"/><style>text{font-family:Arial,sans-serif;fill:#1a353f;font-size:10px}.meta{font-size:9px;letter-spacing:1.6px;fill:#93472f}.large{font-family:Georgia,serif;font-size:31px}.label{font-weight:600;font-size:12px}</style>''')
def label(x,y,s,c=''):emit(f'<text x="{x}" y="{y}" class="{c}">{escape(s)}</text>')
def line(x,y,a,b,w=.6,c='#445758',dash=''):
 emit(f'<path d="M{x:.2f} {y:.2f}L{a:.2f} {b:.2f}" stroke="{c}" stroke-width="{w:.2f}" stroke-dasharray="{dash or "none"}"/>')
label(40,42,'PARIS    /    STRUCTURE                                      IFC-LITE     •     01','meta')
label(40,86,'La Tour Eiffel','large')
label(40,105,'Projected lattice and principal levels   /   metres')
line(40,122,734,122)
X=lambda x:295+2.42*x
Y=lambda z:956-2.42*z
for z,text in [(330,'DAB+ antenna'),(300,'Broadcast structure'),(276.13,'Enclosed observatory'),(268.373,'Support flare'),(189.33,'Upper lattice'),(115.73,'Second floor'),(99,'Transfer girder'),(57.63,'First floor'),(40.73,'Arch axis'),(6.5,'Bearing plates'),(0,'Esplanade')]:
 y=Y(z)
 line(X(0),y,560,y,.5,'#ab9a7c','2,3');line(560,y,570,y,.9,'#a14d31')
 label(576,y+3,('%6.2f'%z),'label');label(626,y+3,text)
class Projection:
 def beam(self,n,c,a,b,w,d=None):
  if n=='Treillis' and (w<.09 or abs(a[0]-b[0])<1):return
  if a[1]<-1 or b[1]<-1 or n in ('Palmettes','Tige','Rivet de rive','Dentelle de ceinture') and w<.105:return
  line(X(a[0]),Y(a[2]),X(b[0]),Y(b[2]),max(.28,w*2.42),'#254554' if a[1]>outer(a[2])-.65 else '#7e8986')
 rod=beam
 def mesh(self,n,c,v,t):
  if n.endswith(' / L80'):self.beam(n,c,v[0],v[4],.08)
  if n.startswith('Tole'):self.beam(n,c,v[0],v[4],.46)
 def box(self,*args,**kwargs):pass
g=Projection();iron(g);arches(g)
for lo,hi,w in [(0,6.5,8),(50.48,57.63,70.69),(110.74,115.73,40.96),(115.73,119.55,33.2),(276.13,279.11,16),(279.11,284,11),(284,293,8),(293,300,5),(300,324,2.3),(324,330,.43)]:
 for x in ([-57.9,-44.9,44.9,57.9] if lo==0 else [0]):
  emit(f'<rect x="{X(x-w/2)}" y="{Y(hi)}" width="{2.42*w}" height="{2.42*(hi-lo)}" fill="#b09776" stroke="#193c47" stroke-width=".8"/>')
import summit
summit._support(g,summit._outline(8,1.52))
line(45,956,543,956);line(40,1000,734,1000)
label(40,1027,'STRUCTURAL STUDY    /    DIAGRAMMATIC ELEVATION    /    LOCAL DATUM ±0.00','meta')
label(40,1044,'Based on Eiffel’s plates and Weidman & Pinelis, Table 1. Decks, summit and antenna shown as envelopes. See the IFC for detail.')
emit('</svg>')
