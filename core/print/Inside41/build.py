from OCP.gp import gp_Pnt,gp_Vec,gp_Dir,gp_Ax2
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon,BRepBuilderAPI_MakeFace
from OCP.BRepPrimAPI import BRepPrimAPI_MakePrism,BRepPrimAPI_MakeCylinder
from OCP.BRepAlgoAPI import BRepAlgoAPI_Fuse,BRepAlgoAPI_Cut
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from pathlib import Path
out=Path(__file__).parent
def prism(points,vec):
 w=BRepBuilderAPI_MakePolygon()
 for p in points:w.Add(gp_Pnt(*p))
 w.Close()
 return BRepPrimAPI_MakePrism(BRepBuilderAPI_MakeFace(w.Wire()).Face(),gp_Vec(*vec)).Shape()
def flat(ps,h):return prism([(x,y,0) for x,y in ps],(0,0,h))
def add(a,b):return BRepAlgoAPI_Fuse(a,b).Shape()
def cut(a,b):return BRepAlgoAPI_Cut(a,b).Shape()
# Outside faces on X=0 and Y=0, both hole centres on the profile centreline
H=12.6
s=flat([(0,0),(41,0),(41,5),(5,41),(0,41)],1.44)
s=cut(s,flat([(4,4),(36,4),(4,36)],2))
for a in [0,1]:
 def pt(x,y,z):return (x,y,z) if a else (y,x,z)
 vec=pt(0,1,0)
 def side(ps,width):return prism([pt(x,0,z) for x,z in ps],pt(0,width,0))
 s=add(s,side([(0,0),(39,0),(39,H),(29,H),(23,7.4),(0,7.4)],1.65))
 s=add(s,side([(29,0),(41,0),(41,H-2),(39,H),(29,H)],5))
 z=H/2
 s=cut(s,BRepPrimAPI_MakeCylinder(gp_Ax2(gp_Pnt(*pt(35,-1,z)),gp_Dir(*vec)),2.3,7).Shape())
 s=cut(s,side([(32.7,z),(37.3,z),(35,z+3.253)],7))
u=ShapeUpgrade_UnifySameDomain(s,True,True,False);u.Build();s=u.Shape()
assert BRepCheck_Analyzer(s).IsValid()
w=STEPControl_Writer();w.Transfer(s,STEPControl_AsIs);w.Write(str(out/'Inside41.step'))
BRepMesh_IncrementalMesh(s,.02,False,.14,True)
w=StlAPI_Writer();w.ASCIIMode=False;w.Write(s,str(out/'Inside41.stl'))
