"""Photo reconstruction, not a dimensioned OEM drawing.
Run with: uv run --with manifold3d --with trimesh --with shapely --with numpy --with scipy selector.py [overall_length_mm]
Coordinates below are proportional image units; exported STL units are mm.
"""
import sys, math
from pathlib import Path
import numpy as np, trimesh
from shapely.geometry import Polygon, LineString, box
from shapely.geometry.polygon import orient
from manifold3d import CrossSection as CS, Manifold as M
L=float(sys.argv[1]) if len(sys.argv)>1 else 63.0
assert L>0
s=L/932
# Top outline digitized from the flat face. Rounded shoulder and loop ends.
def arc(cx,cy,r,a,b,n=20):
 return [(cx+r*math.cos(math.radians(t)),cy+r*math.sin(math.radians(t))) for t in np.linspace(a,b,n)]
p=Polygon([(0,170),(0,88),(72,16),(84,7),(97,2),(113,0),(665,0)]+arc(665,67,67,-90,0)+[(732,111)]+arc(784,111,52,180,90)+[(879,163)]+arc(879,216,53,-90,90)+[(140,269),(140,390),(0,390)])
def slot(x1,x2,y,r):return LineString([(x1,y),(x2,y)]).buffer(r,quad_segs=28)
face=p-slot(117,662,69,36)-slot(333,875,216,25)
def section(g):
 g=orient(g,sign=1); return CS([list(r.coords)[:-1] for r in [g.exterior,*g.interiors]])
def solid(g,z0,z1):return section(g).extrude(z1-z0).translate((0,0,z0))
plate=solid(face,0,33)
# Cam roofs: sweep a side silhouette across each loop, then trim to its rails.
def track(foot,stations):
 mask=solid(face.buffer(-0.8).intersection(foot),32,180)
 prof=Polygon([(stations[0][0],30),(stations[-1][0],30)]+stations[::-1]); return mask ^ section(prof).extrude(500).rotate((90,0,0)).translate((0,450,0))
short=track(slot(117,662,69,68),[(55,132),(179,132),(204,146),(353,34)])
long=track(slot(333,879,216,53),[(360,33),(380,33),(472,56),(565,33),(588,33),(667,74),(685,64),(764,107),(783,98),(861,139),(890,127),(934,127)])
# Backside mounting block: two projecting cheeks around an open recess.
block=solid(box(0,170,140,390),-100,1)
pocket=solid(box(-2,168,311,312),-43,0) # side-entry slot below plate; leaves lower lip and outer web
bore=M.cylinder(125,23,23,64).translate((68,244,-101)) # assumed blind
part=(plate+short+long+block-pocket-bore).scale((s,s,s)).translate((0,0,100*s))
mesh=part.simplify(0.003).to_mesh(); out=trimesh.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts,process=True); path=Path(__file__).with_name('chime-selector-r2.stl');out.export(path)
check=trimesh.load_mesh(path);assert check.is_volume and check.body_count==1
print(path, 'one watertight solid; dimensions mm:',check.extents.round(2))
