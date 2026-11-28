#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
make_mesh.py
========================================================================
Write a Fluent 2D ASCII mesh (.msh) for the SDP2 double-pipe heat
exchanger, directly, with no Workbench, no DesignModeler and no clicking.

  Project : Experimental and Numerical Investigation of Nanofluid Heat
            Transfer Enhancement in a Double-Pipe Heat Exchanger
            Senior Design Project 2, Yanbu Industrial College
  Written : 21 September 2026, Windows workstation, Stage 2
  Status   : see RESULTS_TO_BRING_BACK/02_GEOMETRY_AND_MESH_AS_BUILT.md

WHY THIS EXISTS
  The domain is a rectangle 1800 mm long by 39-40 mm tall, cut into three
  horizontal strips, carrying a structured mapped quadrilateral grid.
  There is no CAD in it -- no curve, no fillet, no boolean. It is a
  tensor-product grid, i.e. a list of x positions crossed with a list of
  y positions. That is a thing a script writes more reliably than a
  person clicks, and it buys three things the GUI route cannot:

    1. The grid-independence study (02_GEOMETRY_AND_MESH.md section 9,
       branches A, B and C -- eight meshes) becomes a loop instead of
       eight separate meshing sessions.
    2. Element and node counts are exact by construction. Grid A3 is
       1150 x 140 = 161 000 elements and 1151 x 141 = 162 291 nodes,
       which are Alhulaifi's published numbers exactly.
    3. The fluid-solid interfaces are conformal BY CONSTRUCTION, because
       the cells either side share the same node objects. The number-one
       silent failure of this model -- copper that conducts nothing
       because topology was not shared -- cannot happen here.

GEOMETRY  (02_GEOMETRY_AND_MESH.md section 1, MODEL_SPEC.md)
      r = 0      axis of symmetry
      0 ->  7 mm   inner fluid    (nanofluid)
      7 ->  8 mm   copper wall    SOLID -- this is what makes it conjugate
      8 -> 39/40   annulus        (hot water, counter-flow)
      axial length 1800 mm, X axial, Y radial, all of it at y >= 0.

  Counter-flow orientation, fixed here and never changed:
      left  end (x = 0)    nf_inlet    hw_outlet
      right end (x = 1800) nf_outlet   hw_inlet

UNITS
  Built in MILLIMETRES and converted to METRES on write. Fluent expects
  SI. Getting this wrong gives a heat exchanger 1.8 mm long that still
  converges.

USAGE
  python make_mesh.py --grid A10              (old name A3 still accepted)
  python make_mesh.py --list
  python make_mesh.py --all                    every grid, his 40 mm bore
  python make_mesh.py --grid A10 --bore 39     the production rig mesh

NO DEPENDENCIES beyond the Python 3 standard library.
========================================================================
"""

import argparse
import math
import os
import sys

# =======================================================================
# 1. GEOMETRY CONSTANTS -- millimetres
# =======================================================================

L_AXIAL_MM = 1800.0     # test-section length            MODEL_SPEC.md
R_INNER_MM = 7.0        # inner tube ID / 2 = 14/2       MODEL_SPEC.md
R_WALL_MM = 8.0         # inner tube OD / 2 = 16/2       MODEL_SPEC.md

# Outer pipe inner radius. TWO values on purpose -- 02_GEOMETRY_AND_MESH.md
# CONCERN C3: the reproduction cases must use HIS 80 mm bore or validation
# Step 4 is not like-for-like, and our own cases must use the measured rig
# bore. That is two geometries, not one.
R_BORE_ALHULAIFI_MM = 40.0   # his 80 mm bore / 2        Alhulaifi (2025) s2.1
R_BORE_RIG_MM = 39.0         # our 78 mm bore / 2 (nominal, as purchased)
#                              SEM2_SCOPE s6. Until measured this is a
#                              placeholder and every result built on it
#                              inherits that status.


# =======================================================================
# 2. ONE-DIMENSIONAL POINT DISTRIBUTIONS
#
#    A biased edge in ANSYS Meshing is a geometric progression. With N
#    divisions, first cell t1 and common ratio rho over a length L:
#
#        L = t1 (rho^N - 1) / (rho - 1)
#
#    and ANSYS's "Bias Factor" is the ratio of the largest element to the
#    smallest, so   BiasFactor = rho^(N-1).
#
#    This reproduces 02_GEOMETRY_AND_MESH.md section 5 exactly, so the
#    mesh this script writes is the mesh that document specifies -- it is
#    built by a different route, not to a different definition.
# =======================================================================

def distribute(length: float, n: int, bias: float = 1.0,
               mode: str = "none") -> list:
    """Return n+1 positions from 0 to `length`.

    bias : ANSYS Bias Factor, largest element / smallest element.
           1.0 means uniform.
    mode : "none"  uniform
           "start" smallest element at position 0
           "end"   smallest element at position `length`
           "both"  smallest elements at BOTH ends (symmetric)
    """
    if n < 1:
        raise ValueError("n must be >= 1")
    if mode == "none" or abs(bias - 1.0) < 1e-12:
        return [length * k / n for k in range(n + 1)]

    if mode == "both":
        # Two back-to-back halves, each biased so its small end is on the
        # outside. An odd n cannot be split evenly, and silently rounding
        # would break the "opposite edges must match" rule that mapped
        # meshing enforces, so refuse instead.
        if n % 2:
            raise ValueError("mode 'both' needs an even number of divisions")
        half = n // 2
        lo = distribute(length / 2.0, half, bias, "start")
        hi = distribute(length / 2.0, half, bias, "end")
        return lo[:-1] + [length / 2.0 + p for p in hi]

    if n == 1:
        return [0.0, length]
    rho = bias ** (1.0 / (n - 1))
    t1 = length * (rho - 1.0) / (rho ** n - 1.0)
    pts, x, t = [0.0], 0.0, t1
    for _ in range(n):
        x += t
        pts.append(x)
        t *= rho
    # Kill accumulated floating-point drift at the far end.
    pts[-1] = length
    if mode == "end":
        pts = [length - p for p in reversed(pts)]
    return pts


def first_cell(pts: list) -> float:
    return pts[1] - pts[0]


def max_cell(pts: list) -> float:
    return max(pts[k + 1] - pts[k] for k in range(len(pts) - 1))


# =======================================================================
# 3. THE GRID LADDER -- 02_GEOMETRY_AND_MESH.md section 9
#
#    Branch A  axial refinement     -- reproduces HIS study (N_r fixed 140)
#    Branch B  radial refinement    -- the branch his study did NOT have
#    Branch C  near-wall resolution -- constant cell count, only t1 moves
#
#    Each entry: (nx, (n_inner, n_copper, n_annulus), bias_inner, note)
#    The radial split 52 / 8 / 80 = 140 is section 4.3's reference mesh.
# =======================================================================

BIAS_INNER_A3 = 5.63      # -> t1 = 0.050 mm at the wall
BIAS_ANNULUS = 9.73       # -> t1 = 0.100 mm at both walls

# ---- NAMING, fixed 21 Sep 2026 (session 4, DECISIONS.md D-007) ---------
#   A01..A10  Branch A, axial refinement. The number IS his grid number in
#             Alhulaifi (2025) Table 1, so row k of our table sits beside
#             row k of his. N_r = 140 on every level, exactly as he did.
#   B070 B210 B280   Branch B, radial refinement, t1 HELD at the A10 value on
#             both walls, bias recomputed -- what 02_GEOMETRY_AND_MESH.md s8
#             prescribes ("Hold t1 fixed; recompute the bias"). B140 = A10.
#   Bb070 Bb210 Bb280  the radial meshes AS BUILT on 21 Sep (bias HELD, so t1
#             changes with N). Kept as extra evidence, not as Branch B: they
#             move count and wall resolution together.
#   C100 C025  Branch C, near-wall only, 1150 x 140. C050 = A10.
#
#   OLD NAME -> NEW NAME (the meshes are byte-identical, checked by md5):
#     A1 -> A01    A2 -> A05    A3 -> A10
#     R1 -> Bb070  R2 -> Bb210  R3 -> Bb280    Y1 -> C100   Y2 -> C025
#
#   A grid may give the bias directly (bias_in / bias_an) or ask for a first
#   cell equal to the A10 value (t1="A10"), in which case the bias is solved.
# ------------------------------------------------------------------------

OLD_NAMES = {"A1": "A01", "A2": "A05", "A3": "A10", "R1": "Bb070",
             "R2": "Bb210", "R3": "Bb280", "Y1": "C100", "Y2": "C025"}

# His Table 1: grid k has N_x = 300, 350, 450, ... 1150 and N_r = 140.
_HIS_NX = {1: 300, 2: 350, 3: 450, 4: 550, 5: 650, 6: 750, 7: 850,
           8: 950, 9: 1050, 10: 1150}

GRIDS = {}
for _k, _nx in _HIS_NX.items():
    GRIDS["A%02d" % _k] = dict(
        nx=_nx, split=(52, 8, 80), bias_in=BIAS_INNER_A3, bias_an=BIAS_ANNULUS,
        branch="A", note="Branch A, his grid %d (%d el)%s"
        % (_k, _nx * 140, " -- THE REFERENCE MESH" if _k == 10 else ""))
GRIDS.update({
    # ---- Branch B: radial refinement, t1 held (the spec) ----------------
    "B070": dict(nx=1150, split=(26, 4, 40), t1="A10", branch="B",
                 note="Branch B, half radial, t1 held (80 500 el)"),
    "B210": dict(nx=1150, split=(78, 12, 120), t1="A10", branch="B",
                 note="Branch B, 1.5x radial, t1 held (241 500 el)"),
    "B280": dict(nx=1150, split=(104, 16, 160), t1="A10", branch="B",
                 note="Branch B, 2x radial, t1 held (322 000 el)"),
    # ---- the 21 Sep radial meshes, bias held -- extra evidence ----------
    "Bb070": dict(nx=1150, split=(26, 4, 40), bias_in=BIAS_INNER_A3,
                  bias_an=BIAS_ANNULUS, branch="Bb",
                  note="radial, BIAS held (t1 moves) -- old R1"),
    "Bb210": dict(nx=1150, split=(78, 12, 120), bias_in=BIAS_INNER_A3,
                  bias_an=BIAS_ANNULUS, branch="Bb",
                  note="radial, BIAS held (t1 moves) -- old R2"),
    "Bb280": dict(nx=1150, split=(104, 16, 160), bias_in=BIAS_INNER_A3,
                  bias_an=BIAS_ANNULUS, branch="Bb",
                  note="radial, BIAS held (t1 moves) -- old R3"),
    # ---- Branch C: near-wall only, same 1150 x 140 ----------------------
    "C100": dict(nx=1150, split=(52, 8, 80), bias_in=1.76,
                 bias_an=BIAS_ANNULUS, branch="C",
                 note="Branch C, coarse wall  t1 = 0.100 mm -- old Y1"),
    "C025": dict(nx=1150, split=(52, 8, 80), bias_in=15.65,
                 bias_an=BIAS_ANNULUS, branch="C",
                 note="Branch C, fine wall    t1 = 0.025 mm -- old Y2"),
    # ---- tiny mesh, format shakedown only -------------------------------
    "TEST": dict(nx=4, split=(2, 1, 2), bias_in=1.0, bias_an=BIAS_ANNULUS,
                 branch="-", note="4 x 5 = 20 cells. Format shakedown, not physics."),
})


def bias_for_first_cell(length: float, n: int, t1: float, mode: str) -> float:
    """Solve for the ANSYS Bias Factor that puts the first cell at t1.

    For 'end'/'start' the edge is one progression over `length`; for 'both'
    each half (length/2, n/2 divisions) is. First cell falls monotonically
    as the bias rises, so bisection on log(bias) is safe."""
    if mode == "both":
        length, n = length / 2.0, n // 2
    # 'end' is 'start' mirrored: same cell sizes, so measure it as 'start'.
    mode = "start"
    uniform = length / n
    if t1 >= uniform:
        return 1.0
    lo, hi = 0.0, math.log(1e6)
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if first_cell(distribute(length, n, math.exp(mid), mode)) > t1:
            lo = mid
        else:
            hi = mid
    return math.exp(0.5 * (lo + hi))


# =======================================================================
# 4. FLUENT MESH FILE FORMAT
#
#    A Fluent 2D ASCII .msh is a Scheme-like list of sections. The three
#    that matter:
#
#      (10 (zone first last type ND)(  x y ... ))     nodes
#      (12 (zone first last type elem))               cell zone RANGES
#      (13 (zone first last bc  ftype)( n0 n1 cr cl ))  faces
#
#    THE THINGS THAT BITE, all of them learned the hard way:
#
#    * Every index in the headers is HEXADECIMAL. The coordinates are
#      decimal. Mixing them up produces a file Fluent reads without
#      complaint and interprets as garbage.
#    * Cells are never listed. A cell exists only because faces refer to
#      it. So a cell zone is purely a CONTIGUOUS RANGE of cell ids, which
#      is why the cells below are numbered radial-block by radial-block.
#    * Face zones must also be contiguous ranges, so faces are gathered
#      per zone first and numbered afterwards.
#    * A face between two DIFFERENT cell zones must be a WALL, not an
#      interior. Fluent then creates the `-shadow` partner itself and
#      sets the thermal condition to Coupled. Declaring it interior
#      instead merges fluid and solid into one continuous medium and the
#      conjugate model is gone -- silently, with a converging run.
#    * Interior faces are grouped per cell zone. One interior zone
#      spanning two cell zones is not valid.
# =======================================================================

# Boundary-condition type codes used in the (13 ...) header.
BC_INTERIOR = 2
BC_WALL = 3
BC_PRESSURE_OUTLET = 5
BC_MASS_FLOW_INLET = 20
BC_AXIS = 37

# Cell zone type codes used in the (12 ...) header.
CELL_FLUID = 1
CELL_SOLID = 17

FACE_LINEAR = 2       # a 2D face is an edge: two nodes
ELEM_QUAD = 3         # a 2D cell is a quadrilateral


def h(n: int) -> str:
    """Hexadecimal, no 0x prefix -- the format wants bare hex."""
    return format(n, "x")


class Mesh:
    """A tensor-product 2D mesh with named zones, written as Fluent ASCII."""

    def __init__(self, xs: list, ys: list, split: tuple, bore_mm: float):
        self.xs = xs
        self.ys = ys
        self.nx = len(xs) - 1
        self.nr = len(ys) - 1
        self.split = split
        self.bore_mm = bore_mm
        n1, n2, n3 = split
        if n1 + n2 + n3 != self.nr:
            raise ValueError("radial split does not sum to the row count")
        self.j_wall_in = n1            # y = 7 mm  fluid | copper
        self.j_wall_out = n1 + n2      # y = 8 mm  copper | fluid

    # ---- ids ---------------------------------------------------------
    def node_id(self, i: int, j: int) -> int:
        """1-based. i is the axial index, j the radial index."""
        return j * (self.nx + 1) + i + 1

    def cell_id(self, i: int, j: int) -> int:
        """1-based, numbered radial-row by radial-row so that each of the
        three regions occupies one contiguous block of ids."""
        return j * self.nx + i + 1

    def region_of(self, j: int) -> str:
        if j < self.j_wall_in:
            return "fluid_inner"
        if j < self.j_wall_out:
            return "solid_copper"
        return "fluid_annulus"

    # ---- assembly ----------------------------------------------------
    def build(self):
        """Collect every face into its named zone.

        FACE ORIENTATION -- determined empirically, not from memory.

        For a directed edge n0->n1, 'left' is the side reached by rotating
        the edge direction +90 deg and 'right' by -90 deg. Faces are
        emitted as `n0 n1 c_left c_right`.

        The first attempt emitted `c_right c_left` and Fluent answered:

            WARNING: left-handed faces detected on zone 5: 0 right-handed,
                     10 left-handed
            WARNING: 20 cells with non-positive volume detected

        i.e. every face in the file was inverted. So Fluent's first cell
        slot is the cell on the LEFT of the directed edge. Swapping the
        pair fixed it, and `/mesh/check` then reported all volumes
        positive. Recorded here so nobody has to rediscover it.

        Boundary faces are flipped when needed so that the real cell always
        lands in the FIRST slot and the second is 0.
        """
        nx, nr = self.nx, self.nr
        zones = {}

        def add(zone, n0, n1, c_left, c_right):
            if c_left == 0 and c_right != 0:     # keep 0 in the second slot
                n0, n1, c_left, c_right = n1, n0, c_right, c_left
            zones.setdefault(zone, []).append((n0, n1, c_left, c_right))

        # ---- horizontal faces: constant y, spanning x[i] -> x[i+1] ----
        # Directed +x, so 'left' (+y) is the cell above and 'right' (-y)
        # the cell below.
        for j in range(nr + 1):
            for i in range(nx):
                n0 = self.node_id(i, j)
                n1 = self.node_id(i + 1, j)
                above = self.cell_id(i, j) if j < nr else 0
                below = self.cell_id(i, j - 1) if j > 0 else 0
                if j == 0:
                    zone = "axis"
                elif j == nr:
                    zone = "wall_outer_pvc"
                elif j == self.j_wall_in:
                    zone = "wall_inner_tube"
                elif j == self.j_wall_out:
                    zone = "wall_outer_tube"
                else:
                    zone = "int_" + self.region_of(j)
                add(zone, n0, n1, above, below)          # left, right

        # ---- vertical faces: constant x, spanning y[j] -> y[j+1] ------
        # Directed +y, so 'left' (-x) is the cell behind and 'right' (+x)
        # the cell ahead.
        for i in range(nx + 1):
            for j in range(nr):
                n0 = self.node_id(i, j)
                n1 = self.node_id(i, j + 1)
                ahead = self.cell_id(i, j) if i < nx else 0
                behind = self.cell_id(i - 1, j) if i > 0 else 0
                reg = self.region_of(j)
                if i == 0:
                    zone = {"fluid_inner": "nf_inlet",
                            "solid_copper": "wall_end_left",
                            "fluid_annulus": "hw_outlet"}[reg]
                elif i == nx:
                    zone = {"fluid_inner": "nf_outlet",
                            "solid_copper": "wall_end_right",
                            "fluid_annulus": "hw_inlet"}[reg]
                else:
                    zone = "int_" + reg
                add(zone, n0, n1, behind, ahead)         # left, right

        self.zones = zones
        return zones


# Face zone order in the file, with the Fluent bc code and the zone-name
# string that goes in the (45 ...) records. Order matters only for
# readability -- ids are assigned in this sequence.
FACE_ZONE_SPEC = [
    ("int_fluid_inner",   BC_INTERIOR,          "interior"),
    ("int_solid_copper",  BC_INTERIOR,          "interior"),
    ("int_fluid_annulus", BC_INTERIOR,          "interior"),
    ("axis",              BC_AXIS,              "axis"),
    ("nf_inlet",          BC_MASS_FLOW_INLET,   "mass-flow-inlet"),
    ("nf_outlet",         BC_PRESSURE_OUTLET,   "pressure-outlet"),
    ("hw_inlet",          BC_MASS_FLOW_INLET,   "mass-flow-inlet"),
    ("hw_outlet",         BC_PRESSURE_OUTLET,   "pressure-outlet"),
    ("wall_inner_tube",   BC_WALL,              "wall"),
    ("wall_outer_tube",   BC_WALL,              "wall"),
    ("wall_outer_pvc",    BC_WALL,              "wall"),
    ("wall_end_left",     BC_WALL,              "wall"),
    ("wall_end_right",    BC_WALL,              "wall"),
]


def write_msh(mesh: Mesh, path: str, title: str) -> dict:
    """Write the Fluent 2D ASCII mesh. Returns a summary dict."""
    nx, nr = mesh.nx, mesh.nr
    n_nodes = (nx + 1) * (nr + 1)
    n_cells = nx * nr
    zones = mesh.zones
    n_faces = sum(len(v) for v in zones.values())

    n1, n2, n3 = mesh.split
    cell_zones = [
        ("fluid_inner",   CELL_FLUID, 1,                    n1 * nx),
        ("solid_copper",  CELL_SOLID, n1 * nx + 1,          (n1 + n2) * nx),
        ("fluid_annulus", CELL_FLUID, (n1 + n2) * nx + 1,   nr * nx),
    ]

    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    out = []
    w = out.append

    w('(0 "%s")' % title)
    w('(0 "Written by scripts/mesh/make_mesh.py -- SDP2 Yanbu Industrial College")')
    w('(0 "Grid %d x %d = %d cells, %d nodes. Radial split %d/%d/%d.")'
      % (nx, nr, n_cells, n_nodes, n1, n2, n3))
    w('(0 "Dimensions:")')
    w("(2 2)")
    w("")

    # ---- nodes -------------------------------------------------------
    w('(0 "Nodes:")')
    w("(10 (0 1 %s 0 2))" % h(n_nodes))
    w("(10 (1 1 %s 1 2)(" % h(n_nodes))
    for j in range(nr + 1):
        y = mesh.ys[j] / 1000.0          # mm -> m
        for i in range(nx + 1):
            w("%.10e %.10e" % (mesh.xs[i] / 1000.0, y))
    w("))")
    w("")

    # ---- cell zones (ranges only; cells are implied by the faces) ----
    w('(0 "Cells:")')
    w("(12 (0 1 %s 0 0))" % h(n_cells))
    for zid, (name, ctype, first, last) in enumerate(cell_zones, start=2):
        w("(12 (%s %s %s %s %s))"
          % (h(zid), h(first), h(last), h(ctype), h(ELEM_QUAD)))
    w("")

    # ---- faces -------------------------------------------------------
    w('(0 "Faces:")')
    w("(13 (0 1 %s 0 0))" % h(n_faces))
    face_zone_ids = {}
    next_zid = 2 + len(cell_zones)
    cursor = 1
    counts = {}
    for name, bc, _ in FACE_ZONE_SPEC:
        faces = zones.get(name, [])
        counts[name] = len(faces)
        if not faces:
            continue
        zid = next_zid
        next_zid += 1
        face_zone_ids[name] = zid
        first, last = cursor, cursor + len(faces) - 1
        cursor = last + 1
        w("(13 (%s %s %s %s %s)("
          % (h(zid), h(first), h(last), h(bc), h(FACE_LINEAR)))
        for n0, n1, c_left, c_right in faces:
            w("%s %s %s %s" % (h(n0), h(n1), h(c_left), h(c_right)))
        w("))")
    w("")

    # ---- zone names --------------------------------------------------
    w('(0 "Zone names:")')
    for zid, (name, ctype, _f, _l) in enumerate(cell_zones, start=2):
        w("(45 (%d %s %s)())" % (zid, "fluid" if ctype == CELL_FLUID else "solid", name))
    for name, bc, tname in FACE_ZONE_SPEC:
        if name in face_zone_ids:
            w("(45 (%d %s %s)())" % (face_zone_ids[name], tname, name))
    w("")

    with open(path, "w", encoding="ascii", newline="\n") as fh:
        fh.write("\n".join(out))

    return dict(path=path, nx=nx, nr=nr, n_nodes=n_nodes, n_cells=n_cells,
                n_faces=n_faces, counts=counts, cell_zones=cell_zones)


# =======================================================================
# 5. BUILD ONE NAMED GRID
# =======================================================================

def resolve_biases(key: str, bore_mm: float) -> tuple:
    """(bias_inner, bias_annulus) for a grid. Grids with t1='A10' get the
    bias that reproduces A10's first cell on BOTH walls at this bore."""
    g = GRIDS[key]
    if g.get("t1") != "A10":
        return g["bias_in"], g["bias_an"]
    ref = GRIDS["A10"]
    r1, _, r3 = ref["split"]
    p_in = distribute(R_INNER_MM, r1, ref["bias_in"], "end")
    t_in = p_in[-1] - p_in[-2]                     # the cell touching y = 7
    t_an = first_cell(distribute(bore_mm - R_WALL_MM, r3, ref["bias_an"], "both"))
    n1, _, n3 = g["split"]
    return (bias_for_first_cell(R_INNER_MM, n1, t_in, "end"),
            bias_for_first_cell(bore_mm - R_WALL_MM, n3, t_an, "both"))


def build_grid(key: str, bore_mm: float) -> Mesh:
    key = OLD_NAMES.get(key, key)
    g = GRIDS[key]
    n1, n2, n3 = g["split"]

    xs = distribute(L_AXIAL_MM, g["nx"], 1.0, "none")

    bias_in, bias_an = resolve_biases(key, bore_mm)
    # Inner fluid: biased toward the wall at y = 7, because that is where
    # the temperature gradient that sets h lives.
    y_in = distribute(R_INNER_MM, n1, bias_in, "end")
    # Copper: uniform. It is 1 mm of conduction, nothing to resolve.
    y_cu = distribute(R_WALL_MM - R_INNER_MM, n2, 1.0, "none")
    # Annulus: biased toward BOTH walls.
    y_an = distribute(bore_mm - R_WALL_MM, n3, bias_an, "both")

    ys = (y_in
          + [R_INNER_MM + p for p in y_cu[1:]]
          + [R_WALL_MM + p for p in y_an[1:]])

    m = Mesh(xs, ys, g["split"], bore_mm)
    m.build()
    return m


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Write a Fluent 2D mesh for the SDP2 double-pipe "
                    "heat exchanger, with no GUI.")
    ap.add_argument("--grid", default="A10",
                    choices=sorted(GRIDS) + sorted(OLD_NAMES),
                    help="which grid from the ladder (default A10). Old "
                         "names A1..Y2 are accepted and mapped, see OLD_NAMES")
    ap.add_argument("--all", action="store_true",
                    help="build every grid except TEST at this bore")
    ap.add_argument("--bore", type=float, default=R_BORE_ALHULAIFI_MM,
                    help="outer pipe INNER RADIUS in mm: 40 = Alhulaifi's "
                         "80 mm bore (default), 39 = our rig (nominal bore)")
    ap.add_argument("-o", "--out", default=None, help="output .msh path")
    ap.add_argument("--list", action="store_true",
                    help="show the grid ladder and stop")
    args = ap.parse_args(argv)

    if args.list:
        print("\n  bore radius %.1f mm" % args.bore)
        print("%-6s %6s %-14s %8s %9s %8s %8s %9s %9s  %s"
              % ("grid", "N_x", "radial split", "elements", "nodes",
                 "bias_in", "bias_an", "t1_in mm", "t1_an mm", "note"))
        print("-" * 130)
        for k in GRIDS:
            g = GRIDS[k]
            nr = sum(g["split"])
            bi, ba = resolve_biases(k, args.bore)
            p = distribute(R_INNER_MM, g["split"][0], bi, "end")
            q = distribute(args.bore - R_WALL_MM, g["split"][2], ba, "both")
            print("%-6s %6d %-14s %8d %9d %8.3f %8.3f %9.4f %9.4f  %s"
                  % (k, g["nx"], "/".join(str(s) for s in g["split"]),
                     g["nx"] * nr, (g["nx"] + 1) * (nr + 1), bi, ba,
                     p[-1] - p[-2], q[1] - q[0], g["note"]))
        print()
        return 0

    if args.all:
        for k in GRIDS:
            if k != "TEST":
                main(["--grid", k, "--bore", str(args.bore)])
        return 0

    args.grid = OLD_NAMES.get(args.grid, args.grid)
    tag = "alhulaifi" if abs(args.bore - R_BORE_ALHULAIFI_MM) < 1e-9 else "rig"
    out = args.out or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out",
        "%s_%s.msh" % (args.grid, tag))

    m = build_grid(args.grid, args.bore)
    title = ("SDP2 double-pipe HX, grid %s, bore radius %.1f mm (%s)"
             % (args.grid, args.bore, tag))
    s = write_msh(m, out, title)

    n1, n2, n3 = m.split
    print("\n" + "=" * 70)
    print("  %s" % title)
    print("=" * 70)
    print("  %-26s %d x %d" % ("grid", s["nx"], s["nr"]))
    print("  %-26s %d" % ("elements", s["n_cells"]))
    print("  %-26s %d" % ("nodes", s["n_nodes"]))
    print("  %-26s %d" % ("faces", s["n_faces"]))
    print("  %-26s %d / %d / %d" % ("radial split", n1, n2, n3))
    print()
    print("  first cell off the inner-tube wall, inner side   %.4f mm"
          % (m.ys[n1] - m.ys[n1 - 1]))
    print("  first cell off the inner-tube wall, annulus side %.4f mm"
          % (m.ys[n1 + n2 + 1] - m.ys[n1 + n2]))
    print("  copper layer thickness (uniform)                 %.4f mm"
          % ((R_WALL_MM - R_INNER_MM) / n2))
    print("  axial cell size (uniform)                        %.4f mm"
          % (L_AXIAL_MM / s["nx"]))
    print()
    print("  face zones:")
    for name, _bc, tname in FACE_ZONE_SPEC:
        if s["counts"].get(name):
            print("    %-20s %-18s %7d faces" % (name, tname, s["counts"][name]))
    print()
    print("  wrote %s" % out)
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
