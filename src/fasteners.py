from tower import *
def build(g):
 for k in range(4):
  for i,(x,y) in enumerate(((57.9,57.9),(44.9,57.9),(44.9,44.9),(57.9,44.9))):
   g.zone='P%d / Sabot %d'%(k+1,i+1)
   from shoes import bearing
   bearing(g,*rot(x,y,0,k)[:2],k)
  for j,(a,b) in enumerate(zip(Z,Z[1:])):
   if j<4:continue
   g.zone='P%d / Joint %02d'%(k+1,j+1)
   A=rot(outer(a),outer(a),a,k);B=rot(outer(b),outer(b),b,k)
   w=1.22 if j<5 else .9 if j<11 else .76 if j<16 else .56
   U,V=frame(A,B);N=unit(sub(B,A))
   for u,v in [(U,V),(mul(U,-1),V),(V,U),(mul(V,-1),U)]:
    def loc(x,y,z):return add(add(A,mul(N,z)),add(mul(u,x*w),mul(v,y*w)))
    H=dist(A,B)*.045
    # Snap heads around the splice collar. Small closed faceted caps.
    for q in range(5):
     for l in (.21,.75):
      C=loc(.568,(q-2)*.19,l*H)
      r=.033 if j<11 else .023
      g.rod('Rivet de couvre-joint',edge,C,add(C,mul(u,r*.92)),r,6)
    if j<11:
     for x in (-.38,.38):
      for r in range(8):
       C=loc(.49+.042/w if u in [U,mul(U,-1)] else .495,x,H+.14+r*.18)
       g.rod('Rivet de corniere',base,C,add(C,mul(u,.035)),.029,6)
