from collections import Counter
import struct
from pathlib import Path
root = Path(__file__).parent
for path in sorted(root.glob("*/*.stl")):
    data = path.read_bytes()
    assert len(data) == 84 + 50 * struct.unpack_from("<I",data,80)[0]
    edges = Counter()
    pts = set()
    for i in range(84,len(data),50):
        tri = [struct.unpack_from("<3f",data,i+j) for j in (12,24,36)]
        pts.update(tri)
        for a,b in zip(tri,tri[1:]+tri[:1]):
            edges[tuple(sorted((a,b)))] += 1
    assert set(edges.values()) == {2}, path
    if path.parent.name == "jigs":
        holes = dict(A=[10,80],B=[10,105],C=[10,83],D=[10,108],M=[25],T=[10])[path.stem]
        for x in holes:
            for z in [0,10]:
                assert sum(abs((a-x)**2+(b-15.2)**2-2.1**2)<.002 and abs(c-z)<.001 for a,b,c in pts)>20,path
    print(path.name,len(pts))
