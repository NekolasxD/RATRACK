import vtk as v, numpy as np,pickle
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
from pathlib import Path
out=Path('renders.tmp');out.mkdir(exist_ok=True)
meshes=pickle.load(open('mesh.tmp','rb'))
R=v.vtkRenderer();W=v.vtkRenderWindow();W.SetOffScreenRendering(1);W.AddRenderer(R);W.SetMultiSamples(4)
R.SetBackground(1,1,1)
orange='ff5023';navy='294458';pale='a2b3bf';teal='078c94';gold='f9a520'
def draw(name,ids,hot=(),eye=(.62,-1,.46),zoom=None,offset={},size=(1560,1110),up=(0,0,1),colors={}):
 R.RemoveAllViewProps();W.SetSize(*size)
 pts=[]
 for i in ids:
  q,t=meshes[i];q=q+offset.get(i,0);pts.append(q)
  p=v.vtkPoints();p.SetData(numpy_to_vtk(q,deep=True))
  c=v.vtkCellArray();c.SetData(3,numpy_to_vtkIdTypeArray(t.astype(np.int64).ravel(),deep=True))
  pd=v.vtkPolyData();pd.SetPoints(p);pd.SetPolys(c)
  m=v.vtkPolyDataMapper();m.SetInputData(pd)
  a=v.vtkActor();a.SetMapper(m);pr=a.GetProperty()
  col=colors.get(i,orange if i in hot else navy if i in rails or i in feet else teal if i in brackets else pale)
  pr.SetColor(*[x/255 for x in bytes.fromhex(col)]);pr.SetAmbient(.32);pr.SetDiffuse(.72);pr.SetSpecular(.12);pr.SetSpecularPower(23)
  R.AddActor(a)
 q=np.vstack(pts);e=np.array(eye)/np.linalg.norm(eye);x=np.cross(up,e);x=x/np.linalg.norm(x);y=np.cross(e,x)
 B=np.stack([x,y,e]);d=q@B.T
 mid=(d.max(0)+d.min(0))/2@B;w,h,_=np.ptp(d,axis=0)
 scale=max(w*size[1]/size[0],h)*.54
 if zoom:mid,scale=zoom
 cam=R.GetActiveCamera();cam.ParallelProjectionOn();cam.SetPosition(*(mid+e*3500));cam.SetFocalPoint(*mid);cam.SetViewUp(*up);cam.SetParallelScale(scale)
 R.ResetCameraClippingRange();W.Render()
 f=v.vtkWindowToImageFilter();f.SetInput(W);f.Update()
 wr=v.vtkPNGWriter();wr.SetFileName(str(out/(name+'.png')));wr.SetInputConnection(f.GetOutputPort());wr.Write()
rails=[10,13,16,19];feet=list(range(58,62));brackets=list(range(22,54))+[302,307,312,317]
H=[9,12,15,18,20,21]+list(range(46,54))
S=H+[0,1,4,5]+list(range(38,46))
I=S+[54,55,56,57]
P=I+[8,11,14,17]+list(range(22,30))
F=P+[2,3,6,7]+list(range(30,38))
B=F+brackets[-4:]
allparts=list(range(322))
# Fixture views in the workpiece coordinate system, in millimetres.
def fixtures():
 original=meshes[:]
 p,t=original[8]
 bar=(p[:,[2,0,1]]-[20,-255,10],t)
 for j,(name,holes,L) in enumerate(zip('ABCDMT',[[10,80],[10,105],[10,83],[10,108],[25],[10]],[155,155,155,155,112,96])):
  q,t=original[322+j]
  top=name in 'AC'
  sign=-1 if name in 'CD' else 1
  def fit(q):
   x,y,z=q.T
   x=x*sign
   if top:return np.column_stack((x,15.2-y,20-z))
   return np.column_stack((x,z-20,15.2-y))
  a,b=bar
  meshes[0]=(a-[360 if name=='M' else 720 if sign<0 else 0,0,0],b)
  meshes[1]=(fit(q),t)
  eye=np.array([-.29*sign,-1,.78])
  mid=np.array([sign*(L*.5-6) if name!='M' else 25, -4,4])
  scale=max(39,L/4)
  ids=[0,1]
  if name=='M':
   meshes[2]=(np.array([[x,y,z] for x in [24.65,25.35] for y,z in [(-10.1,10.25),(10.1,10.25)] ]),np.array([[0,1,2],[1,2,3]]))
   ids.append(2)
  draw('fit'+name,ids,[1],eye=eye,zoom=(mid,scale),size=(1440,600),colors={0:navy,2:gold})
  e=eye/np.linalg.norm(eye);u=np.cross([0,0,1],e);u/=np.linalg.norm(u);v1=np.cross(e,u)
  uv=(fit(np.array([[h,15.2,0] for h in holes]))-mid)@np.stack([u,-v1]).T*100/scale+[240,100]
  print(name,uv.round(1).tolist())
 meshes[:]=original
fixtures()

draw('cover',allparts,brackets,size=(1580,1660),colors={i:navy for i in range(22) if i not in rails})
draw('jig',[322,323,324,325],(322,324),eye=(.38,-1,1.35),offset={i:[0,(325-i)*39,0] for i in range(322,326)},colors={323:teal,325:teal})
draw('M',[326],[326],eye=(.4,-1,.8))
draw('H',[9,12,20], [20],eye=(1,-.15,.18))
draw('mid',[9,12,20,46,47,48,49],[46,47,48,49],eye=(1,-.4,.22),zoom=([-255,115,380],94))
draw('side',[i for i in S if i in [9,12,20,0,4,38,39,40,41,46,47,48,49]],[0,4,38,39,40,41],eye=(1,-.25,.25))
draw('inner',I,I[len(S):],eye=(.7,-1,.8))
draw('posts',P,P[len(I):])
draw('end',F,F[len(P):],eye=(.45,-1,.72))
draw('rear',B,brackets[-4:],eye=(-.18,1,.2))
draw('rearzoom',B,brackets[-4:],eye=(.4,-1,.45),zoom=([-221,620,42],85))
draw('feet',B+feet,feet,eye=(.6,-1,-1))
draw('foot',[0,58,190,192],[58],eye=(1,-.4,-1),zoom=([-255,80,0],64))
draw('rails',B+feet+rails,rails)
draw('done',allparts,brackets)
draw('l',[22,62,63,64,65],[22],eye=(1,.55,.42),offset={62:[0,14,0],63:[0,-12,0],64:[0,0,14],65:[0,0,-12]},colors={62:navy,64:navy,63:teal,65:teal})
draw('joint',[9,20,244],[244],eye=(.9,-.35,.55),zoom=([-255,90,380],55))
draw('parts',[22,58],[22],eye=(1,-.38,.55),offset={22:[65,40,-20]})
for i in [22,58,62,63,190,194,196,197,198,244,326]:
 draw(str(i),[i],[i],eye=(.7,-1,.62),size=(410,310),colors={i:orange if i in [22,58,326] else navy})

draw('hidden',[9,20,244],[244],eye=(1,-.38,.35),zoom=([-255,115,380],54),offset={20:[0,54,0],244:[0,32,0]},colors={20:teal})
draw('edge',[9,20,244],[244],eye=(-.7,.45,.4),zoom=([-255,110,380],60),offset={20:[0,52,0],244:[0,25,0]})
draw('stack',[9,10,194,195,196,197,198],[10],eye=(.34,-1,.3),zoom=([-210,80,91],57),offset={10:[41,0,0],194:[88,0,0],195:[10,0,0],196:[20,0,0],197:[30,0,0],198:[64,0,0]},colors={194:navy,195:navy,196:teal,197:teal,198:navy})
draw('deck',F,range(30,38),eye=(.15,-.5,1.8),zoom=([-196,67,10],122))
draw('guide',[322],[322],eye=(.2,-1,.65))
draw('nut',[9,63],[63],eye=(.8,-1,.5),zoom=([-248,68,310],45),offset={63:[35,65,252]})
