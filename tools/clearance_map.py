# Map how far every case part hangs below the bottom panel (after removing the feet) and write
# build/clearance_map.png: white = flush, blue->red = 0..25 mm deep. Foot footprints outlined in black.
# This is what set the insert's 11 mm extension top (rear dust filter hangs 9.5 mm) and the 30 mm castor drop.
# Run: FreeCADCmd tools/clearance_map.py
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import FreeCAD, MeshPart, numpy as np, zlib, struct
from common import CASE_DOC, BUILD, ALU_FEET, REMOVED, global_shapes
doc = FreeCAD.openDocument(CASE_DOC)
X0, X1, Z0, Z1, R = -150, 150, -330, 375, 0.5
nx, nz = int((X1 - X0) / R), int((Z1 - Z0) / R)
H = np.zeros(nx * nz)
for label, s in global_shapes(doc):
    if label in ALU_FEET + REMOVED or s.BoundBox.YMin > -0.05: continue
    m = MeshPart.meshFromShape(Shape=s, LinearDeflection=0.1, AngularDeflection=0.3)
    Vt = np.array([[p.x, p.y, p.z] for p in m.Topology[0]]); T = np.array(m.Topology[1])
    A, B, C = Vt[T[:, 0]], Vt[T[:, 1]], Vt[T[:, 2]]
    e = np.max([np.linalg.norm(B - A, axis=1), np.linalg.norm(C - A, axis=1), np.linalg.norm(C - B, axis=1)], axis=0)
    ns = np.minimum((e / 0.25).astype(int) + 2, 400)
    for n in np.unique(ns):   # sample each triangle densely, keep the lowest point per grid cell
        sel = np.where(ns == n)[0]
        a, b = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n)); k = (a + b) <= 1; a, b = a[k], b[k]
        q = (A[sel][:, None, :] + a[None, :, None] * (B - A)[sel][:, None, :] + b[None, :, None] * (C - A)[sel][:, None, :]).reshape(-1, 3)
        q = q[q[:, 1] < -0.05]
        ix = ((q[:, 0] - X0) / R).astype(int); iz = ((q[:, 2] - Z0) / R).astype(int)
        ok = (ix >= 0) & (ix < nx) & (iz >= 0) & (iz < nz)
        np.minimum.at(H, ix[ok] * nz + iz[ok], q[ok, 1])
H = H.reshape(nx, nz); D = -H
img = np.full(H.shape + (3,), 255, np.uint8); d = np.clip(D / 25, 0, 1); m = D > 0.05
img[m, 0] = (255 * d[m]).astype(np.uint8); img[m, 1] = (80 * (1 - d[m])).astype(np.uint8); img[m, 2] = (255 * (1 - d[m])).astype(np.uint8)
ix = lambda x: int((x - X0) / R); iz = lambda z: int((z - Z0) / R)
for (a, b, c, dd) in [(-139.5, -111, -313, -187.5), (111, 139.5, -313, -187.5), (-139.5, -111, 217.5, 343), (111, 139.5, 217.5, 343)]:
    img[ix(a):ix(b), iz(c)] = 0; img[ix(a):ix(b), iz(dd) - 1] = 0; img[ix(a), iz(c):iz(dd)] = 0; img[ix(b) - 1, iz(c):iz(dd)] = 0
im = img.transpose(1, 0, 2)[::-1]   # top-down view from below the case, front at the top
h, w, _ = im.shape
raw = b"".join(b"\x00" + im[r].tobytes() for r in range(h))
ch = lambda t, dat: struct.pack(">I", len(dat)) + t + dat + struct.pack(">I", zlib.crc32(t + dat) & 0xffffffff)
open(os.path.join(BUILD, "clearance_map.png"), "wb").write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw)) + ch(b"IEND", b""))
print("wrote build/clearance_map.png")
