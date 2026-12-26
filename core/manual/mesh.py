from pathlib import Path
import numpy as np
from OCP.STEPControl import STEPControl_Reader
from OCP.TopAbs import TopAbs_SOLID,TopAbs_FACE,TopAbs_REVERSED
from OCP.TopoDS import TopoDS
from OCP.TopExp import TopExp_Explorer
from OCP.TopLoc import TopLoc_Location
from OCP.BRep import BRep_Tool
from OCP.BRepMesh import BRepMesh_IncrementalMesh
def read(file):
 r=STEPControl_Reader();r.ReadFile(str(file));r.TransferRoots();s=r.OneShape()
 BRepMesh_IncrementalMesh(s,.12,False,.35,True)
 solids=TopExp_Explorer(s,TopAbs_SOLID)
 while solids.More():
  e=TopExp_Explorer(solids.Current(),TopAbs_FACE)
  v=[];t=[]
  while e.More():
   f=TopoDS.Face(e.Current());loc=TopLoc_Location()
   g=BRep_Tool.Triangulation_s(f,loc);tr=loc.Transformation()
   n=len(v)-1
   for i in range(1,g.NbNodes()+1):v.append(g.Node(i).Transformed(tr).Coord())
   for i in range(1,g.NbTriangles()+1):
    a,b,c=g.Triangle(i).Get()
    if f.Orientation()==TopAbs_REVERSED:b,c=c,b
    t.append((a+n,b+n,c+n))
   e.Next()
  yield np.array(v),np.array(t)
  solids.Next()
if __name__=='__main__':
 import pickle
 meshes=list(read('core/RATRACK.step'))
 print(len(meshes))
 for f in 'ABCDMT':meshes.extend(read('core/jigs/'+f+'.step'))
 with open('mesh.tmp','wb') as out:pickle.dump(meshes,out)
 with open('dims.tmp','w') as out:
  for i,(v,t) in enumerate(meshes):
   print(i,*np.round((v.min(0)+v.max(0))/2,1),'/',*np.round(np.ptp(v,axis=0),1),file=out)
