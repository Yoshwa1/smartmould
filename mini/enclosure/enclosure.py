"""Mini PA12 enclosure in millimetres. XY follows the PCB top-side drawing."""
from itertools import combinations
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import Manifold


def box(x, y, z, length, width, height):
    return Manifold.cube((length, width, height)).translate((x, y, z))


# Keep the original component datums relative to their supporting surfaces.
wall = 1.20
floor = wall
cover_bottom = floor + 4.75
cover_top = cover_bottom + wall
board_z = cover_top + 2.0
seam = board_z - 1.15
roof = board_z + 6.47
top = roof + wall
inner_left, inner_right = -.15, 47.22
inner_front, inner_back = -.75, 20.85
# The end walls house the tongue pockets and retain a solid outer skin.
end_wall = 2.55
left, right = inner_left - end_wall, inner_right + end_wall
front, back = inner_front - wall, inner_back + wall


def slab(z, height):
    return box(left, front, z, right-left, back-front, height)


def cavity(z, height):
    return box(inner_left, inner_front, z, inner_right-inner_left,
               inner_back-inner_front, height)


tray = slab(0, seam) - cavity(floor, seam)
for x in (18.0, 46.35):
    for y in (4.8, 12.0):
        tray += box(x, y, floor, 1.15, 3.73, cover_bottom-floor)

# Broad rails support only the adapter edges. Leave its populated face clear.
for y in (.30, 11.95):
    tray += box(.20, y, floor, 17.45, 1.15, .35)
for x in (-.95, 17.75):
    tray += box(x, .12, floor, 1.15, 13.45, 1.65)
for y in (-.85, 13.51):
    tray += box(.10, y, floor, 17.75, 1.15, 1.65)
for y in (-.90, 19.8):
    tray += box(.58, y, floor, 1.20, 1.15, cover_bottom-floor)

cover = box(.55, -.54, cover_bottom, 46.40, 21.18, wall)
# Open the wire notch through the full plate thickness.
cover -= box(0, 1, cover_bottom-.1, 6.30, 12.2, wall+.2)
for x in (5, 22, 39):
    for y in (-.54, 19.49):
        cover += box(x, y, cover_top-.01, 1.60, 1.15, board_z-cover_top+.01)
for x in (7.3, 12.3):
    for y in (-.65, 13.10):
        cover += box(x, y, floor+2.15, 1.20, 1.15, cover_bottom-floor-2.15+.01)

lid = slab(seam, top-seam) - cavity(seam-.1, roof-seam+.1)
# Capture the PCB with the same side clearance and top ledge as the control lid.
for y0, y1 in [(inner_front, -.17), (20.27, inner_back)]:
    lid += box(left, y0, board_z, 41.34-left, y1-y0, 1.77)
for y0, y1 in [(inner_front, .32), (19.78, inner_back)]:
    lid += box(left, y0, board_z+1.77, 41.34-left, y1-y0, roof-board_z-1.77)
# USB opening, with clearance for the cable shoulder in the thicker end wall.
lid -= box(left-.1, 3.85, board_z-.10, end_wall+1.4, 11.10, 5.65)
lid -= box(left-.1, 2.65, board_z-.10, end_wall-wall+.1, 13.50, 6.25)

# Cut through the complete roof. Each vent has at least 1.2 mm of material
# between it and the next opening. Keep the LED aperture at its original datum.
for x in (.8, 2.7):
    lid -= box(x, .85, roof-.1, .7, 2.85, wall+.2)
lid -= box(5.1, 1.1, roof-.1, 1.8, 1.8, wall+.2)
# Lengthen the flexure to compensate for the thicker roof. Keep the original
# switch contact height and the 0.60 mm powder-clearance slots on three sides.
for x in (8.41, 12.35):
    lid -= box(x, 2.11, roof-.1, .60, 10.60, wall+.2)
lid -= box(8.41, 2.11, roof-.1, 4.54, .60, wall+.2)
lid += box(10.1, 3.4, roof-.42, 1.20, 1.20, .43)

# End tongues deflect into the cavity during assembly. A ramp on each hook
# leads into a through-window; the lip above the window retains the lid.
for rear in (False, True):
    def end_box(inset, y, z, depth, width, height):
        x = right-inset-depth if rear else left+inset
        return box(x, y, z, depth, width, height)
    for y in (1.10, 16.60):
        tray -= end_box(1.20, y-.25, seam-4.85, 1.55, 2.90, 4.95)
        tray -= end_box(-.1, y-.25, seam-4.65, 1.65, 2.90, 2.0)
        lid += end_box(1.40, y, seam-4.35, 1.10, 2.40, 4.45)
        ramp_tip = end_box(1.39, y, seam-4.35, .16, 2.40, .15)
        ramp_top = end_box(.85, y, seam-3.88, .70, 2.40, 1.05)
        lid += Manifold.batch_hull([ramp_tip, ramp_top])

parts = {'Tray':tray, 'Battery-cover':cover, 'Lid':lid}
adapter = box(.45,.3,floor+.35,17,13,1.60) + box(.85,.70,floor+1.95,16.2,12.2,1.65)
plug = box(2,14.8,floor+.05,14.5,5.9,4.2)
pack = box(19.20,-.45,floor,27,21,4.3)
board = box(0,0,board_z,41,20.1,1.6)
solids = dict(parts, adapter=adapter, connector=plug, pack=pack, board=board)
for (a, first),(b, second) in combinations(solids.items(),2):
    assert (first ^ second).volume()<.001, (a,b)
out = Path(__file__).resolve().parent / 'print'
for name, solid in parts.items():
    assert len(solid.decompose()) == 1, name
    raw = solid.mirror((0,1,0)).to_mesh()
    mesh = trimesh.Trimesh(raw.vert_properties[:,:3], raw.tri_verts)
    assert mesh.is_watertight and mesh.is_volume, name
    mesh.export(out / (name+'.stl'))
assembly = trimesh.util.concatenate([trimesh.load_mesh(out/(n+'.stl')) for n in parts])
assert np.allclose(assembly.extents, [right-left,back-front,top], atol=.001)
print('Assembly bounds (mm):', assembly.extents.round(2))
