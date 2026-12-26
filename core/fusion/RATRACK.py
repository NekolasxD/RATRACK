import adsk.core as C, adsk.fusion as F
def run(_ctx):
 a=C.Application.get()
 a.documents.add(C.DocumentTypes.FusionDesignDocumentType)
 d=a.activeProduct
 r=d.rootComponent
 assert not r.occurrences.count and not d.timeline.count
 m=F.TemporaryBRepManager.get()
 def pt(p):return C.Point3D.create(*(x/10 for x in p))
 def box(p,s):
  return m.createBox(C.OrientedBoundingBox3D.create(pt([x+y/2 for x,y in zip(p,s)]),C.Vector3D.create(1,0,0),C.Vector3D.create(0,1,0),*(x/10 for x in s)))
 def sub(b,t):assert m.booleanOperation(b,t,F.BooleanTypes.DifferenceBooleanType)
 def bore(b,p,k,L,R):
  q=p.copy();q[k]+=L
  sub(b,m.createCylinderOrCone(pt(p),R/10,pt(q),R/10))
 V=C.ValueInput.createByString
 for key,num in [('RackDepth',630),('FrontAxis',80),('RearInset',83),('PostLength',720)]:
  d.userParameters.add(key,V(str(num)+' mm'),'mm','F03')
 d.userParameters.add('BraceLength',V('RackDepth - FrontAxis - RearInset - 20 mm'),'mm','F03.1 centre members')
 def comp(name):
  c=r.occurrences.addNewComponent(C.Matrix3D.create()).component
  c.name=name
  return c
 def base(c,b):
  f=c.features.baseFeatures.add()
  f.startEdit()
  c.bRepBodies.add(b,f)
  f.finishEdit()
  return c.bRepBodies.item(c.bRepBodies.count-1)
 def coll(b):
  o=C.ObjectCollection.create();o.add(b);return o
 def move(c,b,x,y,z):
  mf=c.features.moveFeatures
  i=mf.createInput2(coll(b))
  assert i.defineAsTranslateXYZ(V(x),V(y),V(z),False)
  mf.add(i)
 def join(b,t):assert m.booleanOperation(b,t,F.BooleanTypes.UnionBooleanType)
 import os
 # Nominal slot envelope, no supplier solid required
 stock=box([-10,-10,0],[20,20,1])
 bore(stock,[0,0,-1],2,3,2.1)
 for sign in (-1,1):
  for axis in (0,1):
   for half,depth in [(2.6,0),(4.8,1.8)]:
    q=[-half,-half,-1];size=[2*half,2*half,3]
    q[axis]=depth-10 if sign<0 else 4.9
    size[axis]=5.1-depth
    sub(stock,box(q,size))
   q=[-2.6,-2.6,-1];q[axis]=-6 if sign<0 else 4.5
   size=[5.2,5.2,3];size[axis]=1.5;sub(stock,box(q,size))
 def beam(name,k,L,x,y,z):
  c=comp(name)
  b=m.copy(stock)
  if k!=2:
   tr=C.Matrix3D.create()
   tr.setToRotation(1.5707963267948966,C.Vector3D.create(-k,1-k,0),pt([0,0,0]))
   assert m.transform(b,tr)
  b=base(c,b)
  face=max(b.faces,key=lambda f:f.pointOnFace.asArray()[k])
  e=c.features.extrudeFeatures
  e.addSimple(face,V(L+' - 1 mm'),F.FeatureOperations.JoinFeatureOperation)
  if name=='Rail post':
   tool=base(c,m.createCylinderOrCone(pt([0,-12,0]),.2,pt([0,12,0]),.2))
   move(c,tool,'0 mm','0 mm','PostLength / 2')
   cf=c.features.combineFeatures
   i=cf.createInput(c.bRepBodies.item(0),coll(c.bRepBodies.item(1)))
   i.operation=F.FeatureOperations.CutFeatureOperation
   cf.add(i)
  if name=='Depth':
   for axis in ['10 mm','FrontAxis','RackDepth - RearInset','RackDepth - 10 mm','FrontAxis + 25 mm','RackDepth - RearInset - 25 mm']:
    for j in ([0,2] if '10 mm' in axis else [0] if '25 mm' in axis else [2]):
     q=[0,0,0];q[j]=-12;t=q.copy();t[j]=12
     tool=base(c,m.createCylinderOrCone(pt(q),.2,pt(t),.2))
     move(c,tool,'0 mm',axis,'0 mm')
     cf=c.features.combineFeatures
     i=cf.createInput(c.bRepBodies.item(0),coll(c.bRepBodies.item(1)))
     i.operation=F.FeatureOperations.CutFeatureOperation
     cf.add(i)
  move(c,c.bRepBodies.item(0),x,y,z)
 for z in ['10 mm','PostLength + 30 mm']:
  for x in ['-255 mm','255 mm']:beam('Depth',1,'RackDepth',x,'0 mm',z)
  for y in ['10 mm','RackDepth - 10 mm']:beam('Width 490',0,'490 mm','-245 mm',y,z)
 for right in (False,True):
  for rear in (False,True):
   px='255 mm' if right else '-255 mm'
   py='RackDepth - RearInset' if rear else 'FrontAxis'
   beam('Corner',2,'PostLength',px,'RackDepth - 10 mm' if rear else '10 mm','20 mm')
   beam('Rail post',2,'PostLength',px,py,'20 mm')
   cy=0
   z=0
   x=242.55 if right else -244.55
   y=cy-16 if rear else cy-16.5
   b=box([x,y,z],[2,32.5,714.4])
   face=cy+14.5 if rear else cy-16.5
   assert m.booleanOperation(b,box([225.55 if right else -242.55,face,z],[17,2,714.4]),F.BooleanTypes.UnionBooleanType)
   for i in range(16):
    bore(b,[x-1,cy,z+23.83+44.45*i],0,4,2.5)
    for dz in (6.35,22.225,38.1):
     sub(b,box([227.8 if right else -237.3,face-1,z+1.6+i*44.45+dz-4.75],[9.5,4,9.5]))
   c=comp('Penn 16U')
   move(c,base(c,b),'0 mm',py,'(PostLength - 714.4 mm)/2 + 20 mm')
 for x in ['-255 mm','255 mm']:
  beam('F03.1 Mid',1,'BraceLength',x,'FrontAxis + 10 mm','PostLength / 2 + 20 mm')
 # Same solid at all 24 corners.
 vec=C.Vector3D.create
 angle=box([0,0,0],[46,5,19])
 join(angle,box([0,5,0],[5,41,19]))
 rib=box([5,5,0],[41,41,4])
 sub(rib,m.createBox(C.OrientedBoundingBox3D.create(pt([51,51,2]),vec(1,1,0),vec(-1,1,0),5.1*2**.5,10,1)))
 join(angle,rib)
 for k in (0,1):
  q=[35,35,9.5];q[k]=-1
  bore(angle,q,k,7,2.3)
  q[k]=2.5;q[2]+=2.3/2**.5
  sub(angle,m.createBox(C.OrientedBoundingBox3D.create(pt(q),vec(k,1-k,1),vec(k,1-k,-1),.23,.23,.7)))
  q=[46,46,19];q[k]=2.5
  sub(angle,m.createBox(C.OrientedBoundingBox3D.create(pt(q),vec(k,1-k,1),vec(k,1-k,-1),.3*2**.5,1,.7)))
 def placement(k,X,Y,Z,D,H):
  u=vec(0,-Y,0)
  v=vec(-X,0,0) if k==1 else vec(0,0,-Z)
  w=u.crossProduct(v)
  p=[245*X if k else 255*X,(D if Y>0 else 0)-20*Y,(H if Z>0 else 0)-(10 if k else 20)*Z]
  if k==2:p=[255*X,(D if Y>0 else 0)-10*Y,(H if Z>0 else 0)-20*Z]
  if k==3:p=[255*X,(D if Y>0 else 0)-10*Y,H/2-10*Z]
  tr=C.Matrix3D.create()
  tr.setWithCoordinateSystem(pt([x-9.5*n for x,n in zip(p,w.asArray())]),u,v,w)
  return tr
 for k in (0,1,2,3):
  for X in (-1,1):
   for Y in (-1,1):
    for Z in (-1,1):
     b=m.copy(angle)
     assert m.transform(b,placement(k,X,Y,Z,0,0))
     c=comp('F03 Inside 46')
     b=base(c,b)
     if k==3:move(c,b,'0 mm','RackDepth - RearInset' if Y==1 else 'FrontAxis','PostLength / 2 + 20 mm')
     elif k==2:move(c,b,'0 mm','RackDepth - RearInset' if Y==1 else 'FrontAxis','PostLength + 40 mm' if Z==1 else '0 mm')
     elif Y==1 or Z==1:move(c,b,'0 mm','RackDepth' if Y==1 else '0 mm','PostLength + 40 mm' if Z==1 else '0 mm')
 for z in ['10 mm','PostLength + 30 mm']:
  for y in ['FrontAxis + 25 mm','RackDepth - RearInset - 25 mm']:
   beam('Deck 490',0,'490 mm','-245 mm',y,z)
 foot=box([-24,-36,-11],[48,72,11])
 for y in [-36,36]:
  join(foot,m.createCylinderOrCone(pt([0,y,-11]),2.4,pt([0,y,0]),2.4))
 for y in [-18,18]:
  bore(foot,[0,y,-12],2,13,2.3)
  bore(foot,[0,y,-12],2,5,5)
 bore(foot,[0,0,-12],2,13,3)
 for x in ['-255 mm','255 mm']:
  for y in ['FrontAxis','RackDepth - RearInset']:
   c=comp('Foot 120')
   move(c,base(c,m.copy(foot)),x,y,'0 mm')
 nut=box([-3,-3.6,-3.5],[12,7.2,2.9])
 bore(nut,[0,0,-4],2,5,1.65)
 def place(b,p,z,x):
  v=vec(*z);w=vec(*x)
  t=C.Matrix3D.create();t.setWithCoordinateSystem(pt(p),w,v.crossProduct(w),v)
  b=m.copy(b);assert m.transform(b,t);return b
 def cyl(z,h,R,R2=None):
  return m.createCylinderOrCone(pt([0,0,z]),R/10,pt([0,0,z+h]),(R2 or R)/10)
 def join(b,t):assert m.booleanOperation(b,t,F.BooleanTypes.UnionBooleanType)
 def screw(M,L):
  big=M==5
  rad,h,key=(4.75,2.75,3) if big else (3.8,2.2,2.5)
  b=cyl(-L,L,2.08 if big else 1.64)
  join(b,cyl(0,.35,rad));join(b,cyl(.35,h-.35,rad,key*.85))
  import math
  # three intersecting strips form the hex socket
  tool=box([-key/2,-5,h-1.4],[key,10,2])
  for i in [1,2]:
   t=box([-key/2,-5,h-1.4],[key,10,2])
   tr=C.Matrix3D.create();tr.setToRotation(i*math.pi/3,vec(0,0,1),pt([0,0,0]));m.transform(t,tr)
   assert m.booleanOperation(tool,t,F.BooleanTypes.IntersectionBooleanType)
  sub(b,tool)
  return b
 parts={'M5x16':screw(5,16),'M4x10':screw(4,10),'M4x12':screw(4,12),'M4x8':screw(4,8),'S5ISMONM4G':nut}
 for n,t,R,h in [('DIN125 M4',.8,4.5,2.15),('DIN988 020',.2,5,2.5),('DIN988 025',.25,5,2.5)]:
  b=cyl(0,t,R);bore(b,[0,0,-1],2,3,h);parts[n]=b
 jobs=[]
 def add(n,p,z,x,t=0):
  loc=[i+j*t for i,j in zip(p,z)]
  jobs.append((n,loc,z,x,place(parts[n],loc,z,x)))
 def pair(n,p,z,x,t):
  add(n,p,z,x,t)
  add('S5ISMONM4G',p,z,x,-1.2)
 for k in range(4):
  for X in [-1,1]:
   for Y in [-1,1]:
    for Z in [-1,1]:
     tr=placement(k,X,Y,Z,547 if k>=2 else 630,760)
     if k>=2 and Y<0:tr.translation=vec(tr.translation.x,tr.translation.y+8,tr.translation.z)
     for axis in (0,1):
      q=[35,35,9.5];q[axis]=0
      p=pt(q);p.transformBy(tr)
      z,x=vec(1-axis,axis,0),vec(axis,1-axis,0)
      z.transformBy(tr);x.transformBy(tr)
      pair('M4x10',[v*10 for v in p.asArray()],z.asArray(),x.asArray(),5)
 for X in [-1,1]:
  for y in [80,547]:
   for v in (y-18,y+18):pair('M4x12',[X*255,v,0],[0,0,-1],[0,1,0],7)
   for i in [1,7,14]:
    p=[X*245,y,22.8+23.83+44.45*i];z=[-X,0,0];x=[0,0,1]
    pair('M4x8',p,z,x,3.25)
    for n,t in [('DIN988 020',0),('DIN988 025',.2),('DIN125 M4',2.45)]:add(n,p,z,x,t)
  for Z in [-1,1]:
   for y in [10,80,547,620]:add('M5x16',[X*255,y,380+360*Z],[0,0,Z],[0,1,0],1.8)
   for y in [10,105,522,620]:add('M5x16',[X*245,y,380+370*Z],[X,0,0],[0,1,0],1.8)
  for Y in [-1,1]:add('M5x16',[X*255,537 if Y==1 else 90,380],[0,Y,0],[0,0,1],1.8)
 defs={}
 for n,p,z,x,b in jobs:
  tr=C.Matrix3D.create()
  v=vec(*z);w=vec(*x)
  tr.setWithCoordinateSystem(pt(p),w,v.crossProduct(w),v)
  if n in defs:r.occurrences.addExistingComponent(defs[n],tr)
  else:
   c=r.occurrences.addNewComponent(tr).component
   c.name=n
   f=c.features.baseFeatures.add();f.startEdit()
   c.bRepBodies.add(parts[n],f);f.finishEdit()
   defs[n]=c
 print(r.occurrences.count)
 def put(name,b):
  c=r.occurrences.addNewComponent(C.Matrix3D.create()).component;c.name=name
  f=c.features.baseFeatures.add();f.startEdit();c.bRepBodies.add(b,f);f.finishEdit()
 for X in [-1,1]:
  for Z in [-1,1]:
   u=vec(-X,0,0);v=vec(0,0,-Z);w=u.crossProduct(v)
   p=[245*X,620,380+360*Z]
   tr=C.Matrix3D.create()
   tr.setWithCoordinateSystem(pt([x-9.5*n for x,n in zip(p,w.asArray())]),u,v,w)
   b=m.copy(angle);assert m.transform(b,tr)
   put('Inside46 Rear',b)
   for normal,axis in [(u,v),(v,u)]:
    for label,t in [('M4x10',5),('S5ISMONM4G',-1.2)]:
     c=next(o.component for o in r.occurrences if o.component.name==label)
     pos=pt([x+35*i+t*j for x,i,j in zip(p,axis.asArray(),normal.asArray())])
     tr=C.Matrix3D.create();tr.setWithCoordinateSystem(pos,axis,normal.crossProduct(axis),normal)
     r.occurrences.addExistingComponent(c,tr)
 a.activeViewport.fit()
 assert r.occurrences.count==322
 a.activeViewport.fit()
