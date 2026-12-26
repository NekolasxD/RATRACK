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
 import os
 directory=os.path.dirname(__file__)
 def join(b,t):assert m.booleanOperation(b,t,F.BooleanTypes.UnionBooleanType)
 # X along extrusion. Print flat with open channel up.
 for name,holes,marks in [('A',[10,80],1),('B',[10,105],2),('C',[10,83],3),('D',[10,108],4),('M',[25],0),('T',[10],5)]:
  L=50 if not marks else max(holes[-1]+12,42)
  b=box([0,0,0],[L,30.4,10])
  for y in [0,25.4]:
   join(b,box([0,y,10],[L,5,14]))
   if not marks:sub(b,box([24.5,y-1,12],[1,7,13]))
  if marks:
   join(b,box([-5,0,0],[5,30.4,24]))
   for i in range(marks):sub(b,box([3+6*i,-1,20],[3,7,5]))
  for x in holes:bore(b,[x,15.2,-1],2,12,2.1)
  c=r.occurrences.addNewComponent(C.Matrix3D.create()).component
  c.name='Guide '+name
  f=c.features.baseFeatures.add();f.startEdit();c.bRepBodies.add(b,f);f.finishEdit()
  e=d.exportManager
  o=e.createSTLExportOptions(c,os.path.join(directory,name+'.stl'))
  o.sendToPrintUtility=False
  o.meshRefinement=F.MeshRefinementSettings.MeshRefinementHigh
  assert e.execute(o)
  assert e.execute(e.createSTEPExportOptions(os.path.join(directory,name+'.step'),c))
 print('6 guides')
