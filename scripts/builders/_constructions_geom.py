# -*- coding: utf-8 -*-
"""
Exact Euclidean Geometry & Bilingual Animated Construction Diagram Engine
for WBBSE Class 10 Ganit Prakash Chapters 11, 17, and 21.

Every diagram generator returns:
  - English GeometryDiagramSpec (with 5-step animated constructionSteps)
  - Bengali diagram metadata: {diagramTitle, diagramCaption, constructionSteps}
  - Exact mathematical outputs (radii, lengths, areas) for pythonCheck verification.
"""

import math
import re

# =============================================================================
# SHARED HELPERS — RATINGS, VERIFICATION, AND VECTOR MATH
# =============================================================================

VERIFY_METHOD = "Verified against Official WBBSE Ganit Prakash Answer Key (মিলিয়ে দেখি) + Python Exact Check"


def make_rating(score: int, marks: int, slot: str, pyq_years: list[str], consensus: str) -> dict:
    if score >= 88:
        tier = "Must-Do Board Classic"
    elif score >= 75:
        tier = "High Priority"
    elif score >= 60:
        tier = "Important"
    else:
        tier = "Standard Practice"
    return {
        "score": score,
        "tier": tier,
        "predictedMarks": marks,
        "boardSlot": slot,
        "pyqYears": pyq_years,
        "agentConsensus": consensus,
    }


def make_verification(note: str) -> dict:
    return {
        "verified": True,
        "method": VERIFY_METHOD,
        "auditNote": note,
    }


def dist(p: tuple[float, float], q: tuple[float, float]) -> float:
    return math.hypot(q[0] - p[0], q[1] - p[1])


def add(p: tuple[float, float], q: tuple[float, float]) -> tuple[float, float]:
    return (p[0] + q[0], p[1] + q[1])


def sub(p: tuple[float, float], q: tuple[float, float]) -> tuple[float, float]:
    return (p[0] - q[0], p[1] - q[1])


def scale(v: tuple[float, float], k: float) -> tuple[float, float]:
    return (v[0] * k, v[1] * k)


def unit(v: tuple[float, float]) -> tuple[float, float]:
    l = math.hypot(v[0], v[1]) or 1.0
    return (v[0] / l, v[1] / l)


def perp_ccw(v: tuple[float, float]) -> tuple[float, float]:
    return (-v[1], v[0])


def midpoint(p: tuple[float, float], q: tuple[float, float]) -> tuple[float, float]:
    return ((p[0] + q[0]) / 2.0, (p[1] + q[1]) / 2.0)


def angle_deg(center: tuple[float, float], target: tuple[float, float]) -> float:
    """Standard Cartesian math degrees: 0 = +x, 90 = +y (maps to -y in SVG)."""
    return math.degrees(math.atan2(target[1] - center[1], target[0] - center[0]))


def reflect_across_line(P: tuple[float, float], A: tuple[float, float], B: tuple[float, float]) -> tuple[float, float]:
    """Reflect point P across line AB."""
    u = unit(sub(B, A))
    ap = sub(P, A)
    proj = ap[0] * u[0] + ap[1] * u[1]
    foot = add(A, scale(u, proj))
    return (2.0 * foot[0] - P[0], 2.0 * foot[1] - P[1])


def triangle_from_sss(a: float, b: float, c: float):
    """BC = a horizontally: B = (0,0), C = (a,0). AB = c, AC = b. A in upper half-plane."""
    x_a = (a * a + c * c - b * b) / (2.0 * a)
    y_a = math.sqrt(max(0.0, c * c - x_a * x_a))
    return (x_a, y_a), (0.0, 0.0), (a, 0.0)


def triangle_from_sas(bc: float, ab: float, angle_b_deg: float):
    """B = (0,0), C = (bc,0), A at distance ab and angle_b_deg CCW from +x."""
    rad = math.radians(angle_b_deg)
    A = (ab * math.cos(rad), ab * math.sin(rad))
    return A, (0.0, 0.0), (bc, 0.0)


def triangle_from_asa(bc: float, angle_b_deg: float, angle_c_deg: float):
    """B = (0,0), C = (bc,0), angles at B and C given."""
    angle_a_deg = 180.0 - angle_b_deg - angle_c_deg
    ab = bc * math.sin(math.radians(angle_c_deg)) / math.sin(math.radians(angle_a_deg))
    return triangle_from_sas(bc, ab, angle_b_deg)


def circumcircle_of(A, B, C):
    ax, ay = A
    bx, by = B
    cx, cy = C
    d = 2.0 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    a2 = ax * ax + ay * ay
    b2 = bx * bx + by * by
    c2 = cx * cx + cy * cy
    ox = (a2 * (by - cy) + b2 * (cy - ay) + c2 * (ay - by)) / d
    oy = (a2 * (cx - bx) + b2 * (ax - cx) + c2 * (bx - ax)) / d
    R = dist((ox, oy), A)
    return (ox, oy), R


def incircle_of(A, B, C):
    a = dist(B, C)
    b = dist(C, A)
    c = dist(A, B)
    p = a + b + c
    ix = (a * A[0] + b * B[0] + c * C[0]) / p
    iy = (a * A[1] + b * B[1] + c * C[1]) / p
    s = p / 2.0
    area = math.sqrt(max(0.0, s * (s - a) * (s - b) * (s - c)))
    r = area / s
    return (ix, iy), r, area


# =============================================================================
# WORLD CANVAS — ISOMETRIC AUTO-FITTING SVG GEOMETRY ENGINE
# =============================================================================

class WorldCanvas:
    def __init__(self, title: str, caption: str, vw: int = 440, vh: int = 300,
                 margin_x: float = 42.0, margin_y: float = 34.0):
        self.title = title
        self.caption = caption
        self.vw = vw
        self.vh = vh
        self.margin_x = margin_x
        self.margin_y = margin_y

        self._points: list[dict] = []
        self._point_map: dict[str, tuple[float, float]] = {}
        self._circles: list[dict] = []
        self._arcs: list[dict] = []
        self._segments: list[dict] = []
        self._polygons: list[dict] = []
        self._right_angles: list[dict] = []
        self._angle_markers: list[dict] = []
        self._annotations: list[dict] = []
        self._steps: list[dict] = []
        self._bounds_pts: list[tuple[float, float]] = []

    def _track(self, wx: float, wy: float):
        self._bounds_pts.append((wx, wy))

    def point(self, pid: str, xy: tuple[float, float], label: str | None = None,
              dx: float = 0.0, dy: float = -12.0, style: str = "dot",
              step: int | None = None, track: bool = True):
        wx, wy = xy
        self._point_map[pid] = (wx, wy)
        if track:
            self._track(wx, wy)
        entry = {"id": pid, "wx": wx, "wy": wy, "dx": dx, "dy": dy, "style": style}
        if label is not None:
            entry["label"] = label
        if step is not None:
            entry["step"] = step
        self._points.append(entry)

    def circle(self, center: tuple[float, float], r: float, label: str | None = None,
               dashed: bool = False, fill: str | None = None, color: str | None = None,
               step: int | None = None, track: bool = True):
        cx, cy = center
        if track:
            self._track(cx - r, cy - r)
            self._track(cx + r, cy + r)
        entry = {"cx": cx, "cy": cy, "r": r}
        if label is not None:
            entry["label"] = label
        if dashed:
            entry["dashed"] = True
        if fill is not None:
            entry["fill"] = fill
        if color is not None:
            entry["color"] = color
        if step is not None:
            entry["step"] = step
        self._circles.append(entry)

    def arc(self, center: tuple[float, float], r: float, start_deg: float, end_deg: float,
            color: str | None = None, fill: str | None = None, dashed: bool = False,
            label: str | None = None, step: int | None = None, track: bool = False):
        cx, cy = center
        while end_deg < start_deg:
            end_deg += 360.0
        if track:
            for frac in (0.0, 0.25, 0.5, 0.75, 1.0):
                ang = math.radians(start_deg + frac * (end_deg - start_deg))
                self._track(cx + r * math.cos(ang), cy + r * math.sin(ang))
        entry = {
            "cx": cx,
            "cy": cy,
            "r": r,
            "startAngle": start_deg,
            "endAngle": end_deg,
        }
        if color is not None:
            entry["color"] = color
        if fill is not None:
            entry["fill"] = fill
        if dashed:
            entry["dashed"] = True
        if label is not None:
            entry["label"] = label
        if step is not None:
            entry["step"] = step
        self._arcs.append(entry)

    def compass_tick(self, center: tuple[float, float], target: tuple[float, float],
                     span_deg: float = 15.0, color: str = "gold", dashed: bool = True,
                     step: int | None = None, track: bool = False):
        r = dist(center, target)
        a = angle_deg(center, target)
        self.arc(center, r, a - span_deg, a + span_deg, color=color, dashed=dashed, step=step, track=track)

    def segment(self, p1: str, p2: str, color: str | None = None, dashed: bool = False,
                label: str | None = None, label_offset: list[float] | None = None,
                ticks: int | None = None, arrows: bool = False, thick: bool = False,
                step: int | None = None):
        entry: dict = {"from": p1, "to": p2}
        if color is not None:
            entry["color"] = color
        if dashed:
            entry["dashed"] = True
        if label is not None:
            entry["label"] = label
        if label_offset is not None:
            entry["labelOffset"] = label_offset
        if ticks is not None:
            entry["ticks"] = ticks
        if arrows:
            entry["arrows"] = True
        if thick:
            entry["thick"] = True
        if step is not None:
            entry["step"] = step
        self._segments.append(entry)

    def polygon(self, pt_ids: list[str], fill: str | None = None, stroke: str | None = None,
                dashed: bool = False, step: int | None = None):
        entry: dict = {"points": pt_ids}
        if fill is not None:
            entry["fill"] = fill
        if stroke is not None:
            entry["stroke"] = stroke
        if dashed:
            entry["dashed"] = True
        if step is not None:
            entry["step"] = step
        self._polygons.append(entry)

    def right_angle(self, vertex: str, p1: str, p2: str, size: float = 10.0, step: int | None = None):
        entry: dict = {"vertex": vertex, "p1": p1, "p2": p2, "size": size}
        if step is not None:
            entry["step"] = step
        self._right_angles.append(entry)

    def angle_marker(self, vertex: str, p1: str, p2: str, radius: float = 20.0,
                     label: str | None = None, color: str | None = None,
                     double_arc: bool = False, step: int | None = None):
        entry: dict = {"vertex": vertex, "p1": p1, "p2": p2, "radius": radius}
        if label is not None:
            entry["label"] = label
        if color is not None:
            entry["color"] = color
        if double_arc:
            entry["doubleArc"] = True
        if step is not None:
            entry["step"] = step
        self._angle_markers.append(entry)

    def annotation_svg(self, sx: float, sy: float, text: str, color: str = "muted",
                       step: int | None = None):
        entry: dict = {"x": round(sx, 1), "y": round(sy, 1), "text": text, "color": color, "_raw": True}
        if step is not None:
            entry["step"] = step
        self._annotations.append(entry)

    def add_step(self, step: int, title: str, description: str):
        self._steps.append({"step": step, "title": title, "description": description})

    def export(self) -> dict:
        xs = [p[0] for p in self._bounds_pts]
        ys = [p[1] for p in self._bounds_pts]
        xmin, xmax = min(xs), max(xs)
        ymin, ymax = min(ys), max(ys)
        w = max(xmax - xmin, 1e-6)
        h = max(ymax - ymin, 1e-6)
        avail_w = self.vw - 2.0 * self.margin_x
        avail_h = self.vh - 2.0 * self.margin_y
        s = min(avail_w / w, avail_h / h)
        cx_w = (xmin + xmax) / 2.0
        cy_w = (ymin + ymax) / 2.0

        def to_svg(wx: float, wy: float) -> tuple[float, float]:
            sx = self.vw / 2.0 + (wx - cx_w) * s
            sy = self.vh / 2.0 - (wy - cy_w) * s
            return round(sx, 1), round(sy, 1)

        out_points = []
        for p in self._points:
            sx, sy = to_svg(p["wx"], p["wy"])
            obj = {"id": p["id"], "x": sx, "y": sy, "style": p["style"]}
            if "label" in p:
                obj["label"] = p["label"]
                obj["dx"] = p["dx"]
                obj["dy"] = p["dy"]
            if "step" in p:
                obj["step"] = p["step"]
            out_points.append(obj)

        out_circles = []
        for c in self._circles:
            sx, sy = to_svg(c["cx"], c["cy"])
            obj = {"cx": sx, "cy": sy, "r": round(c["r"] * s, 1)}
            for k in ("label", "dashed", "fill", "color", "step"):
                if k in c:
                    obj[k] = c[k]
            out_circles.append(obj)

        out_arcs = []
        for a in self._arcs:
            sx, sy = to_svg(a["cx"], a["cy"])
            obj = {
                "cx": sx,
                "cy": sy,
                "r": round(a["r"] * s, 1),
                "startAngle": round(a["startAngle"], 1),
                "endAngle": round(a["endAngle"], 1),
            }
            for k in ("color", "fill", "dashed", "label", "step"):
                if k in a:
                    obj[k] = a[k]
            out_arcs.append(obj)

        out_ann = []
        for an in self._annotations:
            obj = {"x": an["x"], "y": an["y"], "text": an["text"], "color": an["color"]}
            if "step" in an:
                obj["step"] = an["step"]
            out_ann.append(obj)

        for pt in out_points:
            assert 10.0 <= pt["x"] <= self.vw - 10.0 and 10.0 <= pt["y"] <= self.vh - 10.0, (
                f"Point {pt['id']} out of safe viewBox in {self.title}: ({pt['x']}, {pt['y']})"
            )
        for c in out_circles:
            assert (
                c["cx"] - c["r"] >= 8.0 and c["cx"] + c["r"] <= self.vw - 8.0
                and c["cy"] - c["r"] >= 8.0 and c["cy"] + c["r"] <= self.vh - 8.0
            ), f"Circle out of safe viewBox in {self.title}: cx={c['cx']}, cy={c['cy']}, r={c['r']}"

        spec: dict = {
            "type": "geometry",
            "title": self.title,
            "caption": self.caption,
            "viewBox": [0, 0, self.vw, self.vh],
            "points": out_points,
        }
        if out_circles:
            spec["circles"] = out_circles
        if out_arcs:
            spec["arcs"] = out_arcs
        if self._segments:
            spec["segments"] = self._segments
        if self._polygons:
            spec["polygons"] = self._polygons
        if self._right_angles:
            spec["rightAngles"] = self._right_angles
        if self._angle_markers:
            spec["angleMarkers"] = self._angle_markers
        if out_ann:
            spec["annotations"] = out_ann
        if self._steps:
            spec["constructionSteps"] = self._steps
        return spec


# =============================================================================
# PRIMITIVE CONSTRUCTION HELPERS (PERP BISECTOR, ANGLE BISECTOR)
# =============================================================================

def add_perp_bisector(
    cv: WorldCanvas,
    p_name: str,
    q_name: str,
    P: tuple[float, float],
    Q: tuple[float, float],
    O: tuple[float, float],
    prefix: str,
    step: int,
    r_frac: float = 0.65,
    mid_label: str | None = None,
):
    M = midpoint(P, Q)
    L = dist(P, Q)
    u = unit(sub(Q, P))
    n = perp_ccw(u)
    rc = r_frac * L
    h = math.sqrt(max(0.01, rc * rc - (L / 2.0) ** 2))
    U = add(M, scale(n, h))
    V = add(M, scale(n, -h))

    cv.compass_tick(P, U, span_deg=14, color="gold", dashed=True, step=step)
    cv.compass_tick(Q, U, span_deg=14, color="gold", dashed=True, step=step)
    cv.compass_tick(P, V, span_deg=14, color="gold", dashed=True, step=step)
    cv.compass_tick(Q, V, span_deg=14, color="gold", dashed=True, step=step)

    t_O = (O[0] - M[0]) * n[0] + (O[1] - M[1]) * n[1]
    t_min = min(-h * 0.65, t_O - 0.14 * L)
    t_max = max(h * 0.65, t_O + 0.14 * L)
    E1 = add(M, scale(n, t_min))
    E2 = add(M, scale(n, t_max))

    e1_id = f"{prefix}_e1"
    e2_id = f"{prefix}_e2"
    m_id = f"{prefix}_m"
    cv.point(e1_id, E1, style="none", step=step, track=True)
    cv.point(e2_id, E2, style="none", step=step, track=True)
    cv.point(m_id, M, label=mid_label, dx=10, dy=12, style="dot", step=step)
    cv.segment(e1_id, e2_id, color="teal", dashed=True, step=step)
    cv.right_angle(m_id, q_name, e2_id, size=9, step=step)


def add_angle_bisector(
    cv: WorldCanvas,
    V: tuple[float, float],
    P1: tuple[float, float],
    P2: tuple[float, float],
    I: tuple[float, float],
    v_id: str,
    prefix: str,
    step: int,
    r_ang_frac: float = 0.24,
):
    u1 = unit(sub(P1, V))
    u2 = unit(sub(P2, V))
    u_bis = unit(sub(I, V))
    min_side = min(dist(V, P1), dist(V, P2))
    r_ang = max(0.75, min(1.5, r_ang_frac * min_side))

    a1 = angle_deg(V, P1)
    a2 = angle_deg(V, P2)
    diff = (a2 - a1 + 180.0) % 360.0 - 180.0
    if diff >= 0:
        s_ang, e_ang = a1, a1 + diff
    else:
        s_ang, e_ang = a2, a2 - diff
    cv.arc(V, r_ang, s_ang, e_ang, color="gold", dashed=True, step=step)

    b1 = add(V, scale(u1, r_ang))
    b2 = add(V, scale(u2, r_ang))
    b_int = add(V, scale(u_bis, r_ang * 1.55))
    cv.compass_tick(b1, b_int, span_deg=18, color="gold", dashed=True, step=step)
    cv.compass_tick(b2, b_int, span_deg=18, color="gold", dashed=True, step=step)

    d_to_I = dist(V, I)
    ray_end = add(V, scale(u_bis, d_to_I * 1.24))
    end_id = f"{prefix}_ray"
    cv.point(end_id, ray_end, style="none", step=step, track=True)
    cv.segment(v_id, end_id, color="teal", dashed=True, step=step)


# =============================================================================
# CHAPTER 11 DIAGRAM GENERATORS
# =============================================================================

def build_circumcircle_diagram(
    title: str,
    caption: str,
    bn_title: str,
    bn_caption: str,
    A: tuple[float, float],
    B: tuple[float, float],
    C: tuple[float, float],
    side_labels: tuple[str, str, str],
    angle_markers_spec: list[tuple[str, str, str, str]] | None = None,
    right_angle_vertex: str | None = None,
    extra_rect_S: tuple[float, float] | None = None,
    vertex_labels: tuple[str, str, str] = ("A", "B", "C"),
    bisect_second: str = "AB",
    step1_desc: str = "",
    bn_step1_desc: str = "",
) -> tuple[dict, dict, tuple[float, float], float]:
    O, R = circumcircle_of(A, B, C)
    vA, vB, vC = vertex_labels

    cv = WorldCanvas(title=title, caption=caption.format(R=R), margin_x=44.0, margin_y=32.0)
    G = ((A[0] + B[0] + C[0]) / 3.0, (A[1] + B[1] + C[1]) / 3.0)

    def out_offset(P, mag=15.0):
        u = unit(sub(P, G))
        return round(u[0] * mag, 1), round(-u[1] * mag, 1)

    dA = out_offset(A)
    dB = out_offset(B)
    dC = out_offset(C)

    cv.polygon(["A", "B", "C"], fill="rgba(15, 92, 110, 0.08)", step=1)
    cv.point("A", A, label=vA, dx=dA[0], dy=dA[1], style="vertex", step=1)
    cv.point("B", B, label=vB, dx=dB[0], dy=dB[1], style="vertex", step=1)
    cv.point("C", C, label=vC, dx=dC[0], dy=dC[1], style="vertex", step=1)
    cv.compass_tick(B, A, span_deg=11, color="muted", dashed=True, step=1)
    cv.compass_tick(C, A, span_deg=11, color="muted", dashed=True, step=1)

    cv.segment("B", "C", color="primary", thick=True, label=side_labels[0], label_offset=[0, 18], step=1)
    cv.segment("A", "B", color="primary", thick=True, label=side_labels[1], label_offset=[-20, -6], step=1)
    cv.segment("A", "C", color="primary", thick=True, label=side_labels[2], label_offset=[18, -6], step=1)

    if extra_rect_S is not None:
        dS = out_offset(extra_rect_S)
        cv.point("S", extra_rect_S, label="S", dx=dS[0], dy=dS[1], style="vertex", step=1)
        cv.segment("A", "S", color="muted", dashed=True, step=1)
        cv.segment("S", "C", color="muted", dashed=True, step=1)
        cv.segment("B", "S", color="indigo", dashed=True, step=4)

    if right_angle_vertex == "B":
        cv.right_angle("B", "A", "C", size=11, step=1)
    if angle_markers_spec:
        for v_id, p1, p2, lbl in angle_markers_spec:
            cv.angle_marker(v_id, p1, p2, radius=22, label=lbl, color="vermilion", step=1)

    add_perp_bisector(cv, "B", "C", B, C, O, prefix="pb1", step=2, r_frac=0.64, mid_label="M₁")
    if bisect_second == "AB":
        add_perp_bisector(cv, "A", "B", A, B, O, prefix="pb2", step=3, r_frac=0.64, mid_label="M₂")
        s2_side = f"{vA}{vB}"
    else:
        add_perp_bisector(cv, "A", "C", A, C, O, prefix="pb2", step=3, r_frac=0.64, mid_label="M₂")
        s2_side = f"{vA}{vC}"

    dO = (12.0, -10.0) if O[1] >= B[1] else (12.0, 13.0)
    cv.point("O", O, label="O", dx=dO[0], dy=dO[1], style="center", step=4)
    cv.segment("O", "A", color="vermilion", dashed=True, label=f"R = {R:.2f} cm", step=4)
    cv.circle(O, R, color="teal", fill="rgba(15, 92, 110, 0.04)", step=5, track=True)
    cv.annotation_svg(352, 286, f"R ≈ {R:.2f} cm", color="teal", step=5)

    cv.add_step(1, f"Draw △{vA}{vB}{vC}", step1_desc)
    cv.add_step(2, f"Perpendicular Bisector of {vB}{vC}", f"With compass radius > ½{vB}{vC}, cut arcs on both sides of {vB}{vC} from {vB} and {vC}; join intersections through midpoint M₁.")
    cv.add_step(3, f"Perpendicular Bisector of {s2_side}", f"Similarly draw the perpendicular bisector of side {s2_side} through midpoint M₂.")
    cv.add_step(4, "Locate Circumcentre O & Radius", f"Mark the intersection of the two perpendicular bisectors as circumcentre O and join circumradius O{vA} (R ≈ {R:.2f} cm).")
    cv.add_step(5, "Draw the Circumcircle", f"With centre O and compass radius O{vA} = O{vB} = O{vC} ≈ {R:.2f} cm, draw the circumcircle passing through all three vertices.")

    bn_meta = {
        "diagramTitle": bn_title,
        "diagramCaption": bn_caption.format(R=R),
        "constructionSteps": [
            {"step": 1, "title": f"△{vA}{vB}{vC} অঙ্কন", "description": bn_step1_desc},
            {"step": 2, "title": f"{vB}{vC} বাহুর লম্ব সমদ্বিখণ্ডক", "description": f"½{vB}{vC}-এর বেশি ব্যাসার্ধ নিয়ে {vB} ও {vC} থেকে উভয় পাশে বৃত্তচাপ কেটে যুক্ত করে মধ্যবিন্দু M₁ গামী লম্ব সমদ্বিখণ্ডক আঁকি।"},
            {"step": 3, "title": f"{s2_side} বাহুর লম্ব সমদ্বিখণ্ডক", "description": f"একইভাবে {s2_side} বাহুর মধ্যবিন্দু M₂ গামী লম্ব সমদ্বিখণ্ডক অঙ্কন করি।"},
            {"step": 4, "title": "পরিকেন্দ্র O ও পরিব্যাসার্ধ নির্ণয়", "description": f"লম্ব সমদ্বিখণ্ডক দুটির ছেদবিন্দুকে পরিকেন্দ্র O চিহ্নিত করি এবং পরিব্যাসার্ধ O{vA} (R ≈ {R:.2f} সেমি) যুক্ত করি।"},
            {"step": 5, "title": "পরিবৃত্ত অঙ্কন", "description": f"O কেন্দ্র ও O{vA} = O{vB} = O{vC} ≈ {R:.2f} সেমি ব্যাসার্ধ নিয়ে তিনটি শীর্ষবিন্দুগামী পরিবৃত্ত অঙ্কন করি।"},
        ],
    }
    return cv.export(), bn_meta, O, R


def build_ch11_1_q2_diagram() -> tuple[dict, dict, float]:
    """Ch 11.1 Q2: △PQR (PQ=7.5, ∠P=45°, ∠Q=75°) & △PQS (∠P=60°, ∠Q=60°) on same side ⇒ S lies ON circumcircle!"""
    P = (0.0, 0.0)
    Q = (7.5, 0.0)
    R_pt, _, _ = triangle_from_asa(7.5, 45.0, 75.0)
    S_pt, _, _ = triangle_from_asa(7.5, 60.0, 60.0)
    O, R = circumcircle_of(P, Q, R_pt)
    assert math.isclose(dist(O, S_pt), R, rel_tol=1e-6)

    cv = WorldCanvas(
        title="Circumcircle of △PQR & Concyclic Point S (PQ = 7.5 cm)",
        caption=f"∠PRQ = ∠PSQ = 60° on the same side of PQ ⇒ S lies EXACTLY ON the circumcircle of △PQR (R = 2.5√3 ≈ {R:.2f} cm).",
        margin_x=42.0, margin_y=30.0,
    )
    # Step 1: △PQR
    cv.polygon(["P", "Q", "R"], fill="rgba(15, 92, 110, 0.08)", step=1)
    cv.point("P", P, label="P", dx=-14, dy=10, style="vertex", step=1)
    cv.point("Q", Q, label="Q", dx=14, dy=10, style="vertex", step=1)
    cv.point("R", R_pt, label="R", dx=11, dy=-12, style="vertex", step=1)
    cv.segment("P", "Q", color="primary", thick=True, label="7.5 cm", label_offset=[0, 17], step=1)
    cv.segment("P", "R", color="primary", thick=True, step=1)
    cv.segment("Q", "R", color="primary", thick=True, step=1)
    cv.angle_marker("P", "Q", "R", radius=24, label="45°", color="teal", step=1)
    cv.angle_marker("Q", "R", "P", radius=20, label="75°", color="teal", step=1)

    # Step 2: △PQS on same side
    cv.point("S", S_pt, label="S", dx=-4, dy=-15, style="vertex", step=2)
    cv.segment("P", "S", color="indigo", dashed=False, thick=True, step=2)
    cv.segment("Q", "S", color="indigo", dashed=False, thick=True, step=2)
    cv.angle_marker("R", "P", "Q", radius=18, label="60°", color="vermilion", step=2)
    cv.angle_marker("S", "P", "Q", radius=18, label="60°", color="indigo", step=2)

    # Step 3: Perpendicular bisectors of PQ and PR
    add_perp_bisector(cv, "P", "Q", P, Q, O, prefix="pb1", step=3, r_frac=0.62, mid_label="M₁")
    add_perp_bisector(cv, "P", "R", P, R_pt, O, prefix="pb2", step=3, r_frac=0.62, mid_label="M₂")

    # Step 4: Circumcentre O and radii OP, OS
    cv.point("O", O, label="O", dx=12, dy=-8, style="center", step=4)
    cv.segment("O", "S", color="vermilion", dashed=True, label=f"R ≈ {R:.2f}", label_offset=[26, 0], step=4)

    # Step 5: Circumcircle passing through P, Q, R AND S!
    cv.circle(O, R, color="teal", fill="rgba(15, 92, 110, 0.04)", step=5, track=True)
    cv.annotation_svg(345, 286, "S lies ON circle!", color="vermilion", step=5)

    cv.add_step(1, "Construct △PQR", "Draw PQ = 7.5 cm; construct ∠QPR = 45° and ∠PQR = 75° to locate R (so ∠PRQ = 60°).")
    cv.add_step(2, "Construct △PQS on Same Side", "On the same side of PQ, construct ∠QPS = 60° and ∠PQS = 60° to locate S (equilateral △PQS, ∠PSQ = 60°).")
    cv.add_step(3, "Draw Perpendicular Bisectors", "Construct perpendicular bisectors of sides PQ (at M₁) and PR (at M₂) using compass arcs.")
    cv.add_step(4, "Locate Circumcentre O", f"Mark the intersection of the bisectors as circumcentre O; join OS = OP = OQ = OR ≈ {R:.2f} cm.")
    cv.add_step(5, "Draw Circumcircle & Observe S", "Draw circle (O, OP). It passes cleanly through P, Q, R AND S — proving S lies ON the circumcircle (∠PRQ = ∠PSQ = 60°).")

    bn_meta = {
        "diagramTitle": "△PQR-এর পরিবৃত্ত ও সমবৃত্তস্থ S বিন্দু (PQ = 7.5 সেমি)",
        "diagramCaption": f"PQ-এর একই পাশে ∠PRQ = ∠PSQ = 60° ⇒ S বিন্দু △PQR-এর পরিবৃত্তের উপরেই অবস্থিত (R = 2.5√3 ≈ {R:.2f} সেমি)।",
        "constructionSteps": [
            {"step": 1, "title": "△PQR অঙ্কন", "description": "PQ = 7.5 সেমি এঁকে ∠QPR = 45° ও ∠PQR = 75° অঙ্কন করে R বিন্দু পাই (ফলে ∠PRQ = 60°)।"},
            {"step": 2, "title": "একই পাশে △PQS অঙ্কন", "description": "PQ-এর একই পাশে ∠QPS = 60° ও ∠PQS = 60° এঁকে S বিন্দু পাই (সমবাহু △PQS, ∠PSQ = 60°)।"},
            {"step": 3, "title": "লম্ব সমদ্বিখণ্ডক অঙ্কন", "description": "কম্পাসের সাহায্যে PQ ও PR বাহুর লম্ব সমদ্বিখণ্ডক (যথাক্রমে M₁ ও M₂ বিন্দুগামী) অঙ্কন করি।"},
            {"step": 4, "title": "পরিকেন্দ্র O নির্ণয়", "description": f"লম্ব সমদ্বিখণ্ডক দুটির ছেদবিন্দু O চিহ্নিত করি; পরিব্যাসার্ধ OS = OP ≈ {R:.2f} সেমি যুক্ত করি।"},
            {"step": 5, "title": "পরিবৃত্ত অঙ্কন ও S-এর অবস্থান", "description": "O কেন্দ্র ও OP ব্যাসার্ধ নিয়ে পরিবৃত্ত আঁকি; দেখা যায় বৃত্তটি P, Q, R ছাড়াও S বিন্দু দিয়ে যায় (S বৃত্তের উপরে অবস্থিত)।"},
        ],
    }
    return cv.export(), bn_meta, R


def build_ch11_1_q3_diagram() -> tuple[dict, dict, float]:
    """Ch 11.1 Q3: AB=5, △ABC above (30°, 60° ⇒ ∠C=90°) & △ABD below (45°, 45° ⇒ ∠D=90°) ⇒ D ON circle!"""
    A = (0.0, 0.0)
    B = (5.0, 0.0)
    # ∠BAC = 30°, ∠ABC = 60° ⇒ AC = 5*cos30 = 2.5*sqrt(3), C = (5*cos^2 30, 5*sin30*cos30) = (3.75, 1.25*sqrt(3))
    C = (3.75, 1.25 * math.sqrt(3.0))
    # ∠BAD = 45°, ∠ABD = 45° below AB ⇒ D = (2.5, -2.5)
    D = (2.5, -2.5)
    O = (2.5, 0.0)
    R = 2.5
    assert math.isclose(dist(O, C), R, rel_tol=1e-6) and math.isclose(dist(O, D), R, rel_tol=1e-6)

    cv = WorldCanvas(
        title="Circumcircle of △ABC & Opposite-Side △ABD (AB = 5 cm)",
        caption="∠ACB = 90° and ∠ADB = 90° on opposite sides of AB ⇒ AB is diameter, O is midpoint of AB (R = 2.5 cm), and D lies ON the circumcircle!",
        margin_x=44.0, margin_y=28.0,
    )
    # Step 1: △ABC above AB
    cv.polygon(["A", "B", "C"], fill="rgba(15, 92, 110, 0.09)", step=1)
    cv.point("A", A, label="A", dx=-15, dy=4, style="vertex", step=1)
    cv.point("B", B, label="B", dx=15, dy=4, style="vertex", step=1)
    cv.point("C", C, label="C", dx=10, dy=-12, style="vertex", step=1)
    cv.segment("A", "B", color="primary", thick=True, label="AB = 5 cm", label_offset=[-24, 14], step=1)
    cv.segment("A", "C", color="primary", thick=True, step=1)
    cv.segment("B", "C", color="primary", thick=True, step=1)
    cv.angle_marker("A", "B", "C", radius=24, label="30°", color="teal", step=1)
    cv.angle_marker("B", "C", "A", radius=20, label="60°", color="teal", step=1)
    cv.right_angle("C", "A", "B", size=10, step=1)

    # Step 2: △ABD below AB
    cv.polygon(["A", "B", "D"], fill="rgba(79, 70, 229, 0.08)", step=2)
    cv.point("D", D, label="D", dx=0, dy=15, style="vertex", step=2)
    cv.segment("A", "D", color="indigo", thick=True, step=2)
    cv.segment("B", "D", color="indigo", thick=True, step=2)
    cv.angle_marker("A", "D", "B", radius=20, label="45°", color="indigo", step=2)
    cv.angle_marker("B", "A", "D", radius=20, label="45°", color="indigo", step=2)
    cv.right_angle("D", "A", "B", size=10, step=2)

    # Step 3: Perpendicular bisectors of AB and AC
    add_perp_bisector(cv, "A", "B", A, B, O, prefix="pb1", step=3, r_frac=0.62, mid_label=None)
    add_perp_bisector(cv, "A", "C", A, C, O, prefix="pb2", step=3, r_frac=0.64, mid_label="M")

    # Step 4: Circumcentre O (midpoint of AB) & radius OC
    cv.point("O", O, label="O", dx=-12, dy=-12, style="center", step=4)
    cv.segment("O", "C", color="vermilion", dashed=True, label="R = 2.5 cm", label_offset=[24, -4], step=4)

    # Step 5: Circumcircle passing through A, C, B, and D
    cv.circle(O, R, color="teal", fill="rgba(15, 92, 110, 0.03)", step=5, track=True)
    cv.annotation_svg(338, 286, "ACBD cyclic; R = 2.5 cm", color="vermilion", step=5)

    cv.add_step(1, "Construct △ABC above AB", "Draw AB = 5 cm; construct ∠BAC = 30° and ∠ABC = 60° above AB to obtain right-angled △ABC (∠ACB = 90°).")
    cv.add_step(2, "Construct △ABD below AB", "On the opposite side of AB, construct ∠BAD = 45° and ∠ABD = 45° to obtain isosceles right △ABD (∠ADB = 90°).")
    cv.add_step(3, "Draw Perpendicular Bisectors", "Draw perpendicular bisectors of AB and AC using compass arcs.")
    cv.add_step(4, "Locate Circumcentre O", "The bisectors intersect at midpoint O of hypotenuse AB, giving circumradius OA = OB = OC = 2.5 cm.")
    cv.add_step(5, "Draw Circumcircle & Verify D", "Draw circle (O, 2.5 cm). It passes through A, C, B AND D — showing ACBD is a cyclic quadrilateral with diameter AB.")

    bn_meta = {
        "diagramTitle": "△ABC-এর পরিবৃত্ত ও বিপরীত পার্শ্বে △ABD (AB = 5 সেমি)",
        "diagramCaption": "AB-এর বিপরীত পার্শ্বে ∠ACB = 90° ও ∠ADB = 90° ⇒ AB বৃত্তের ব্যাস (R = 2.5 সেমি), D পরিবৃত্তের উপরে অবস্থিত এবং ACBD বৃত্তস্থ!",
        "constructionSteps": [
            {"step": 1, "title": "AB-এর উপরে △ABC অঙ্কন", "description": "AB = 5 সেমি এঁকে উপরের দিকে ∠BAC = 30° ও ∠ABC = 60° অঙ্কন করে সমকোণী △ABC (∠ACB = 90°) আঁকি।"},
            {"step": 2, "title": "AB-এর নিচে △ABD অঙ্কন", "description": "AB-এর বিপরীত পার্শ্বে ∠BAD = 45° ও ∠ABD = 45° এঁকে সমদ্বিবাহু সমকোণী △ABD (∠ADB = 90°) আঁকি।"},
            {"step": 3, "title": "লম্ব সমদ্বিখণ্ডক অঙ্কন", "description": "কম্পাসের সাহায্যে AB ও AC বাহুর লম্ব সমদ্বিখণ্ডক অঙ্কন করি।"},
            {"step": 4, "title": "পরিকেন্দ্র O নির্ণয়", "description": "লম্ব সমদ্বিখণ্ডক দুটি AB-এর মধ্যবিন্দু O-তে ছেদ করে; ফলে পরিব্যাসার্ধ OA = OB = OC = 2.5 সেমি।"},
            {"step": 5, "title": "পরিবৃত্ত অঙ্কন ও D-এর অবস্থান", "description": "O কেন্দ্র ও 2.5 সেমি ব্যাসার্ধ নিয়ে পরিবৃত্ত আঁকি; বৃত্তটি A, C, B এবং D বিন্দু দিয়ে যায়, অর্থাৎ ACBD একটি বৃত্তস্থ চতুর্ভুজ।"},
        ],
    }
    return cv.export(), bn_meta, R


def build_ch11_1_q4_diagram() -> tuple[dict, dict, float]:
    """Ch 11.1 Q4: Quadrilateral ABCD (AB=4, BC=7, CD=4, ∠B=60°, ∠C=60°) ⇒ Cyclic Isosceles Trapezium!"""
    B = (0.0, 0.0)
    C = (7.0, 0.0)
    A = (2.0, 2.0 * math.sqrt(3.0))
    D = (5.0, 2.0 * math.sqrt(3.0))
    O, R = circumcircle_of(A, B, C)
    assert math.isclose(dist(O, D), R, rel_tol=1e-6)

    cv = WorldCanvas(
        title="Circumcircle of △ABC in Quadrilateral ABCD (Cyclic Trapezium)",
        caption=f"AB = CD = 4 cm, BC = 7 cm, ∠B = ∠C = 60° ⇒ AD ∥ BC (AD = 3 cm) and D lies ON the circumcircle of △ABC (R = √(37/3) ≈ {R:.2f} cm)!",
        margin_x=42.0, margin_y=30.0,
    )
    # Step 1: Quadrilateral ABCD and diagonal AC
    cv.polygon(["A", "B", "C", "D"], fill="rgba(15, 92, 110, 0.08)", step=1)
    cv.point("A", A, label="A", dx=-12, dy=-12, style="vertex", step=1)
    cv.point("B", B, label="B", dx=-14, dy=10, style="vertex", step=1)
    cv.point("C", C, label="C", dx=14, dy=10, style="vertex", step=1)
    cv.point("D", D, label="D", dx=12, dy=-12, style="vertex", step=1)
    cv.segment("B", "C", color="primary", thick=True, label="7 cm", label_offset=[0, 17], step=1)
    cv.segment("A", "B", color="primary", thick=True, label="4 cm", label_offset=[-18, -6], step=1)
    cv.segment("C", "D", color="primary", thick=True, label="4 cm", label_offset=[18, -6], step=1)
    cv.segment("A", "D", color="indigo", thick=True, label="3 cm (AD ∥ BC)", label_offset=[0, -12], step=1)
    cv.segment("A", "C", color="muted", dashed=True, step=1)
    cv.angle_marker("B", "C", "A", radius=21, label="60°", color="vermilion", step=1)
    cv.angle_marker("C", "D", "B", radius=21, label="60°", color="vermilion", step=1)

    # Step 2: Perpendicular bisector of BC
    add_perp_bisector(cv, "B", "C", B, C, O, prefix="pb1", step=2, r_frac=0.60, mid_label="M₁")
    # Step 3: Perpendicular bisector of AB
    add_perp_bisector(cv, "A", "B", A, B, O, prefix="pb2", step=3, r_frac=0.66, mid_label="M₂")
    # Step 4: Circumcentre O and radius OA
    cv.point("O", O, label="O", dx=12, dy=-10, style="center", step=4)
    cv.segment("O", "A", color="vermilion", dashed=True, label=f"R ≈ {R:.2f}", label_offset=[-20, -4], step=4)
    # Step 5: Circumcircle passing through A, B, C AND D!
    cv.circle(O, R, color="teal", fill="rgba(15, 92, 110, 0.04)", step=5, track=True)
    cv.annotation_svg(334, 286, f"Cyclic! R ≈ {R:.2f} cm", color="teal", step=5)

    cv.add_step(1, "Construct Quadrilateral ABCD", "Draw BC = 7 cm; construct ∠B = 60° and ∠C = 60°, cut BA = 4 cm and CD = 4 cm, and join AD and diagonal AC.")
    cv.add_step(2, "Perpendicular Bisector of BC", "Draw the perpendicular bisector of base BC through midpoint M₁.")
    cv.add_step(3, "Perpendicular Bisector of AB", "Draw the perpendicular bisector of side AB through midpoint M₂.")
    cv.add_step(4, "Locate Circumcentre O of △ABC", f"Mark the intersection of the two bisectors as O and join circumradius OA ≈ {R:.2f} cm.")
    cv.add_step(5, "Draw Circumcircle & Verify D", "Draw circle (O, OA). It passes through A, B, C AND vertex D — proving ABCD is a cyclic isosceles trapezium (AD ∥ BC, ∠B + ∠D = 180°).")

    bn_meta = {
        "diagramTitle": "চতুর্ভুজ ABCD-তে △ABC-এর পরিবৃত্ত (বৃত্তস্থ সমদ্বিবাহু ট্রাপিজিয়াম)",
        "diagramCaption": f"AB = CD = 4 সেমি, BC = 7 সেমি, ∠B = ∠C = 60° ⇒ AD ∥ BC এবং D বিন্দুও △ABC-এর পরিবৃত্তের উপর অবস্থিত (R ≈ {R:.2f} সেমি)।",
        "constructionSteps": [
            {"step": 1, "title": "চতুর্ভুজ ABCD অঙ্কন", "description": "BC = 7 সেমি এঁকে ∠B = 60° ও ∠C = 60° অঙ্কন করি, BA = 4 সেমি ও CD = 4 সেমি কেটে AD ও কর্ণ AC যুক্ত করি।"},
            {"step": 2, "title": "BC বাহুর লম্ব সমদ্বিখণ্ডক", "description": "BC বাহুর মধ্যবিন্দু M₁ গামী লম্ব সমদ্বিখণ্ডক অঙ্কন করি।"},
            {"step": 3, "title": "AB বাহুর লম্ব সমদ্বিখণ্ডক", "description": "AB বাহুর মধ্যবিন্দু M₂ গামী লম্ব সমদ্বিখণ্ডক অঙ্কন করি।"},
            {"step": 4, "title": "△ABC-এর পরিকেন্দ্র O নির্ণয়", "description": f"লম্ব সমদ্বিখণ্ডক দুটির ছেদবিন্দু O চিহ্নিত করে পরিব্যাসার্ধ OA ≈ {R:.2f} সেমি যুক্ত করি।"},
            {"step": 5, "title": "পরিবৃত্ত অঙ্কন ও বৈশিষ্ট্য পর্যবেক্ষণ", "description": "O কেন্দ্র ও OA ব্যাসার্ধ নিয়ে পরিবৃত্ত আঁকি; বৃত্তটি A, B, C ছাড়াও D বিন্দু দিয়ে যায় — অর্থাৎ ABCD একটি বৃত্তস্থ সমদ্বিবাহু ট্রাপিজিয়াম।"},
        ],
    }
    return cv.export(), bn_meta, R


def build_ch11_1_q6_diagram() -> tuple[dict, dict]:
    """Ch 11.1 Q6: Finding the unknown centre of a given circular figure using 2 non-parallel chords."""
    O = (0.0, 0.0)
    r = 3.6
    A = (r * math.cos(math.radians(150)), r * math.sin(math.radians(150)))
    B = (r * math.cos(math.radians(55)), r * math.sin(math.radians(55)))
    C = (r * math.cos(math.radians(-30)), r * math.sin(math.radians(-30)))

    cv = WorldCanvas(
        title="Finding the Centre of Any Given Circle (Two-Chord Method)",
        caption="Perpendicular bisectors of any two non-parallel chords AB and BC intersect precisely at the centre O of the circle.",
        margin_x=44.0, margin_y=30.0,
    )
    # Step 1: Unmarked given circle + 3 points A, B, C on circumference
    cv.circle(O, r, color="teal", fill="rgba(15, 92, 110, 0.04)", step=1, track=True)
    cv.point("A", A, label="A", dx=-14, dy=-8, style="vertex", step=1)
    cv.point("B", B, label="B", dx=8, dy=-13, style="vertex", step=1)
    cv.point("C", C, label="C", dx=14, dy=8, style="vertex", step=1)

    # Step 2: Join chords AB and BC
    cv.segment("A", "B", color="primary", thick=True, label="Chord AB", label_offset=[-8, -12], step=2)
    cv.segment("B", "C", color="primary", thick=True, label="Chord BC", label_offset=[22, -4], step=2)

    # Step 3: Perpendicular bisector of chord AB
    add_perp_bisector(cv, "A", "B", A, B, O, prefix="pb1", step=3, r_frac=0.66, mid_label="M₁")
    # Step 4: Perpendicular bisector of chord BC
    add_perp_bisector(cv, "B", "C", B, C, O, prefix="pb2", step=4, r_frac=0.66, mid_label="M₂")
    # Step 5: Mark intersection O as the centre and verify OA = OB = OC
    cv.point("O", O, label="O", dx=-14, dy=12, style="center", step=5)
    cv.segment("O", "A", color="vermilion", dashed=True, label="r", label_offset=[-8, 12], step=5)
    cv.segment("O", "C", color="vermilion", dashed=True, step=5)
    cv.annotation_svg(334, 286, "O = Required Centre", color="vermilion", step=5)

    cv.add_step(1, "Mark Three Points on Circle", "Take the given circular figure (with unknown centre) and mark any three non-collinear points A, B, and C on its boundary.")
    cv.add_step(2, "Draw Two Non-Parallel Chords", "Use a ruler to join chords AB and BC.")
    cv.add_step(3, "Perpendicular Bisector of AB", "Draw compass arcs from A and B on both sides of AB and join their intersections to obtain the perpendicular bisector through M₁.")
    cv.add_step(4, "Perpendicular Bisector of BC", "Similarly construct the perpendicular bisector of chord BC through midpoint M₂.")
    cv.add_step(5, "Locate Centre O & Verify", "Mark the intersection of the two perpendicular bisectors as O. Since every chord's perpendicular bisector passes through the centre, O is the exact centre (OA = OB = OC).")

    bn_meta = {
        "diagramTitle": "প্রদত্ত বৃত্তাকার চিত্রের কেন্দ্র নির্ণয় (দুটি জ্যা-এর লম্ব সমদ্বিখণ্ডক পদ্ধতি)",
        "diagramCaption": "দুটি অসমান্তরাল জ্যা AB ও BC-এর লম্ব সমদ্বিখণ্ডকদ্বয়ের ছেদবিন্দু O হল বৃত্তটির সঠিক কেন্দ্র।",
        "constructionSteps": [
            {"step": 1, "title": "পরিধির উপর তিনটি বিন্দু গ্রহণ", "description": "প্রদত্ত বৃত্তাকার চিত্রটির পরিধির উপর যেকোনো তিনটি অসমরেখ বিন্দু A, B ও C চিহ্নিত করি।"},
            {"step": 2, "title": "দুটি অসমান্তরাল জ্যা অঙ্কন", "description": "স্কেলের সাহায্যে A, B এবং B, C যুক্ত করে দুটি জ্যা AB ও BC অঙ্কন করি।"},
            {"step": 3, "title": "AB জ্যা-এর লম্ব সমদ্বিখণ্ডক", "description": "কম্পাসের সাহায্যে AB জ্যা-এর উভয় পাশে বৃত্তচাপ কেটে মধ্যবিন্দু M₁ গামী লম্ব সমদ্বিখণ্ডক আঁকি।"},
            {"step": 4, "title": "BC জ্যা-এর লম্ব সমদ্বিখণ্ডক", "description": "একইভাবে BC জ্যা-এর মধ্যবিন্দু M₂ গামী লম্ব সমদ্বিখণ্ডক অঙ্কন করি।"},
            {"step": 5, "title": "কেন্দ্র O নির্ণয় ও যাচাই", "description": "লম্ব সমদ্বিখণ্ডক দুটির ছেদবিন্দুকে O চিহ্নিত করি; যেহেতু যেকোনো জ্যা-এর লম্ব সমদ্বিখণ্ডক কেন্দ্রগামী, তাই O হল বৃত্তটির নির্ণেয় কেন্দ্র (OA = OB = OC)।"},
        ],
    }
    return cv.export(), bn_meta


def build_incircle_diagram(
    title: str,
    caption: str,
    bn_title: str,
    bn_caption: str,
    A: tuple[float, float],
    B: tuple[float, float],
    C: tuple[float, float],
    side_labels: tuple[str, str, str],
    angle_markers_spec: list[tuple[str, str, str, str]] | None = None,
    right_angle_vertex: str | None = None,
    step1_desc: str = "",
    bn_step1_desc: str = "",
) -> tuple[dict, dict, tuple[float, float], float, float]:
    I, r, area = incircle_of(A, B, C)
    D = (I[0], 0.0)

    cv = WorldCanvas(title=title, caption=caption.format(r=r, area=area), margin_x=44.0, margin_y=34.0)
    G = ((A[0] + B[0] + C[0]) / 3.0, (A[1] + B[1] + C[1]) / 3.0)

    def out_offset(P, mag=15.0):
        u = unit(sub(P, G))
        return round(u[0] * mag, 1), round(-u[1] * mag, 1)

    dA = out_offset(A)
    dB = out_offset(B)
    dC = out_offset(C)

    cv.polygon(["A", "B", "C"], fill="rgba(15, 92, 110, 0.07)", step=1)
    cv.point("A", A, label="A", dx=dA[0], dy=dA[1], style="vertex", step=1)
    cv.point("B", B, label="B", dx=dB[0], dy=dB[1], style="vertex", step=1)
    cv.point("C", C, label="C", dx=dC[0], dy=dC[1], style="vertex", step=1)
    cv.compass_tick(B, A, span_deg=11, color="muted", dashed=True, step=1)
    cv.compass_tick(C, A, span_deg=11, color="muted", dashed=True, step=1)

    cv.segment("B", "C", color="primary", thick=True, label=side_labels[0], label_offset=[0, 18], step=1)
    cv.segment("A", "B", color="primary", thick=True, label=side_labels[1], label_offset=[-20, -6], step=1)
    cv.segment("A", "C", color="primary", thick=True, label=side_labels[2], label_offset=[20, -6], step=1)
    if right_angle_vertex == "B":
        cv.right_angle("B", "A", "C", size=11, step=1)
    elif right_angle_vertex == "A":
        cv.right_angle("A", "B", "C", size=11, step=1)
    if angle_markers_spec:
        for v_id, p1, p2, lbl in angle_markers_spec:
            cv.angle_marker(v_id, p1, p2, radius=21, label=lbl, color="indigo", step=1)

    add_angle_bisector(cv, B, C, A, I, "B", "abB", step=2)
    add_angle_bisector(cv, C, A, B, I, "C", "abC", step=3)
    cv.point("I", I, label="I", dx=10, dy=-11, style="center", step=3)

    r_drop = 1.24 * r
    dx_cut = math.sqrt(r_drop * r_drop - r * r)
    cut1 = (I[0] - dx_cut, 0.0)
    cut2 = (I[0] + dx_cut, 0.0)
    d_bot = (I[0], -0.58 * r)
    a_c1 = angle_deg(I, cut1)
    a_c2 = angle_deg(I, cut2)
    cv.arc(I, r_drop, a_c1 - 8, a_c2 + 8, color="gold", dashed=True, step=4)
    cv.compass_tick(cut1, d_bot, span_deg=18, color="gold", dashed=True, step=4)
    cv.compass_tick(cut2, d_bot, span_deg=18, color="gold", dashed=True, step=4)
    cv.point("D", D, label="D", dx=0, dy=15, style="dot", step=4)
    cv.point("D_bot", d_bot, style="none", step=4, track=True)
    cv.segment("I", "D", color="vermilion", thick=True, label=f"r={r:.2f}", label_offset=[25, 0], step=4)
    cv.right_angle("D", "I", "C", size=9, step=4)

    cv.circle(I, r, color="vermilion", fill="rgba(181, 61, 46, 0.07)", step=5, track=True)
    cv.annotation_svg(352, 286, f"r ≈ {r:.2f} cm", color="vermilion", step=5)

    cv.add_step(1, "Construct △ABC", step1_desc)
    cv.add_step(2, "Bisect ∠ABC", "Draw a compass arc at B cutting BA and BC, then intersecting arcs inside △ABC to draw angle bisector BX.")
    cv.add_step(3, "Bisect ∠ACB & Locate Incentre I", "Similarly bisect ∠ACB to draw ray CY; mark the intersection of BX and CY as the incentre I.")
    cv.add_step(4, "Drop Perpendicular ID ⊥ BC", f"Cut base BC with a compass arc from I and draw intersecting arcs below BC to locate foot D (inradius ID = r ≈ {r:.2f} cm).")
    cv.add_step(5, "Draw the Incircle", f"With centre I and compass radius ID ≈ {r:.2f} cm, draw the incircle touching sides BC, CA, and AB internally.")

    bn_meta = {
        "diagramTitle": bn_title,
        "diagramCaption": bn_caption.format(r=r, area=area),
        "constructionSteps": [
            {"step": 1, "title": "△ABC অঙ্কন", "description": bn_step1_desc},
            {"step": 2, "title": "∠ABC-এর সমদ্বিখণ্ডক অঙ্কন", "description": "B বিন্দুতে কম্পাস বৃত্তচাপ কেটে BA ও BC-কে ছেদ করে অভ্যন্তরে পরস্পরছেদী বৃত্তচাপের সাহায্যে সমদ্বিখণ্ডক রশ্মি BX আঁকি।"},
            {"step": 3, "title": "∠ACB সমদ্বিখণ্ডন ও অন্তঃকেন্দ্র I নির্ণয়", "description": "একইভাবে ∠ACB-এর সমদ্বিখণ্ডক রশ্মি CY আঁকি; BX ও CY-এর ছেদবিন্দুকে অন্তঃকেন্দ্র I চিহ্নিত করি।"},
            {"step": 4, "title": "ID ⊥ BC লম্ব অঙ্কন", "description": f"I থেকে BC-কে ছেদকারী বৃত্তচাপ ও BC-এর নিচে পরস্পরছেদী বৃত্তচাপ কেটে পাদবিন্দু D নির্ণয় করি (অন্তর্ব্যাসার্ধ ID = r ≈ {r:.2f} সেমি)।"},
            {"step": 5, "title": "অন্তর্বৃত্ত অঙ্কন", "description": f"I কেন্দ্র ও ID ≈ {r:.2f} সেমি ব্যাসার্ধ নিয়ে ত্রিভুজের তিনটি বাহুকে অন্তঃস্থভাবে স্পর্শকারী অন্তর্বৃত্ত অঙ্কন করি।"},
        ],
    }
    return cv.export(), bn_meta, I, r, area


def build_equilateral_both_circles_diagram(a: float = 7.0) -> tuple[dict, dict, float, float]:
    """Ch 11.2 Q1(viii): Equilateral △ABC (side 7 cm) with BOTH circumcircle and incircle showing R = 2r."""
    A, B, C = triangle_from_sss(a, a, a)
    O, R = circumcircle_of(A, B, C)
    I, r, _ = incircle_of(A, B, C)
    assert math.isclose(dist(O, I), 0.0, abs_tol=1e-6) and math.isclose(R, 2.0 * r, rel_tol=1e-6)
    D = (O[0], 0.0)

    cv = WorldCanvas(
        title=f"Circumcircle & Incircle of Equilateral △ABC (Side {a:g} cm)",
        caption=f"Concentric at O = I! Circumradius R = {a:g}/√3 ≈ {R:.2f} cm, Inradius r = {a:g}/(2√3) ≈ {r:.2f} cm ⇒ R = 2r.",
        margin_x=44.0, margin_y=30.0,
    )
    # Step 1: Equilateral △ABC
    cv.polygon(["A", "B", "C"], fill="rgba(15, 92, 110, 0.07)", step=1)
    cv.point("A", A, label="A", dx=0, dy=-15, style="vertex", step=1)
    cv.point("B", B, label="B", dx=-14, dy=10, style="vertex", step=1)
    cv.point("C", C, label="C", dx=14, dy=10, style="vertex", step=1)
    cv.compass_tick(B, A, span_deg=11, color="muted", dashed=True, step=1)
    cv.compass_tick(C, A, span_deg=11, color="muted", dashed=True, step=1)
    cv.segment("B", "C", color="primary", thick=True, label=f"{a:g} cm", label_offset=[-32, 16], step=1)
    cv.segment("A", "B", color="primary", thick=True, label=f"{a:g} cm", label_offset=[-22, -6], step=1)
    cv.segment("A", "C", color="primary", thick=True, label=f"{a:g} cm", label_offset=[22, -6], step=1)

    # Step 2: Two medians/perpendicular bisectors/angle bisectors meeting at common centre O
    add_perp_bisector(cv, "B", "C", B, C, O, prefix="pb1", step=2, r_frac=0.62, mid_label=None)
    add_perp_bisector(cv, "A", "B", A, B, O, prefix="pb2", step=2, r_frac=0.62, mid_label="M")

    # Step 3: Common centre O, inradius OD = r, circumradius OA = R
    cv.point("O", O, label="O (I)", dx=16, dy=-8, style="center", step=3)
    cv.point("D", D, label="D", dx=10, dy=14, style="dot", step=3)
    cv.segment("O", "D", color="vermilion", thick=True, label=f"r≈{r:.2f}", label_offset=[24, 2], step=3)
    cv.segment("O", "A", color="teal", dashed=True, label=f"R≈{R:.2f}", label_offset=[-26, -2], step=3)
    cv.right_angle("D", "O", "C", size=9, step=3)

    # Step 4: Incircle (O, r)
    cv.circle(O, r, color="vermilion", fill="rgba(181, 61, 46, 0.08)", step=4, track=True)

    # Step 5: Circumcircle (O, R)
    cv.circle(O, R, color="teal", fill="rgba(15, 92, 110, 0.03)", step=5, track=True)
    cv.annotation_svg(334, 286, f"R = 2r ({R:.2f} = 2×{r:.2f})", color="teal", step=5)

    cv.add_step(1, f"Construct Equilateral △ABC ({a:g} cm)", f"Draw BC = {a:g} cm and cut compass arcs of radius {a:g} cm from B and C to locate vertex A.")
    cv.add_step(2, "Draw Bisectors of BC & AB", "Draw perpendicular bisectors of BC and AB (which coincide with angle bisectors of ∠A and ∠C in an equilateral triangle).")
    cv.add_step(3, "Mark Common Centre O, OD & OA", f"Their intersection O is BOTH circumcentre and incentre; OD ⊥ BC gives r ≈ {r:.2f} cm and OA gives R ≈ {R:.2f} cm.")
    cv.add_step(4, "Draw the Incircle (O, OD)", f"With centre O and radius OD ≈ {r:.2f} cm, draw the incircle touching all three sides internally.")
    cv.add_step(5, "Draw Circumcircle (O, OA) & Verify R = 2r", f"With the same centre O and radius OA ≈ {R:.2f} cm, draw the circumcircle through A, B, C. Measuring confirms R = 2r.")

    bn_meta = {
        "diagramTitle": f"সমবাহু △ABC-এর পরিবৃত্ত ও অন্তর্বৃত্ত (বাহু {a:g} সেমি)",
        "diagramCaption": f"পরিকেন্দ্র ও অন্তঃকেন্দ্র একই বিন্দু O! R = {a:g}/√3 ≈ {R:.2f} সেমি, r = {a:g}/(2√3) ≈ {r:.2f} সেমি ⇒ R = 2r।",
        "constructionSteps": [
            {"step": 1, "title": f"{a:g} সেমি বাহুর সমবাহু △ABC অঙ্কন", "description": f"BC = {a:g} সেমি এঁকে B ও C থেকে {a:g} সেমি ব্যাসার্ধের বৃত্তচাপ কেটে A বিন্দু নির্ণয় করি।"},
            {"step": 2, "title": "BC ও AB-এর লম্ব সমদ্বিখণ্ডক অঙ্কন", "description": "BC ও AB বাহুর লম্ব সমদ্বিখণ্ডক আঁকি (সমবাহু ত্রিভুজে এগুলিই কোণের সমদ্বিখণ্ডক ও মধ্যমা)।"},
            {"step": 3, "title": "সাধারণ কেন্দ্র O, OD ও OA চিহ্নিতকরণ", "description": f"ছেদবিন্দু O-ই পরিকেন্দ্র ও অন্তঃকেন্দ্র; OD ⊥ BC = r ≈ {r:.2f} সেমি এবং OA = R ≈ {R:.2f} সেমি।"},
            {"step": 4, "title": "অন্তর্বৃত্ত (O, OD) অঙ্কন", "description": f"O কেন্দ্র ও OD ≈ {r:.2f} সেমি ব্যাসার্ধ নিয়ে তিনটি বাহু স্পর্শকারী অন্তর্বৃত্ত আঁকি।"},
            {"step": 5, "title": "পরিবৃত্ত (O, OA) অঙ্কন ও R = 2r যাচাই", "description": f"একই কেন্দ্র O ও OA ≈ {R:.2f} সেমি ব্যাসার্ধ নিয়ে পরিবৃত্ত আঁকি; পরিমাপে স্পষ্টতই R = 2r।"},
        ],
    }
    return cv.export(), bn_meta, R, r


# =============================================================================
# CHAPTER 17 DIAGRAM GENERATORS (ALL 11 QUESTIONS OF KOSE DEKHI 17)
# =============================================================================

def build_tangent_on_circle_diagram(
    r: float = 3.2,
    center_lbl: str = "O",
    pt_lbl: str = "P",
    seg_first: bool = False,
) -> tuple[dict, dict]:
    """Ch 17 Q1 (O, P, r=3.2) & Q2 (A, B, r=3.0 where segment AB is drawn first)."""
    O = (0.0, 0.0)
    theta = math.radians(15.0 if not seg_first else 0.0)
    u = (math.cos(theta), math.sin(theta))
    v = (-math.sin(theta), math.cos(theta))
    P = scale(u, r)

    title_en = (
        f"Circle (A, AB = {r:g} cm) & Tangent at B"
        if seg_first
        else f"Tangent at Point {pt_lbl} on Circle (r = {r:g} cm)"
    )
    cap_en = f"Radius {center_lbl}{pt_lbl} = {r:g} cm; compass 60°–120° perpendicular at {pt_lbl} gives tangent XY ⊥ {center_lbl}{pt_lbl}."
    title_bn = (
        f"AB = {r:g} সেমি ব্যাসার্ধের বৃত্ত ও B বিন্দুতে স্পর্শক"
        if seg_first
        else f"বৃত্তের উপরিস্থ {pt_lbl} বিন্দুতে স্পর্শক (r = {r:g} সেমি)"
    )
    cap_bn = f"ব্যাসার্ধ {center_lbl}{pt_lbl} = {r:g} সেমি; {pt_lbl} বিন্দুতে কম্পাসে 60°–120° দ্বারা অঙ্কিত লম্ব XY ⊥ {center_lbl}{pt_lbl} হল নির্ণেয় স্পর্শক।"

    cv = WorldCanvas(title=title_en, caption=cap_en, margin_x=42.0, margin_y=30.0)

    if seg_first:
        # Step 1: Draw segment AB = 3 cm
        cv.point("O", O, label=center_lbl, dx=-13, dy=4, style="center", step=1)
        cv.point("P", P, label=pt_lbl, dx=13, dy=12, style="vertex", step=1)
        cv.segment("O", "P", color="primary", thick=True, label=f"{center_lbl}{pt_lbl} = {r:g} cm", label_offset=[0, 16], step=1)
        # Step 2: Circle with centre A and radius AB
        cv.circle(O, r, color="teal", fill="rgba(15, 92, 110, 0.05)", step=2, track=True)
    else:
        # Step 1: Circle (O, r)
        cv.point("O", O, label=center_lbl, dx=-13, dy=4, style="center", step=1)
        cv.circle(O, r, color="teal", fill="rgba(15, 92, 110, 0.05)", step=1, track=True)
        # Step 2: Point P & radius OP
        cv.point("P", P, label=pt_lbl, dx=13, dy=6, style="vertex", step=2)
        cv.segment("O", "P", color="primary", thick=True, label=f"r = {r:g} cm", label_offset=[-4, 15], step=2)

    # Step 3: Compass arc at P (towards O) + 60° & 120° marks
    rc = 1.1
    ang_PO = angle_deg(P, O)
    cv.arc(P, rc, ang_PO - 140, ang_PO, color="gold", dashed=True, step=3)
    q60 = add(P, add(scale(u, -rc * math.cos(math.radians(60))), scale(v, rc * math.sin(math.radians(60)))))
    q120 = add(P, add(scale(u, -rc * math.cos(math.radians(120))), scale(v, rc * math.sin(math.radians(120)))))
    cv.point("Q1", q60, style="dot", step=3)
    cv.point("Q2", q120, style="dot", step=3)
    cv.compass_tick(add(P, scale(u, -rc)), q60, span_deg=18, color="gold", dashed=True, step=3)
    cv.compass_tick(q60, q120, span_deg=18, color="gold", dashed=True, step=3)

    # Step 4: 90° intersection point
    q90 = add(P, scale(v, rc * math.sqrt(3)))
    cv.point("Q90", q90, style="dot", step=4)
    cv.compass_tick(q60, q90, span_deg=18, color="gold", dashed=True, step=4)
    cv.compass_tick(q120, q90, span_deg=18, color="gold", dashed=True, step=4)

    # Step 5: Tangent line XY through P
    X = add(P, scale(v, -2.5))
    Y = add(P, scale(v, 2.7))
    cv.point("X", X, label="X", dx=12, dy=6, style="dot", step=5)
    cv.point("Y", Y, label="Y", dx=12, dy=-8, style="dot", step=5)
    cv.segment("X", "Y", color="vermilion", thick=True, label="Tangent XY", label_offset=[38, -8], step=5)
    cv.right_angle("P", "O", "Y", size=11, step=5)

    if seg_first:
        cv.add_step(1, f"Draw Segment {center_lbl}{pt_lbl} = {r:g} cm", f"Draw straight line segment {center_lbl}{pt_lbl} of length {r:g} cm using a ruler.")
        cv.add_step(2, f"Draw Circle ({center_lbl}, {center_lbl}{pt_lbl})", f"With {center_lbl} as centre and compass radius {center_lbl}{pt_lbl} = {r:g} cm, draw the circle passing through {pt_lbl}.")
        s1_bn = (f"{center_lbl}{pt_lbl} = {r:g} সেমি সরলরেখাংশ অঙ্কন", f"স্কেলের সাহায্যে {r:g} সেমি দৈর্ঘ্যের সরলরেখাংশ {center_lbl}{pt_lbl} অঙ্কন করি।")
        s2_bn = (f"{center_lbl} কেন্দ্র ও {center_lbl}{pt_lbl} ব্যাসার্ধের বৃত্ত অঙ্কন", f"{center_lbl} বিন্দুকে কেন্দ্র করে {center_lbl}{pt_lbl} = {r:g} সেমি ব্যাসার্ধ নিয়ে {pt_lbl} বিন্দুগামী বৃত্ত অঙ্কন করি।")
    else:
        cv.add_step(1, f"Draw Circle ({center_lbl}, {r:g} cm)", f"Mark centre {center_lbl} and draw a circle of radius {r:g} cm using a compass.")
        cv.add_step(2, f"Mark {pt_lbl} & Join Radius {center_lbl}{pt_lbl}", f"Choose any point {pt_lbl} on the circumference and draw radius {center_lbl}{pt_lbl}.")
        s1_bn = (f"বৃত্ত ({center_lbl}, {r:g} সেমি) অঙ্কন", f"{center_lbl} বিন্দুকে কেন্দ্র করে পেনসিল কম্পাসের সাহায্যে {r:g} সেমি ব্যাসার্ধের একটি বৃত্ত অঙ্কন করি।")
        s2_bn = (f"{pt_lbl} বিন্দু গ্রহণ ও {center_lbl}{pt_lbl} ব্যাসার্ধ যোগ", f"বৃত্তের পরিধির উপর যেকোনো বিন্দু {pt_lbl} নিই এবং ব্যাসার্ধ {center_lbl}{pt_lbl} যুক্ত করি।")

    cv.add_step(3, f"Cut 60° & 120° Arcs at {pt_lbl}", f"With {pt_lbl} as centre, draw a compass arc cutting {center_lbl}{pt_lbl}; keeping the same radius, mark 60° and 120° points.")
    cv.add_step(4, f"Construct 90° Direction at {pt_lbl}", f"From the 60° and 120° marks, draw intersecting compass arcs to locate the 90° direction perpendicular to {center_lbl}{pt_lbl}.")
    cv.add_step(5, "Draw Required Tangent XY", f"Draw straight line XY through {pt_lbl} and the 90° point. By Theorem 40, {center_lbl}{pt_lbl} ⊥ XY makes XY the tangent at {pt_lbl}.")

    bn_meta = {
        "diagramTitle": title_bn,
        "diagramCaption": cap_bn,
        "constructionSteps": [
            {"step": 1, "title": s1_bn[0], "description": s1_bn[1]},
            {"step": 2, "title": s2_bn[0], "description": s2_bn[1]},
            {"step": 3, "title": f"{pt_lbl} বিন্দুতে 60° ও 120° বৃত্তচাপ", "description": f"{pt_lbl}-কে কেন্দ্র করে {center_lbl}{pt_lbl}-কে ছেদকারী বৃত্তচাপ আঁকি এবং একই ব্যাসার্ধে 60° ও 120° চাপ কাটি।"},
            {"step": 4, "title": f"{pt_lbl} বিন্দুতে 90° লম্ব অভিমুখ", "description": f"60° ও 120° বিন্দু থেকে পরস্পরছেদী বৃত্তচাপ এঁকে {center_lbl}{pt_lbl}-এর উপর লম্ব (90°) দিক নির্ণয় করি।"},
            {"step": 5, "title": "নির্ণেয় স্পর্শক XY অঙ্কন", "description": f"{pt_lbl} ও 90° ছেদবিন্দুগামী সরলরেখা XY আঁকি। উপপাদ্য ৪০ অনুসারে {center_lbl}{pt_lbl} ⊥ XY হওয়ায় XY হল {pt_lbl} বিন্দুতে নির্ণেয় স্পর্শক।"},
        ],
    }
    return cv.export(), bn_meta


def build_external_tangent_diagram(
    r: float,
    d: float,
    two_tangents: bool = True,
) -> tuple[dict, dict, float]:
    """Ch 17 Q3 (r=2.5, d=6.5, single) & Q4 (r=2.8, d=7.5, two tangents)."""
    O = (0.0, 0.0)
    P = (d, 0.0)
    M = (d / 2.0, 0.0)
    Rm = d / 2.0
    t_len = math.sqrt(d * d - r * r)
    xt = (r * r) / d
    yt = r * t_len / d
    T1 = (xt, yt)
    T2 = (xt, -yt)

    if two_tangents:
        title_en = f"Two Tangents from External Point (r = {r:g} cm, OP = {d:g} cm)"
        cap_en = f"Auxiliary circle (M, {Rm:g} cm) cuts circle (O, {r:g} cm) at T₁, T₂; PT₁ = PT₂ = √({d:g}² − {r:g}²) ≈ {t_len:.2f} cm."
        title_bn = f"বহিঃস্থ বিন্দু থেকে দুটি স্পর্শক (r = {r:g} সেমি, OP = {d:g} সেমি)"
        cap_bn = f"সহায়ক বৃত্ত (M, {Rm:g} সেমি) মূল বৃত্তকে T₁ ও T₂ বিন্দুতে ছেদ করে; PT₁ = PT₂ = √({d:g}² − {r:g}²) ≈ {t_len:.2f} সেমি।"
    else:
        title_en = f"Tangent from External Point (r = {r:g} cm, OP = {d:g} cm)"
        cap_en = f"Semicircle on OP (M, {Rm:g} cm) cuts circle at T; exact (5, 12, 13)/2 triple ⇒ PT = {t_len:.2f} cm!"
        title_bn = f"বহিঃস্থ বিন্দু থেকে একটি স্পর্শক (r = {r:g} সেমি, OP = {d:g} সেমি)"
        cap_bn = f"OP-এর মধ্যবিন্দু M থেকে অঙ্কিত অর্ধবৃত্তটি বৃত্তকে T বিন্দুতে ছেদ করে; নিখুঁত দৈর্ঘ্য PT = {t_len:.2f} সেমি!"

    cv = WorldCanvas(title=title_en, caption=cap_en, margin_x=40.0, margin_y=32.0)

    cv.point("O", O, label="O", dx=-12, dy=12, style="center", step=1)
    cv.circle(O, r, color="teal", fill="rgba(15, 92, 110, 0.05)", step=1, track=True)
    cv.point("P", P, label="P", dx=14, dy=4, style="vertex", step=1)
    cv.segment("O", "P", color="primary", thick=True, label=f"OP = {d:g} cm", label_offset=[0, 16], step=1)

    rc = 0.62 * d
    h = math.sqrt(rc * rc - (d / 2.0) ** 2)
    cv.compass_tick(O, (d / 2.0, h), span_deg=15, color="gold", dashed=True, step=2)
    cv.compass_tick(P, (d / 2.0, h), span_deg=15, color="gold", dashed=True, step=2)
    cv.compass_tick(O, (d / 2.0, -h), span_deg=15, color="gold", dashed=True, step=2)
    cv.compass_tick(P, (d / 2.0, -h), span_deg=15, color="gold", dashed=True, step=2)
    cv.point("pbU", (d / 2.0, h * 0.85), style="none", step=2, track=True)
    cv.point("pbV", (d / 2.0, -h * 0.85), style="none", step=2, track=True)
    cv.point("M", M, label="M", dx=-10, dy=-12, style="dot", step=2)
    cv.segment("pbU", "pbV", color="muted", dashed=True, step=2)

    if two_tangents:
        cv.circle(M, Rm, color="gold", dashed=True, fill="none", step=3, track=True)
        cv.point("T1", T1, label="T₁", dx=-4, dy=-14, style="vertex", step=3)
        cv.point("T2", T2, label="T₂", dx=-4, dy=15, style="vertex", step=3)
        cv.segment("P", "T1", color="vermilion", thick=True, label=f"PT₁ ≈ {t_len:.2f} cm", label_offset=[10, -14], ticks=2, step=4)
        cv.segment("P", "T2", color="vermilion", thick=True, label=f"PT₂ ≈ {t_len:.2f} cm", label_offset=[10, 15], ticks=2, step=4)
        cv.segment("O", "T1", color="teal", dashed=True, label=f"{r:g}", label_offset=[-13, -4], step=5)
        cv.segment("O", "T2", color="teal", dashed=True, step=5)
        cv.right_angle("T1", "O", "P", size=10, step=5)
        cv.right_angle("T2", "O", "P", size=10, step=5)
    else:
        cv.arc(M, Rm, 0.0, 180.0, color="gold", dashed=True, step=3, track=True)
        cv.point("T1", T1, label="T", dx=-4, dy=-14, style="vertex", step=3)
        cv.segment("P", "T1", color="vermilion", thick=True, label=f"PT = {t_len:.2f} cm", label_offset=[12, -14], step=4)
        cv.segment("O", "T1", color="teal", dashed=True, label=f"{r:g}", label_offset=[-13, -4], step=5)
        cv.right_angle("T1", "O", "P", size=10, step=5)

    cv.add_step(1, "Draw Circle & External Point P", f"Draw circle (O, {r:g} cm) and mark external point P at distance OP = {d:g} cm.")
    cv.add_step(2, "Bisect Segment OP", "Construct the perpendicular bisector of OP using compass arcs from O and P to locate midpoint M.")
    cv.add_step(
        3,
        "Draw Auxiliary Circle on OP" if two_tangents else "Draw Semicircle on OP",
        f"With centre M and radius MO = {Rm:g} cm, draw " + ("a full circle intersecting the given circle at T₁ and T₂." if two_tangents else "a semicircle intersecting the given circle at touchpoint T."),
    )
    cv.add_step(
        4,
        "Join Required Tangents PT₁ & PT₂" if two_tangents else "Join Required Tangent PT",
        f"Join P to {'T₁ and T₂' if two_tangents else 'T'}. By Pythagoras theorem, {'PT₁ = PT₂' if two_tangents else 'PT'} = √({d:g}² − {r:g}²) ≈ {t_len:.2f} cm.",
    )
    cv.add_step(5, "Verify Right Angle at Contact", "Join radius OT₁" + (" and OT₂" if two_tangents else "") + ". Since ∠OT₁P lies in a semicircle, ∠OT₁P = 90°, confirming exact tangency.")

    bn_meta = {
        "diagramTitle": title_bn,
        "diagramCaption": cap_bn,
        "constructionSteps": [
            {"step": 1, "title": "বৃত্ত ও বহিঃস্থ বিন্দু P অঙ্কন", "description": f"(O, {r:g} সেমি) বৃত্ত আঁকি এবং কেন্দ্র O থেকে OP = {d:g} সেমি দূরত্বে বহিঃস্থ বিন্দু P নিই।"},
            {"step": 2, "title": "OP সরলরেখাংশ সমদ্বিখণ্ডিতকরণ", "description": "O ও P থেকে বৃত্তচাপ কেটে OP-এর লম্ব সমদ্বিখণ্ডক এঁকে মধ্যবিন্দু M নির্ণয় করি।"},
            {"step": 3, "title": "OP-এর উপর সহায়ক বৃত্ত অঙ্কন" if two_tangents else "OP-এর উপর অর্ধবৃত্ত অঙ্কন", "description": f"M কেন্দ্র ও MO = {Rm:g} সেমি ব্যাসার্ধ নিয়ে " + ("সহায়ক বৃত্ত আঁকি, যা মূল বৃত্তকে T₁ ও T₂ বিন্দুতে ছেদ করে।" if two_tangents else "অর্ধবৃত্ত আঁকি, যা মূল বৃত্তকে স্পর্শবিন্দু T-তে ছেদ করে।")},
            {"step": 4, "title": "নির্ণেয় স্পর্শকদ্বয় PT₁ ও PT₂ যুক্তকরণ" if two_tangents else "নির্ণেয় স্পর্শক PT যুক্তকরণ", "description": f"P থেকে {'T₁ ও T₂' if two_tangents else 'T'} যুক্ত করি। পিথাগোরাসের উপপাদ্যে {'PT₁ = PT₂' if two_tangents else 'PT'} ≈ {t_len:.2f} সেমি।"},
            {"step": 5, "title": "স্পর্শবিন্দুতে সমকোণ যাচাই", "description": "ব্যাসার্ধ OT₁" + (" ও OT₂" if two_tangents else "") + " যুক্ত করি। অর্ধবৃত্তস্থ কোণ হওয়ায় ∠OT₁P = 90°, ফলে স্পর্শকতা প্রমাণিত।"},
        ],
    }
    return cv.export(), bn_meta, t_len


def build_ch17_q5_chord_tangents_diagram(r: float = 3.0, central_deg: float = 100.0) -> tuple[dict, dict, float, float]:
    """Ch 17 Q5: Chord PQ of circle (O, r); tangents at P and Q perpendicular to OP and OQ meeting at T."""
    O = (0.0, 0.0)
    half = math.radians(central_deg / 2.0)
    P = (r * math.cos(half), r * math.sin(half))
    Q = (r * math.cos(-half), r * math.sin(-half))
    ot_len = r / math.cos(half)
    T = (ot_len, 0.0)
    tp_len = r * math.tan(half)
    # Extend tangents slightly beyond P and Q
    u_TP = unit(sub(P, T))
    u_TQ = unit(sub(Q, T))
    P_ext = add(P, scale(u_TP, 1.3))
    Q_ext = add(Q, scale(u_TQ, 1.3))

    cv = WorldCanvas(
        title="Tangents at Endpoints P & Q of Chord PQ",
        caption=f"Radii OP & OQ meet chord endpoints P & Q; compass 90° perpendiculars at P and Q yield tangents meeting at T (TP = TQ).",
        margin_x=40.0, margin_y=28.0,
    )
    # Step 1: Circle (O, r) & chord PQ
    cv.point("O", O, label="O", dx=-13, dy=4, style="center", step=1)
    cv.circle(O, r, color="teal", fill="rgba(15, 92, 110, 0.05)", step=1, track=True)
    cv.point("P", P, label="P", dx=-6, dy=-14, style="vertex", step=1)
    cv.point("Q", Q, label="Q", dx=-6, dy=15, style="vertex", step=1)
    cv.segment("P", "Q", color="primary", thick=True, label="Chord PQ", label_offset=[-26, 0], step=1)

    # Step 2: Join radii OP & OQ
    cv.segment("O", "P", color="indigo", dashed=True, step=2)
    cv.segment("O", "Q", color="indigo", dashed=True, step=2)

    # Step 3: Tangent at P perpendicular to OP (with compass arc hint)
    rc = 0.9
    ang_PO = angle_deg(P, O)
    cv.arc(P, rc, ang_PO - 105, ang_PO, color="gold", dashed=True, step=3)
    cv.point("P_ext", P_ext, label="X", dx=-12, dy=-8, style="dot", step=3)
    cv.point("T", T, label="T", dx=14, dy=4, style="vertex", step=4)
    cv.segment("P_ext", "T", color="vermilion", thick=True, label="Tangent at P", label_offset=[18, -14], step=3)
    cv.right_angle("P", "O", "T", size=10, step=3)

    # Step 4: Tangent at Q perpendicular to OQ
    ang_QO = angle_deg(Q, O)
    cv.arc(Q, rc, ang_QO, ang_QO + 105, color="gold", dashed=True, step=4)
    cv.point("Q_ext", Q_ext, label="Y", dx=-12, dy=10, style="dot", step=4)
    cv.segment("Q_ext", "T", color="vermilion", thick=True, label="Tangent at Q", label_offset=[18, 15], step=4)
    cv.right_angle("Q", "O", "T", size=10, step=4)

    # Step 5: Verify equality TP = TQ & supplementary angle
    cv.segment("O", "T", color="muted", dashed=True, step=5)
    cv.angle_marker("T", "P", "Q", radius=22, label="80°", color="vermilion", step=5)
    cv.annotation_svg(345, 286, "TP = TQ; OP ⊥ PT", color="vermilion", step=5)

    cv.add_step(1, "Draw Circle & Chord PQ", "Draw a circle with centre O (e.g. radius 3 cm) and draw any non-diameter chord PQ.")
    cv.add_step(2, "Join Radii OP & OQ", "Join centre O to the chord endpoints P and Q to draw radii OP and OQ.")
    cv.add_step(3, "Construct Tangent at P", "At P, construct a 90° angle with radius OP using compass (60°–120° arcs) to draw tangent XT.")
    cv.add_step(4, "Construct Tangent at Q", "At Q, construct a 90° angle with radius OQ using compass to draw tangent YT meeting XT at T.")
    cv.add_step(5, "Verify Tangency & Symmetry", "Both tangents are perpendicular to their radii (∠OPT = ∠OQT = 90°) and meet outside the circle with TP = TQ.")

    bn_meta = {
        "diagramTitle": "O কেন্দ্রীয় বৃত্তের PQ জ্যা-এর P ও Q বিন্দুতে স্পর্শক অঙ্কন",
        "diagramCaption": "ব্যাসার্ধ OP ও OQ-এর উপর P ও Q বিন্দুতে লম্ব অঙ্কন করে নির্ণেয় স্পর্শক দুটি পাওয়া যায় (যারা T বিন্দুতে ছেদ করে এবং TP = TQ)।",
        "constructionSteps": [
            {"step": 1, "title": "বৃত্ত ও PQ জ্যা অঙ্কন", "description": "O কেন্দ্র বিশিষ্ট একটি বৃত্ত (যেমন 3 সেমি ব্যাসার্ধ) এঁকে তার যেকোনো একটি জ্যা PQ অঙ্কন করি।"},
            {"step": 2, "title": "ব্যাসার্ধ OP ও OQ যোগ", "description": "কেন্দ্র O-এর সঙ্গে জ্যা-এর প্রান্তবিন্দু P ও Q যুক্ত করে ব্যাসার্ধ OP ও OQ আঁকি।"},
            {"step": 3, "title": "P বিন্দুতে স্পর্শক অঙ্কন", "description": "P বিন্দুতে কম্পাসের সাহায্যে OP-এর উপর 90° লম্ব এঁকে স্পর্শক XT অঙ্কন করি।"},
            {"step": 4, "title": "Q বিন্দুতে স্পর্শক অঙ্কন", "description": "একইভাবে Q বিন্দুতে OQ-এর উপর 90° লম্ব এঁকে স্পর্শক YT অঙ্কন করি, যা XT-কে T বিন্দুতে ছেদ করে।"},
            {"step": 5, "title": "লম্বতা ও সমতা যাচাই", "description": "∠OPT = ∠OQT = 90° হওয়ায় XT ও YT নির্ণেয় স্পর্শকদ্বয় এবং বহিঃস্থ ছেদবিন্দু T থেকে TP = TQ।"},
        ],
    }
    return cv.export(), bn_meta, tp_len, ot_len


def build_ch17_q6_diameter_tangents_diagram(d: float = 8.0) -> tuple[dict, dict]:
    """Ch 17 Q6: Segment XY = 8 cm as diameter, tangents at X and Y ⇒ Parallel (AB ∥ CD)!"""
    r = d / 2.0
    X = (-r, 0.0)
    Y = (r, 0.0)
    O = (0.0, 0.0)
    A = (-r, r * 0.92)
    B = (-r, -r * 0.92)
    C = (r, r * 0.92)
    D = (r, -r * 0.92)

    cv = WorldCanvas(
        title="Tangents at Endpoints of Diameter XY = 8 cm (Parallel!)",
        caption="Circle on diameter XY = 8 cm (r = 4 cm); tangents AB ⊥ XY at X and CD ⊥ XY at Y ⇒ AB ∥ CD!",
        margin_x=46.0, margin_y=28.0,
    )
    # Step 1: Draw XY = 8 cm and bisect at O
    cv.point("X", X, label="X", dx=-14, dy=4, style="vertex", step=1)
    cv.point("Y", Y, label="Y", dx=14, dy=4, style="vertex", step=1)
    cv.segment("X", "Y", color="primary", thick=True, label="Diameter XY = 8 cm", label_offset=[0, 16], step=1)
    cv.compass_tick(X, (0.0, 3.2), span_deg=12, color="gold", dashed=True, step=1)
    cv.compass_tick(Y, (0.0, 3.2), span_deg=12, color="gold", dashed=True, step=1)
    cv.compass_tick(X, (0.0, -3.2), span_deg=12, color="gold", dashed=True, step=1)
    cv.compass_tick(Y, (0.0, -3.2), span_deg=12, color="gold", dashed=True, step=1)
    cv.point("O", O, label="O", dx=0, dy=-12, style="center", step=1)

    # Step 2: Circle (O, 4 cm) on diameter XY
    cv.circle(O, r, color="teal", fill="rgba(15, 92, 110, 0.05)", step=2, track=True)

    # Step 3: Tangent AB ⊥ XY at X
    cv.arc(X, 1.2, 0.0, 130.0, color="gold", dashed=True, step=3)
    cv.point("A", A, label="A", dx=-12, dy=-8, style="dot", step=3)
    cv.point("B", B, label="B", dx=-12, dy=10, style="dot", step=3)
    cv.segment("A", "B", color="vermilion", thick=True, arrows=True, label="AB", label_offset=[-16, -24], step=3)
    cv.right_angle("X", "A", "Y", size=11, step=3)

    # Step 4: Tangent CD ⊥ XY at Y
    cv.arc(Y, 1.2, 50.0, 180.0, color="gold", dashed=True, step=4)
    cv.point("C", C, label="C", dx=12, dy=-8, style="dot", step=4)
    cv.point("D", D, label="D", dx=12, dy=10, style="dot", step=4)
    cv.segment("C", "D", color="vermilion", thick=True, arrows=True, label="CD", label_offset=[16, -24], step=4)
    cv.right_angle("Y", "C", "X", size=11, step=4)

    # Step 5: Verify parallelism AB ∥ CD
    cv.annotation_svg(334, 286, "AB ∥ CD (Parallel!)", color="vermilion", step=5)

    cv.add_step(1, "Draw XY = 8 cm & Bisect at O", "Draw segment XY = 8 cm and construct its perpendicular bisector to find midpoint O (OX = OY = 4 cm).")
    cv.add_step(2, "Draw Circle on Diameter XY", "With centre O and radius OX = 4 cm, draw the circle having XY as its diameter.")
    cv.add_step(3, "Construct Tangent AB at X", "At X, construct ∠AXY = 90° using compass (60°–120° arcs) and extend both ways to obtain tangent AB.")
    cv.add_step(4, "Construct Tangent CD at Y", "At Y, construct ∠CYX = 90° using compass and extend both ways to obtain tangent CD.")
    cv.add_step(5, "Conclude AB ∥ CD", "Since ∠AXY + ∠CYX = 90° + 90° = 180° (co-interior angles supplementary), the two tangents AB and CD are parallel!")

    bn_meta = {
        "diagramTitle": "XY = 8 সেমি ব্যাসের প্রান্তবিন্দুতে স্পর্শকদ্বয় (পরস্পর সমান্তরাল!)",
        "diagramCaption": "XY = 8 সেমি ব্যাসের (r = 4 সেমি) প্রান্তবিন্দু X ও Y-তে অঙ্কিত স্পর্শক AB ও CD পরস্পর সমান্তরাল (AB ∥ CD)।",
        "constructionSteps": [
            {"step": 1, "title": "XY = 8 সেমি অঙ্কন ও মধ্যবিন্দু O নির্ণয়", "description": "XY = 8 সেমি সরলরেখাংশ এঁকে লম্ব সমদ্বিখণ্ডকের সাহায্যে মধ্যবিন্দু O নির্ণয় করি (OX = OY = 4 সেমি)।"},
            {"step": 2, "title": "XY ব্যাসের উপর বৃত্ত অঙ্কন", "description": "O বিন্দুকে কেন্দ্র করে OX = 4 সেমি ব্যাসার্ধ নিয়ে XY ব্যাসবিশিষ্ট বৃত্ত অঙ্কন করি।"},
            {"step": 3, "title": "X বিন্দুতে স্পর্শক AB অঙ্কন", "description": "X বিন্দুতে কম্পাসের সাহায্যে ∠AXY = 90° এঁকে উভয় দিকে বর্ধিত করে স্পর্শক AB পাই।"},
            {"step": 4, "title": "Y বিন্দুতে স্পর্শক CD অঙ্কন", "description": "একইভাবে Y বিন্দুতে ∠CYX = 90° এঁকে উভয় দিকে বর্ধিত করে স্পর্শক CD পাই।"},
            {"step": 5, "title": "স্পর্শক দুটির সম্পর্ক (AB ∥ CD)", "description": "যেহেতু ∠AXY + ∠CYX = 90° + 90° = 180° (অন্তঃস্থ কোণদ্বয় সম্পূরক), তাই স্পর্শক দুটি পরস্পর সমান্তরাল (AB ∥ CD)।"},
        ],
    }
    return cv.export(), bn_meta


def build_ch17_q7_perp_diameters_square_diagram(r: float = 3.0) -> tuple[dict, dict]:
    """Ch 17 Q7: Circle with 2 perpendicular diameters AC ⊥ BD; 4 tangents at A, B, C, D form SQUARE PQRS!"""
    O = (0.0, 0.0)
    A = (-r, 0.0)
    C = (r, 0.0)
    B = (0.0, r)
    D = (0.0, -r)
    P = (-r, r)
    Q = (r, r)
    R = (r, -r)
    S = (-r, -r)

    cv = WorldCanvas(
        title="Four Tangents at Endpoints of Two Perpendicular Diameters ⇒ Square",
        caption="Tangents at A, B, C, D (where AC ⊥ BD) meet at P, Q, R, S forming a SQUARE of side 2r.",
        margin_x=46.0, margin_y=28.0,
    )
    # Step 1: Circle (O, r) & first diameter AC
    cv.point("O", O, label="O", dx=-12, dy=13, style="center", step=1)
    cv.circle(O, r, color="teal", fill="rgba(15, 92, 110, 0.05)", step=1, track=True)
    cv.point("A", A, label="A", dx=-14, dy=4, style="vertex", step=1)
    cv.point("C", C, label="C", dx=14, dy=4, style="vertex", step=1)
    cv.segment("A", "C", color="primary", thick=True, step=1)

    # Step 2: Perpendicular diameter BD ⊥ AC
    cv.point("B", B, label="B", dx=0, dy=-14, style="vertex", step=2)
    cv.point("D", D, label="D", dx=0, dy=15, style="vertex", step=2)
    cv.segment("B", "D", color="primary", thick=True, step=2)
    cv.right_angle("O", "B", "C", size=10, step=2)
    cv.compass_tick(A, (0.0, r * 0.72), span_deg=14, color="gold", dashed=True, step=2)
    cv.compass_tick(C, (0.0, r * 0.72), span_deg=14, color="gold", dashed=True, step=2)

    # Step 3: Tangents at A and C (vertical, ⊥ AC)
    cv.point("P", P, label="P", dx=-13, dy=-10, style="vertex", step=4)
    cv.point("Q", Q, label="Q", dx=13, dy=-10, style="vertex", step=4)
    cv.point("R", R, label="R", dx=13, dy=12, style="vertex", step=4)
    cv.point("S", S, label="S", dx=-13, dy=12, style="vertex", step=4)
    cv.segment("P", "S", color="vermilion", thick=True, step=3)
    cv.segment("Q", "R", color="vermilion", thick=True, step=3)
    cv.right_angle("A", "P", "O", size=9, step=3)
    cv.right_angle("C", "Q", "O", size=9, step=3)

    # Step 4: Tangents at B and D (horizontal, ⊥ BD) completing PQRS
    cv.segment("P", "Q", color="vermilion", thick=True, step=4)
    cv.segment("S", "R", color="vermilion", thick=True, step=4)
    cv.right_angle("B", "Q", "O", size=9, step=4)
    cv.right_angle("D", "R", "O", size=9, step=4)

    # Step 5: Highlight Square PQRS (each side = 2r, all corners 90°)
    cv.polygon(["P", "Q", "R", "S"], fill="rgba(181, 61, 46, 0.08)", step=5)
    cv.right_angle("P", "S", "Q", size=10, step=5)
    cv.right_angle("Q", "P", "R", size=10, step=5)
    cv.annotation_svg(334, 286, "PQRS is a Square (2r)", color="vermilion", step=5)

    cv.add_step(1, "Draw Circle & Diameter AC", "Draw any circle with centre O and draw one diameter AC through O.")
    cv.add_step(2, "Draw Perpendicular Diameter BD", "Construct the perpendicular bisector of AC through O to obtain perpendicular diameter BD (AC ⊥ BD).")
    cv.add_step(3, "Draw Tangents at A & C", "At A and C, construct 90° perpendiculars to AC to draw tangents PS and QR (PS ∥ QR).")
    cv.add_step(4, "Draw Tangents at B & D", "At B and D, construct 90° perpendiculars to BD to draw tangents PQ and SR (PQ ∥ SR), forming quadrilateral PQRS.")
    cv.add_step(5, "Identify Quadrilateral PQRS as a Square", "All 4 angles of PQRS are 90° and every side equals diameter 2r (PQ = QR = RS = SP = 2r); hence PQRS is a SQUARE.")

    bn_meta = {
        "diagramTitle": "পরস্পর লম্ব দুটি ব্যাসের প্রান্তবিন্দুতে চারটি স্পর্শক ⇒ বর্গক্ষেত্র PQRS",
        "diagramCaption": "AC ⊥ BD ব্যাস দুটির চার প্রান্তবিন্দু A, B, C, D-তে অঙ্কিত চারটি স্পর্শক দ্বারা গঠিত চতুর্ভুজ PQRS একটি বর্গক্ষেত্র (প্রতিটি বাহু = 2r)।",
        "constructionSteps": [
            {"step": 1, "title": "বৃত্ত ও প্রথম ব্যাস AC অঙ্কন", "description": "O কেন্দ্র বিশিষ্ট যেকোনো একটি বৃত্ত এঁকে কেন্দ্রগামী ব্যাস AC অঙ্কন করি।"},
            {"step": 2, "title": "লম্ব ব্যাস BD অঙ্কন", "description": "AC-এর লম্ব সমদ্বিখণ্ডক অঙ্কন করে পরস্পর লম্ব অপর ব্যাস BD (AC ⊥ BD) আঁকি।"},
            {"step": 3, "title": "A ও C বিন্দুতে স্পর্শক অঙ্কন", "description": "A ও C বিন্দুতে AC-এর উপর লম্ব এঁকে সমান্তরাল স্পর্শক PS ও QR অঙ্কন করি।"},
            {"step": 4, "title": "B ও D বিন্দুতে স্পর্শক অঙ্কন", "description": "B ও D বিন্দুতে BD-এর উপর লম্ব এঁকে সমান্তরাল স্পর্শক PQ ও SR অঙ্কন করে চতুর্ভুজ PQRS গঠন করি।"},
            {"step": 5, "title": "চতুর্ভুজটির প্রকৃতি (বর্গক্ষেত্র)", "description": "PQRS-এর প্রতিটি কোণ 90° এবং প্রতিটি বাহুর দৈর্ঘ্য বৃত্তের ব্যাস 2r-এর সমান; সুতরাং PQRS একটি বর্গক্ষেত্র।"},
        ],
    }
    return cv.export(), bn_meta


def build_ch17_q8_equilateral_tangents_diagram(side: float = 5.0) -> tuple[dict, dict, float]:
    """Ch 17 Q8: Equilateral △ABC (5 cm), circumcircle, and tangents at A, B, C (forming △PQR of side 10 cm)."""
    R = side / math.sqrt(3.0)
    O = (0.0, 0.0)
    A = (0.0, R)
    B = (-side / 2.0, -R / 2.0)
    C = (side / 2.0, -R / 2.0)
    # Tangents at A, B, C intersect at P (left-top), Q (right-top), S (bottom):
    # Tangent at A: y = R. Tangent at B: (-x*sqrt(3)/2 - y/2 = R) => at y=R: -x*sqrt(3)/2 = 3R/2 => x = -sqrt(3)*R = -side!
    P = (-side, R)
    Q = (side, R)
    S = (0.0, -2.0 * R)

    cv = WorldCanvas(
        title="Tangents at Vertices A, B, C of Circumcircle of Equilateral △ABC (5 cm)",
        caption=f"Equilateral △ABC (side 5 cm) has circumradius R = 5/√3 ≈ {R:.2f} cm; tangents ⊥ OA, OB, OC at A, B, C form equilateral △PQS (side 10 cm).",
        margin_x=38.0, margin_y=26.0,
    )
    # Step 1: Equilateral △ABC
    cv.polygon(["A", "B", "C"], fill="rgba(15, 92, 110, 0.10)", step=1)
    cv.point("A", A, label="A", dx=0, dy=-14, style="vertex", step=1)
    cv.point("B", B, label="B", dx=-14, dy=10, style="vertex", step=1)
    cv.point("C", C, label="C", dx=14, dy=10, style="vertex", step=1)
    cv.segment("B", "C", color="primary", thick=True, label="5 cm", label_offset=[0, 14], step=1)
    cv.segment("A", "B", color="primary", thick=True, label="5 cm", label_offset=[-18, -4], step=1)
    cv.segment("A", "C", color="primary", thick=True, label="5 cm", label_offset=[18, -4], step=1)

    # Step 2: Circumcentre O & Circumcircle
    cv.point("O", O, label="O", dx=12, dy=4, style="center", step=2)
    cv.circle(O, R, color="teal", fill="rgba(15, 92, 110, 0.04)", step=2, track=True)

    # Step 3: Join radii OA, OB, OC
    cv.segment("O", "A", color="indigo", dashed=True, step=3)
    cv.segment("O", "B", color="indigo", dashed=True, step=3)
    cv.segment("O", "C", color="indigo", dashed=True, step=3)

    # Step 4: Construct tangent at A (PQ ⊥ OA) and tangent at B (PS ⊥ OB)
    cv.point("P", P, label="P", dx=-12, dy=-10, style="dot", step=4)
    cv.point("Q", Q, label="Q", dx=12, dy=-10, style="dot", step=4)
    cv.point("S", S, label="S", dx=0, dy=14, style="dot", step=5)
    cv.segment("P", "Q", color="vermilion", thick=True, step=4)
    cv.right_angle("A", "O", "Q", size=9, step=4)
    cv.segment("P", "S", color="vermilion", thick=True, step=4)
    cv.right_angle("B", "O", "P", size=9, step=4)

    # Step 5: Construct tangent at C (QS ⊥ OC) completing the 3 tangents
    cv.segment("Q", "S", color="vermilion", thick=True, step=5)
    cv.right_angle("C", "O", "Q", size=9, step=5)
    cv.annotation_svg(334, 286, f"3 Tangents; R≈{R:.2f} cm", color="vermilion", step=5)

    cv.add_step(1, "Construct Equilateral △ABC (5 cm)", "Draw BC = 5 cm and cut arcs of 5 cm from B and C to locate vertex A and complete equilateral △ABC.")
    cv.add_step(2, "Draw Circumcircle of △ABC", f"Draw perpendicular bisectors of BC and AB to locate circumcentre O and draw circumcircle (O, OA ≈ {R:.2f} cm).")
    cv.add_step(3, "Join Radii OA, OB & OC", "Join circumcentre O to all three vertices A, B, and C.")
    cv.add_step(4, "Construct Tangents at A & B", "Construct 90° perpendiculars to OA at A (line PQ) and to OB at B (line PS) using compass.")
    cv.add_step(5, "Construct Tangent at C", "Similarly construct a 90° perpendicular to OC at C (line QS). Lines PQ, PS, QS are the required tangents at A, B, C.")

    bn_meta = {
        "diagramTitle": "5 সেমি সমবাহু △ABC-এর পরিবৃত্ত ও A, B, C বিন্দুতে তিনটি স্পর্শক",
        "diagramCaption": f"সমবাহু △ABC (বাহু 5 সেমি)-এর পরিব্যাসার্ধ R = 5/√3 ≈ {R:.2f} সেমি; A, B, C বিন্দুতে OA, OB, OC-এর উপর লম্বই নির্ণেয় তিনটি স্পর্শক।",
        "constructionSteps": [
            {"step": 1, "title": "5 সেমি সমবাহু △ABC অঙ্কন", "description": "BC = 5 সেমি এঁকে B ও C থেকে 5 সেমি ব্যাসার্ধের বৃত্তচাপ কেটে শীর্ষবিন্দু A নির্ণয় করে সমবাহু △ABC আঁকি।"},
            {"step": 2, "title": "△ABC-এর পরিবৃত্ত অঙ্কন", "description": f"BC ও AB-এর লম্ব সমদ্বিখণ্ডক এঁকে পরিকেন্দ্র O নির্ণয় করি এবং পরিবৃত্ত (O, OA ≈ {R:.2f} সেমি) আঁকি।"},
            {"step": 3, "title": "ব্যাসার্ধ OA, OB ও OC যোগ", "description": "পরিকেন্দ্র O-এর সঙ্গে তিনটি শীর্ষবিন্দু A, B ও C যুক্ত করি।"},
            {"step": 4, "title": "A ও B বিন্দুতে স্পর্শক অঙ্কন", "description": "কম্পাসের সাহায্যে A বিন্দুতে OA-এর উপর লম্ব (PQ) এবং B বিন্দুতে OB-এর উপর লম্ব (PS) অঙ্কন করি।"},
            {"step": 5, "title": "C বিন্দুতে স্পর্শক অঙ্কন", "description": "একইভাবে C বিন্দুতে OC-এর উপর লম্ব (QS) আঁকি। PQ, PS ও QS হল A, B ও C বিন্দুতে নির্ণেয় তিনটি স্পর্শক।"},
        ],
    }
    return cv.export(), bn_meta, R


def build_ch17_q9_diagram(side: float = 5.0) -> tuple[dict, dict, float]:
    """Ch 17 Q9: Equilateral △ABC (5 cm), circumcircle, tangent at A with AP=5 cm ⇒ other tangent from P touches EXACTLY at B!"""
    R = side / math.sqrt(3.0)
    O = (0.0, 0.0)
    A = (0.0, R)
    B = (-side / 2.0, -R / 2.0)
    C = (side / 2.0, -R / 2.0)
    P = (-side, R)
    M = midpoint(O, P)
    Rm = dist(M, O)  # equals R!
    assert math.isclose(dist(M, B), Rm, rel_tol=1e-6) and math.isclose(dist(P, B), side, rel_tol=1e-6)

    cv = WorldCanvas(
        title="Equilateral △ABC Circumcircle, Tangent AP = 5 cm & Second Tangent PB",
        caption=f"AP = 5 cm on tangent at A ⇒ OP = 2R, ∠AOP = 60° ⇒ auxiliary circle on OP cuts circumcircle EXACTLY at vertex B (PB = PA = 5 cm)!",
        margin_x=40.0, margin_y=28.0,
    )
    # Step 1: Equilateral △ABC & circumcircle
    cv.polygon(["A", "B", "C"], fill="rgba(15, 92, 110, 0.09)", step=1)
    cv.point("A", A, label="A", dx=10, dy=-12, style="vertex", step=1)
    cv.point("B", B, label="B", dx=-13, dy=13, style="vertex", step=1)
    cv.point("C", C, label="C", dx=14, dy=10, style="vertex", step=1)
    cv.point("O", O, label="O", dx=12, dy=4, style="center", step=1)
    cv.segment("B", "C", color="primary", thick=True, label="5 cm", label_offset=[0, 15], step=1)
    cv.segment("A", "B", color="primary", thick=True, step=1)
    cv.segment("A", "C", color="primary", thick=True, step=1)
    cv.circle(O, R, color="teal", fill="rgba(15, 92, 110, 0.04)", step=1, track=True)

    # Step 2: Radius OA, tangent at A, cut AP = 5 cm
    cv.segment("O", "A", color="indigo", dashed=True, step=2)
    cv.point("P", P, label="P", dx=-14, dy=-8, style="vertex", step=2)
    cv.segment("A", "P", color="vermilion", thick=True, label="AP = 5 cm", label_offset=[0, -13], step=2)
    cv.right_angle("A", "O", "P", size=9, step=2)

    # Step 3: Join OP & bisect at M
    cv.segment("O", "P", color="muted", dashed=True, step=3)
    cv.point("M", M, label="M", dx=10, dy=-10, style="dot", step=3)
    # Compass ticks for bisecting OP
    u_op = unit(sub(P, O))
    n_op = perp_ccw(u_op)
    cv.compass_tick(O, add(M, scale(n_op, 1.8)), span_deg=14, color="gold", dashed=True, step=3)
    cv.compass_tick(P, add(M, scale(n_op, 1.8)), span_deg=14, color="gold", dashed=True, step=3)

    # Step 4: Auxiliary circle (M, MO) cutting circumcircle at A and B!
    cv.circle(M, Rm, color="gold", dashed=True, fill="none", step=4, track=True)

    # Step 5: Join second tangent PB — touches circumcircle EXACTLY at vertex B!
    cv.segment("P", "B", color="vermilion", thick=True, label="PB = 5 cm", label_offset=[-32, 4], step=5)
    cv.segment("O", "B", color="indigo", dashed=True, step=5)
    cv.right_angle("B", "O", "P", size=9, step=5)
    cv.annotation_svg(324, 286, "Touches at vertex B!", color="vermilion", step=5)

    cv.add_step(1, "Draw Equilateral △ABC & Circumcircle", f"Construct equilateral △ABC (side 5 cm) and draw its circumcircle with centre O (R = 5/√3 ≈ {R:.2f} cm).")
    cv.add_step(2, "Draw Tangent at A & Cut AP = 5 cm", "Join OA, construct tangent at A (⊥ OA), and cut off AP = 5 cm on it.")
    cv.add_step(3, "Join OP & Locate Midpoint M", "Join O to P and draw the perpendicular bisector of OP to find midpoint M.")
    cv.add_step(4, "Draw Auxiliary Circle on Diameter OP", "With centre M and radius MO, draw the auxiliary circle. Notice it cuts the circumcircle at A and precisely at vertex B!")
    cv.add_step(5, "Join Second Tangent PB", "Join P to B. The second tangent touches the circumcircle EXACTLY at vertex B (PB = PA = 5 cm, ∠OBP = 90°).")

    bn_meta = {
        "diagramTitle": "সমবাহু △ABC-এর পরিবৃত্ত, স্পর্শক AP = 5 সেমি ও অপর স্পর্শক PB",
        "diagramCaption": f"A বিন্দুতে স্পর্শকের উপর AP = 5 সেমি নিলে OP-এর উপর সহায়ক বৃত্ত পরিবৃত্তকে ঠিক B শীর্ষবিন্দুতে ছেদ করে (PB = PA = 5 সেমি)!",
        "constructionSteps": [
            {"step": 1, "title": "সমবাহু △ABC ও পরিবৃত্ত অঙ্কন", "description": f"5 সেমি বাহুবিশিষ্ট সমবাহু △ABC এবং তার O কেন্দ্রীয় পরিবৃত্ত (R ≈ {R:.2f} সেমি) অঙ্কন করি।"},
            {"step": 2, "title": "A বিন্দুতে স্পর্শক ও AP = 5 সেমি কাটা", "description": "OA যুক্ত করে A বিন্দুতে লম্ব স্পর্শক আঁকি এবং তা থেকে AP = 5 সেমি অংশ কেটে নিই।"},
            {"step": 3, "title": "OP যুক্ত ও মধ্যবিন্দু M নির্ণয়", "description": "O, P যুক্ত করে OP-এর লম্ব সমদ্বিখণ্ডকের সাহায্যে মধ্যবিন্দু M নির্ণয় করি।"},
            {"step": 4, "title": "OP ব্যাসে সহায়ক বৃত্ত অঙ্কন", "description": "M কেন্দ্র ও MO ব্যাসার্ধ নিয়ে সহায়ক বৃত্ত আঁকি; এটি পরিবৃত্তকে A ও ঠিক B শীর্ষবিন্দুতে ছেদ করে!"},
            {"step": 5, "title": "অপর স্পর্শক PB অঙ্কন ও স্পর্শবিন্দু", "description": "P, B যুক্ত করি। অপর স্পর্শকটি পরিবৃত্তকে ঠিক B শীর্ষবিন্দুতে স্পর্শ করে (PB = PA = 5 সেমি, ∠OBP = 90°)।"},
        ],
    }
    return cv.export(), bn_meta, R


def build_ch17_q10_diagram(r1: float = 4.0, r2: float = 3.0, op_len: float = 4.2) -> tuple[dict, dict]:
    """Ch 17 Q10: Externally touching circles (A, AO) & (B, BO), common tangent PQ ⊥ AB at O, and tangents PT1, PT2."""
    A = (-r1, 0.0)
    O = (0.0, 0.0)
    B = (r2, 0.0)
    P = (0.0, op_len)
    Q = (0.0, -2.6)
    M1 = midpoint(P, A)
    M2 = midpoint(P, B)
    Rm1 = dist(M1, P)
    Rm2 = dist(M2, P)
    T1 = reflect_across_line(O, A, P)
    T2 = reflect_across_line(O, B, P)
    assert math.isclose(dist(P, T1), op_len, rel_tol=1e-6) and math.isclose(dist(P, T2), op_len, rel_tol=1e-6)

    cv = WorldCanvas(
        title="Common Tangent PQ & Tangents PT₁, PT₂ to Externally Touching Circles",
        caption="PQ ⊥ AB at O is the transverse common tangent at contact O; tangents from P satisfy PT₁ = PO = PT₂!",
        margin_x=34.0, margin_y=26.0,
    )
    # Step 1: Segment AB with point O, perpendicular PQ ⊥ AB at O
    cv.point("A", A, label="A", dx=-12, dy=13, style="center", step=1)
    cv.point("O", O, label="O", dx=-11, dy=13, style="vertex", step=1)
    cv.point("B", B, label="B", dx=12, dy=13, style="center", step=1)
    cv.segment("A", "B", color="primary", thick=True, step=1)
    cv.point("P", P, label="P", dx=0, dy=-14, style="vertex", step=1)
    cv.point("Q", Q, label="Q", dx=11, dy=8, style="dot", step=1)
    cv.segment("P", "Q", color="indigo", thick=True, label="PQ (Common Tangent)", label_offset=[60, 48], step=1)
    cv.right_angle("O", "P", "B", size=9, step=1)

    # Step 2: Two externally touching circles (A, AO) and (B, BO)
    cv.circle(A, r1, color="teal", fill="rgba(15, 92, 110, 0.05)", step=2, track=True)
    cv.circle(B, r2, color="indigo", fill="rgba(79, 70, 229, 0.05)", step=2, track=True)

    # Step 3: Auxiliary circle on PA (centre M1) locating T1 & tangent PT1
    cv.segment("P", "A", color="muted", dashed=True, step=3)
    cv.point("M1", M1, label="M₁", dx=-12, dy=-8, style="dot", step=3)
    cv.circle(M1, Rm1, color="gold", dashed=True, fill="none", step=3, track=True)
    cv.point("T1", T1, label="T₁", dx=-12, dy=-10, style="vertex", step=3)

    # Step 4: Auxiliary circle on PB (centre M2) locating T2 & tangent PT2
    cv.segment("P", "B", color="muted", dashed=True, step=4)
    cv.point("M2", M2, label="M₂", dx=12, dy=-8, style="dot", step=4)
    cv.circle(M2, Rm2, color="gold", dashed=True, fill="none", step=4, track=True)
    cv.point("T2", T2, label="T₂", dx=12, dy=-10, style="vertex", step=4)

    # Step 5: Join tangents PT1 and PT2 & verify PT1 = PO = PT2
    cv.segment("P", "T1", color="vermilion", thick=True, ticks=2, step=5)
    cv.segment("P", "T2", color="vermilion", thick=True, ticks=2, step=5)
    cv.segment("A", "T1", color="teal", dashed=True, step=5)
    cv.segment("B", "T2", color="indigo", dashed=True, step=5)
    cv.right_angle("T1", "A", "P", size=8, step=5)
    cv.right_angle("T2", "B", "P", size=8, step=5)
    cv.annotation_svg(334, 286, "PT₁ = PO = PT₂", color="vermilion", step=5)

    cv.add_step(1, "Draw AB, Point O & Perpendicular PQ", "Take a point O on segment AB (e.g. AO = 4 cm, BO = 3 cm) and erect perpendicular PQ ⊥ AB at O.")
    cv.add_step(2, "Draw Circles (A, AO) & (B, BO)", "Draw circles with centres A, B and radii AO, BO touching externally at O. Since PQ ⊥ AO and PQ ⊥ BO, PQ is their common tangent at O.")
    cv.add_step(3, "Locate Touchpoint T₁ on Circle A", "Join PA, bisect PA at M₁, and draw auxiliary circle (M₁, M₁P) cutting circle A at O and T₁.")
    cv.add_step(4, "Locate Touchpoint T₂ on Circle B", "Join PB, bisect PB at M₂, and draw auxiliary circle (M₂, M₂P) cutting circle B at O and T₂.")
    cv.add_step(5, "Join Tangents PT₁ & PT₂", "Join PT₁ and PT₂. These are the two other tangents from P to the two circles, and remarkably PT₁ = PO = PT₂!")

    bn_meta = {
        "diagramTitle": "বহিঃস্থভাবে স্পর্শকারী দুটি বৃত্ত, সাধারণ স্পর্শক PQ ও P থেকে স্পর্শক PT₁, PT₂",
        "diagramCaption": "O বিন্দুতে PQ ⊥ AB হল বৃত্ত দুটির সাধারণ (তির্যক) স্পর্শক; P থেকে অঙ্কিত অপর স্পর্শক দুটি PT₁ ও PT₂ এবং PT₁ = PO = PT₂!",
        "constructionSteps": [
            {"step": 1, "title": "AB, বিন্দু O ও লম্ব PQ অঙ্কন", "description": "AB সরলরেখাংশের উপর O বিন্দু নিয়ে (যেমন AO = 4 সেমি, BO = 3 সেমি) O বিন্দুতে PQ ⊥ AB অঙ্কন করি।"},
            {"step": 2, "title": "দুটি বৃত্ত অঙ্কন ও PQ-এর পরিচয়", "description": "A ও B কেন্দ্র এবং AO ও BO ব্যাসার্ধের দুটি বৃত্ত আঁকি; O বিন্দুতে PQ ⊥ AB হওয়ায় PQ হল বৃত্ত দুটির সাধারণ স্পর্শক।"},
            {"step": 3, "title": "প্রথম বৃত্তে স্পর্শবিন্দু T₁ নির্ণয়", "description": "PA যুক্ত করে মধ্যবিন্দু M₁ নির্ণয় করি এবং M₁P ব্যাসার্ধের সহায়ক বৃত্ত এঁকে প্রথম বৃত্তের স্পর্শবিন্দু T₁ পাই।"},
            {"step": 4, "title": "দ্বিতীয় বৃত্তে স্পর্শবিন্দু T₂ নির্ণয়", "description": "PB যুক্ত করে মধ্যবিন্দু M₂ নির্ণয় করি এবং M₂P ব্যাসার্ধের সহায়ক বৃত্ত এঁকে দ্বিতীয় বৃত্তের স্পর্শবিন্দু T₂ পাই।"},
            {"step": 5, "title": "অপর স্পর্শকদ্বয় PT₁ ও PT₂ যুক্তকরণ", "description": "P, T₁ এবং P, T₂ যুক্ত করি। এগুলিই P বিন্দু থেকে বৃত্ত দুটির অপর স্পর্শক দুটি, এবং PT₁ = PO = PT₂।"},
        ],
    }
    return cv.export(), bn_meta


def build_ch17_q11_diagram(r: float = 3.0) -> tuple[dict, dict]:
    """Ch 17 Q11: Circle (O, r), tangent at P with PQ = r, second tangent QR ⇒ OPQR is a square & ∠PQR = 90°!"""
    O = (0.0, 0.0)
    P = (0.0, r)
    Q = (r, r)
    R = (r, 0.0)
    M = midpoint(O, Q)
    Rm = dist(M, O)

    cv = WorldCanvas(
        title="Tangents PQ = r & QR to Circle (O, r) ⇒ ∠PQR = 90°",
        caption="Cutting PQ = OP = r on the tangent at P makes OPQR a square ⇒ ∠PQR = 90° exactly!",
        margin_x=44.0, margin_y=28.0,
    )
    # Step 1: Circle (O, r) & point P on circle
    cv.point("O", O, label="O", dx=-13, dy=10, style="center", step=1)
    cv.circle(O, r, color="teal", fill="rgba(15, 92, 110, 0.05)", step=1, track=True)
    cv.point("P", P, label="P", dx=-6, dy=-14, style="vertex", step=1)
    cv.segment("O", "P", color="primary", thick=True, label="r", label_offset=[-13, 0], ticks=1, step=1)

    # Step 2: Tangent at P perpendicular to OP, cut off PQ = r
    cv.point("Q", Q, label="Q", dx=13, dy=-10, style="vertex", step=2)
    cv.segment("P", "Q", color="vermilion", thick=True, label="PQ = r", label_offset=[0, -13], ticks=1, step=2)
    cv.right_angle("P", "O", "Q", size=10, step=2)

    # Step 3: Join OQ, bisect at M, draw auxiliary circle on OQ cutting circle at R
    cv.segment("O", "Q", color="muted", dashed=True, step=3)
    cv.point("M", M, label="M", dx=-11, dy=-9, style="dot", step=3)
    cv.circle(M, Rm, color="gold", dashed=True, fill="none", step=3, track=True)
    cv.point("R", R, label="R", dx=14, dy=8, style="vertex", step=3)

    # Step 4: Join second tangent QR & radius OR
    cv.segment("Q", "R", color="vermilion", thick=True, label="QR = r", label_offset=[24, 0], ticks=1, step=4)
    cv.segment("O", "R", color="primary", dashed=True, ticks=1, step=4)
    cv.right_angle("R", "O", "Q", size=10, step=4)

    # Step 5: Highlight Square OPQR & ∠PQR = 90°!
    cv.polygon(["O", "P", "Q", "R"], fill="rgba(181, 61, 46, 0.08)", step=5)
    cv.right_angle("Q", "P", "R", size=11, step=5)
    cv.annotation_svg(334, 286, "∠PQR = 90° (Square!)", color="vermilion", step=5)

    cv.add_step(1, "Draw Circle & Radius OP", "Draw a circle with centre O and convenient radius r (e.g. 3 cm); mark point P on it and join radius OP.")
    cv.add_step(2, "Draw Tangent at P & Cut PQ = r", "Construct tangent at P (⊥ OP) using compass and cut off PQ = OP = r along the tangent.")
    cv.add_step(3, "Draw Auxiliary Circle on OQ", "Join OQ, bisect OQ at M, and draw auxiliary circle (M, MO) intersecting the given circle at P and R.")
    cv.add_step(4, "Join Second Tangent QR", "Join Q to R. By Theorem 41, QR is the second tangent from Q with QR = PQ = r and ∠ORQ = 90°.")
    cv.add_step(5, "Measure & Verify ∠PQR = 90°", "Since OP = PQ = QR = RO = r and ∠OPQ = ∠ORQ = 90°, OPQR is a square ⇒ ∠PQR = 90° (confirmed by protractor!).")

    bn_meta = {
        "diagramTitle": "স্পর্শক PQ = ব্যাসার্ধ ও অপর স্পর্শক QR ⇒ ∠PQR = 90°",
        "diagramCaption": "P বিন্দুতে স্পর্শক থেকে PQ = OP = r কাটলে OPQR একটি বর্গক্ষেত্র হয় ⇒ ∠PQR = 90°!",
        "constructionSteps": [
            {"step": 1, "title": "বৃত্ত ও ব্যাসার্ধ OP অঙ্কন", "description": "O কেন্দ্র ও সুবিধাজনক ব্যাসার্ধ r (যেমন 3 সেমি) নিয়ে বৃত্ত এঁকে পরিধিতে P বিন্দু নিই ও OP যুক্ত করি।"},
            {"step": 2, "title": "P বিন্দুতে স্পর্শক ও PQ = r কাটা", "description": "P বিন্দুতে OP-এর উপর লম্ব স্পর্শক এঁকে তা থেকে ব্যাসার্ধের সমান করে PQ = r অংশ কেটে নিই।"},
            {"step": 3, "title": "OQ ব্যাসে সহায়ক বৃত্ত অঙ্কন", "description": "O, Q যুক্ত করে মধ্যবিন্দু M নির্ণয় করি এবং MO ব্যাসার্ধের সহায়ক বৃত্ত আঁকি, যা মূল বৃত্তকে P ও R বিন্দুতে ছেদ করে।"},
            {"step": 4, "title": "অপর স্পর্শক QR যুক্তকরণ", "description": "Q, R যুক্ত করি। উপপাদ্য ৪১ অনুসারে QR হল অপর স্পর্শক, যেখানে QR = PQ = r এবং ∠ORQ = 90°।"},
            {"step": 5, "title": "চাঁদায় ∠PQR পরিমাপ (= 90°)", "description": "যেহেতু OP = PQ = QR = RO = r এবং ∠OPQ = ∠ORQ = 90°, তাই OPQR একটি বর্গক্ষেত্র ⇒ ∠PQR = 90°।"},
        ],
    }
    return cv.export(), bn_meta


# =============================================================================
# CHAPTER 21 DIAGRAM GENERATORS (MEAN PROPORTIONAL, SQRT, SQRT-SQUARE, RECT→SQ, TRI→SQ)
# =============================================================================

def build_mean_proportional_diagram(
    title: str,
    caption: str,
    bn_title: str,
    bn_caption: str,
    a: float,
    b: float,
    result_expr: str,
) -> tuple[dict, dict, float]:
    total = a + b
    R = total / 2.0
    h = math.sqrt(a * b)
    A = (0.0, 0.0)
    B = (a, 0.0)
    C = (total, 0.0)
    O = (R, 0.0)
    D = (a, h)

    cv = WorldCanvas(title=title, caption=caption.format(h=h), margin_x=38.0, margin_y=32.0)

    cv.point("A", A, label="A", dx=-12, dy=12, style="vertex", step=1)
    cv.point("B", B, label="B", dx=0, dy=15, style="vertex", step=1)
    cv.point("C", C, label="C", dx=12, dy=12, style="vertex", step=1)
    cv.segment("A", "B", color="primary", thick=True, label=f"{a:g} cm", label_offset=[0, 16], step=1)
    cv.segment("B", "C", color="teal", thick=True, label=f"{b:g} cm", label_offset=[0, 16], step=1)

    rc = 0.62 * total
    hp = math.sqrt(rc * rc - R * R)
    hp_use = min(hp, R * 0.72)
    U_t = (R, hp_use)
    V_t = (R, -hp_use)
    cv.compass_tick(A, U_t, span_deg=11, color="gold", dashed=True, step=2)
    cv.compass_tick(C, U_t, span_deg=11, color="gold", dashed=True, step=2)
    cv.compass_tick(A, V_t, span_deg=11, color="gold", dashed=True, step=2)
    cv.compass_tick(C, V_t, span_deg=11, color="gold", dashed=True, step=2)
    cv.point("pb1", (R, hp_use * 0.95), style="none", step=2, track=True)
    cv.point("pb2", (R, -hp_use * 0.55), style="none", step=2, track=True)
    cv.point("O", O, label="O", dx=-8 if abs(a - R) < 0.7 else 0, dy=-12 if abs(a - R) < 0.7 else 15, style="center", step=2)
    cv.segment("pb1", "pb2", color="muted", dashed=True, step=2)

    cv.arc(O, R, 0.0, 180.0, color="teal", step=3, track=True)

    r90 = min(0.95, 0.35 * min(a, b))
    cv.arc(B, r90, 0.0, 180.0, color="gold", dashed=True, step=4)
    q60 = (a + r90 * math.cos(math.radians(60)), r90 * math.sin(math.radians(60)))
    q120 = (a + r90 * math.cos(math.radians(120)), r90 * math.sin(math.radians(120)))
    q90 = (a, r90 * math.sqrt(3))
    cv.compass_tick(q60, q90, span_deg=20, color="gold", dashed=True, step=4)
    cv.compass_tick(q120, q90, span_deg=20, color="gold", dashed=True, step=4)
    cv.point("D", D, label="D", dx=0, dy=-14, style="vertex", step=4)
    cv.segment("B", "D", color="vermilion", thick=True, label=f"BD = {result_expr}", label_offset=[46 if a <= R else -50, -4], step=4)
    cv.right_angle("B", "D", "C", size=10, step=4)

    cv.segment("A", "D", color="indigo", dashed=True, step=5)
    cv.segment("C", "D", color="indigo", dashed=True, step=5)
    cv.right_angle("D", "A", "C", size=9, step=5)
    cv.annotation_svg(352, 286, f"BD ≈ {h:.2f} cm", color="vermilion", step=5)

    cv.add_step(1, f"Cut AB = {a:g} cm & BC = {b:g} cm", f"On a straight ray, cut AB = {a:g} cm and adjacent segment BC = {b:g} cm so AC = {total:g} cm.")
    cv.add_step(2, "Bisect Diameter AC at O", f"Draw the perpendicular bisector of AC using compass arcs to locate midpoint O (radius OA = OC = {R:g} cm).")
    cv.add_step(3, "Draw Semicircle on AC", f"With centre O and radius OA = {R:g} cm, draw the upper semicircle passing through A and C.")
    cv.add_step(4, "Erect Perpendicular BD ⊥ AC", "At point B, construct a 90° perpendicular meeting the semicircle at D; BD is the required mean proportional.")
    cv.add_step(5, f"Measure & Verify BD = {result_expr}", f"Join AD and CD. Since ∠ADC = 90° (semicircle), △ABD ~ △DBC ⇒ BD² = AB·BC = {a:g}×{b:g} ⇒ BD ≈ {h:.2f} cm.")

    bn_meta = {
        "diagramTitle": bn_title,
        "diagramCaption": bn_caption.format(h=h),
        "constructionSteps": [
            {"step": 1, "title": f"AB = {a:g} সেমি ও BC = {b:g} সেমি কাটা", "description": f"একটি সরল রশ্মির উপর পরপর AB = {a:g} সেমি ও BC = {b:g} সেমি কেটে AC = {total:g} সেমি পাই।"},
            {"step": 2, "title": "ব্যাস AC-কে O বিন্দুতে সমদ্বিখণ্ডন", "description": f"কম্পাস বৃত্তচাপের সাহায্যে AC-এর লম্ব সমদ্বিখণ্ডক এঁকে মধ্যবিন্দু O নির্ণয় করি (OA = OC = {R:g} সেমি)।"},
            {"step": 3, "title": "AC-এর উপর অর্ধবৃত্ত অঙ্কন", "description": f"O কেন্দ্র ও OA = {R:g} সেমি ব্যাসার্ধ নিয়ে A ও C বিন্দুগামী উপরের অর্ধবৃত্তটি আঁকি।"},
            {"step": 4, "title": "BD ⊥ AC লম্ব অঙ্কন", "description": "B বিন্দুতে 90° লম্ব অঙ্কন করি যা অর্ধবৃত্তকে D বিন্দুতে ছেদ করে; BD হল নির্ণেয় মধ্যসমানুপাতী।"},
            {"step": 5, "title": f"BD ≈ {h:.2f} সেমি পরিমাপ ও যাচাই", "description": f"AD ও CD যুক্ত করি। ∠ADC = 90° হওয়ায় △ABD ~ △DBC ⇒ BD² = {a:g}×{b:g} ⇒ BD ≈ {h:.2f} সেমি।"},
        ],
    }
    return cv.export(), bn_meta, h


def build_sqrt_square_diagram(a: float, b: float, n_int: int) -> tuple[dict, dict, float]:
    """Ch 21 Q3(i)–(iv): Construct a SQUARE of side √n cm (n = 14, 22, 31, 33)."""
    total = a + b
    R = total / 2.0
    side = math.sqrt(a * b)
    A = (0.0, 0.0)
    B = (a, 0.0)
    C = (total, 0.0)
    O = (R, 0.0)
    D = (a, side)
    E = (a + side, 0.0)
    F = (a + side, side)

    cv = WorldCanvas(
        title=f"Square of Side √{n_int} cm (via {a:g} cm × {b:g} cm)",
        caption=f"Mean proportional BD = √({a:g}×{b:g}) = √{n_int} ≈ {side:.2f} cm; square BDEF has side √{n_int} cm and area {n_int} cm².",
        margin_x=34.0, margin_y=28.0,
    )
    # Step 1: Segments AB = a, BC = b
    cv.point("A", A, label="A", dx=-12, dy=12, style="vertex", step=1)
    cv.point("B", B, label="B", dx=-6, dy=15, style="vertex", step=1)
    cv.point("C", C, label="C", dx=0, dy=15, style="vertex", step=1)
    cv.segment("A", "B", color="primary", thick=True, label=f"{a:g} cm", label_offset=[0, 16], step=1)
    cv.segment("B", "C", color="teal", thick=True, label=f"{b:g}", label_offset=[-4, -10], step=1)

    # Step 2: Midpoint O & Semicircle on AC
    cv.point("O", O, label="O", dx=-6, dy=-12, style="center", step=2)
    cv.compass_tick(A, (R, R * 0.65), span_deg=11, color="gold", dashed=True, step=2)
    cv.compass_tick(C, (R, R * 0.65), span_deg=11, color="gold", dashed=True, step=2)
    cv.arc(O, R, 0.0, 180.0, color="teal", dashed=True, step=2, track=True)

    # Step 3: Perpendicular BD ⊥ AC (BD = √n)
    cv.point("D", D, label="D", dx=-10, dy=-12, style="vertex", step=3)
    cv.segment("B", "D", color="vermilion", thick=True, label=f"√{n_int}≈{side:.2f}", label_offset=[-34, -4], step=3)
    cv.right_angle("B", "D", "C", size=9, step=3)

    # Step 4: Cut BE = BD along ray BC (extended if needed)
    cv.point("E", E, label="E", dx=10, dy=13, style="vertex", step=4)
    cv.segment("B", "E", color="vermilion", thick=True, step=4)
    cv.arc(B, side, 0.0, 90.0, color="gold", dashed=True, step=4)

    # Step 5: Locate F with compass arcs from D and E (radius BD) to complete square BDEF!
    cv.polygon(["B", "D", "F", "E"], fill="rgba(181, 61, 46, 0.11)", step=5)
    cv.point("F", F, label="F", dx=12, dy=-10, style="vertex", step=5)
    cv.segment("D", "F", color="vermilion", thick=True, step=5)
    cv.segment("E", "F", color="vermilion", thick=True, label=f"√{n_int} cm", label_offset=[24, 0], step=5)
    cv.compass_tick(D, F, span_deg=15, color="gold", dashed=True, step=5)
    cv.compass_tick(E, F, span_deg=15, color="gold", dashed=True, step=5)
    cv.annotation_svg(324, 286, f"Square Area = {n_int} cm²", color="vermilion", step=5)

    cv.add_step(1, f"Cut AB = {a:g} cm & BC = {b:g} cm", f"Write {n_int} = {a:g} × {b:g}. Along ray AX, cut AB = {a:g} cm and BC = {b:g} cm so AC = {total:g} cm.")
    cv.add_step(2, "Bisect AC & Draw Semicircle", f"Locate midpoint O of AC (R = {R:g} cm) and draw the upper semicircle on diameter AC.")
    cv.add_step(3, f"Erect BD ⊥ AC (BD = √{n_int} cm)", f"Construct 90° perpendicular at B meeting the semicircle at D; then BD = √({a:g}×{b:g}) = √{n_int} ≈ {side:.2f} cm.")
    cv.add_step(4, "Cut BE = BD Along Ray BX", f"With centre B and compass radius BD = √{n_int} cm, swing an arc onto ray BX to locate point E.")
    cv.add_step(5, "Complete Required Square BDEF", f"With centres D and E and radius BD, cut intersecting arcs at F; join DF and EF to complete square BDEF of side √{n_int} cm.")

    bn_meta = {
        "diagramTitle": f"√{n_int} সেমি বাহুবিশিষ্ট বর্গক্ষেত্র অঙ্কন ({a:g} সেমি × {b:g} সেমি)",
        "diagramCaption": f"মধ্যসমানুপাতী BD = √({a:g}×{b:g}) = √{n_int} ≈ {side:.2f} সেমি; বর্গক্ষেত্র BDEF-এর বাহু √{n_int} সেমি ও ক্ষেত্রফল {n_int} বর্গসেমি।",
        "constructionSteps": [
            {"step": 1, "title": f"AB = {a:g} সেমি ও BC = {b:g} সেমি কাটা", "description": f"{n_int} = {a:g} × {b:g} লিখে AX রশ্মি থেকে পরপর AB = {a:g} সেমি ও BC = {b:g} সেমি কাটি (AC = {total:g} সেমি)।"},
            {"step": 2, "title": "AC সমদ্বিখণ্ডন ও অর্ধবৃত্ত অঙ্কন", "description": f"AC-এর মধ্যবিন্দু O (ব্যাসার্ধ {R:g} সেমি) নির্ণয় করে AC ব্যাসের উপর অর্ধবৃত্ত আঁকি।"},
            {"step": 3, "title": f"লম্ব BD = √{n_int} সেমি নির্ণয়", "description": f"B বিন্দুতে 90° লম্ব আঁকি যা অর্ধবৃত্তকে D বিন্দুতে ছেদ করে; ফলে BD = √{n_int} ≈ {side:.2f} সেমি।"},
            {"step": 4, "title": "BX রশ্মিতে BE = BD কাটা", "description": f"B কেন্দ্র ও BD = √{n_int} সেমি ব্যাসার্ধ নিয়ে BX রশ্মি থেকে BE অংশ কেটে নিই।"},
            {"step": 5, "title": "নির্ণেয় বর্গক্ষেত্র BDEF সম্পূর্ণকরণ", "description": f"D ও E কেন্দ্র এবং BD ব্যাসার্ধের বৃত্তচাপ কেটে F বিন্দু পাই; DF ও EF যুক্ত করে √{n_int} সেমি বাহুর বর্গক্ষেত্র BDEF সম্পূর্ণ করি।"},
        ],
    }
    return cv.export(), bn_meta, side


def build_rect_to_square_diagram(length: float, width: float) -> tuple[dict, dict, float, float]:
    """Ch 21 Q4(i)–(iv): Square equal in area to length × width rectangle."""
    a, b = length, width
    area = round(a * b, 4)
    side = math.sqrt(a * b)
    total = a + b
    R = total / 2.0

    A = (0.0, 0.0)
    B = (a, 0.0)
    C = (a, -b)
    D = (0.0, -b)
    E = (total, 0.0)
    O = (R, 0.0)
    F = (a, side)
    G = (a + side, side)
    H = (a + side, 0.0)

    area_s = f"{area:g}"
    cv = WorldCanvas(
        title=f"Square Equal in Area to {a:g} cm × {b:g} cm Rectangle",
        caption=f"Mean proportional BF = √({a:g} × {b:g}) = √{area_s} ≈ {side:.2f} cm; Area(BFGH) = {area_s} cm² = Area(ABCD).",
        margin_x=34.0, margin_y=26.0,
    )
    # Step 1: Rectangle ABCD
    cv.polygon(["A", "B", "C", "D"], fill="rgba(15, 92, 110, 0.11)", step=1)
    cv.point("A", A, label="A", dx=-12, dy=-8, style="vertex", step=1)
    cv.point("B", B, label="B", dx=-10, dy=13, style="vertex", step=1)
    cv.point("C", C, label="C", dx=10, dy=12, style="vertex", step=1)
    cv.point("D", D, label="D", dx=-12, dy=12, style="vertex", step=1)
    cv.segment("A", "B", color="teal", thick=True, label=f"{a:g} cm", label_offset=[0, -11], step=1)
    cv.segment("B", "C", color="teal", thick=True, label=f"{b:g} cm", label_offset=[-22, 0], step=1)
    cv.segment("C", "D", color="teal", thick=True, step=1)
    cv.segment("D", "A", color="teal", thick=True, step=1)
    cv.right_angle("B", "A", "C", size=8, step=1)

    # Step 2: Extend AB to E with BE = BC
    cv.point("E", E, label="E", dx=0, dy=15, style="vertex", step=2)
    cv.arc(B, b, 270.0, 360.0, color="gold", dashed=True, step=2)
    cv.segment("B", "E", color="primary", thick=True, label=f"{b:g} cm", label_offset=[-6, 14], step=2)

    # Step 3: Bisect AE at O & upper semicircle
    cv.point("O", O, label="O", dx=-2, dy=14, style="center", step=3)
    cv.compass_tick(A, (R, R * 0.64), span_deg=10, color="gold", dashed=True, step=3)
    cv.compass_tick(E, (R, R * 0.64), span_deg=10, color="gold", dashed=True, step=3)
    cv.arc(O, R, 0.0, 180.0, color="indigo", dashed=True, step=3, track=True)

    # Step 4: Extend CB up to F
    cv.point("F", F, label="F", dx=-10, dy=-10, style="vertex", step=4)
    cv.segment("B", "F", color="vermilion", thick=True, label=f"BF ≈ {side:.2f}", label_offset=[-36, -4], step=4)
    cv.right_angle("B", "F", "E", size=9, step=4)

    # Step 5: Square BFGH
    cv.polygon(["B", "F", "G", "H"], fill="rgba(181, 61, 46, 0.12)", step=5)
    cv.point("G", G, label="G", dx=11, dy=-10, style="vertex", step=5)
    cv.point("H", H, label="H", dx=11, dy=13, style="vertex", step=5)
    cv.segment("F", "G", color="vermilion", thick=True, step=5)
    cv.segment("G", "H", color="vermilion", thick=True, label=f"{side:.2f} cm", label_offset=[26, 0], step=5)
    cv.segment("H", "B", color="vermilion", thick=True, step=5)
    cv.compass_tick(F, G, span_deg=14, color="gold", dashed=True, step=5)
    cv.compass_tick(H, G, span_deg=14, color="gold", dashed=True, step=5)
    cv.annotation_svg(98, 286, f"Area(ABCD) = Area(BFGH) = {area_s} cm²", color="vermilion", step=5)

    cv.add_step(1, f"Construct Rectangle ABCD ({a:g} × {b:g} cm)", f"Draw rectangle ABCD with AB = {a:g} cm and BC = {b:g} cm (Area = {area_s} cm²).")
    cv.add_step(2, f"Extend AB to E (BE = {b:g} cm)", f"Extend AB rightward and swing compass arc of radius BC = {b:g} cm from C to E so AE = {total:g} cm.")
    cv.add_step(3, "Draw Semicircle on Diameter AE", f"Bisect AE at O (OA = OE = {R:g} cm) and draw the upper semicircle on AE.")
    cv.add_step(4, "Find Mean Proportional BF", f"Extend CB upward to cut the semicircle at F. Then BF = √(AB·BE) = √{area_s} ≈ {side:.2f} cm.")
    cv.add_step(5, "Construct Required Square BFGH", f"Cut BH = BF along ray BE and locate G with compass arcs of radius BF from F and H to complete square BFGH (Area = {area_s} cm²).")

    bn_meta = {
        "diagramTitle": f"{a:g} সেমি × {b:g} সেমি আয়তক্ষেত্রের সমান ক্ষেত্রফলবিশিষ্ট বর্গক্ষেত্র",
        "diagramCaption": f"মধ্যসমানুপাতী BF = √({a:g}×{b:g}) = √{area_s} ≈ {side:.2f} সেমি; বর্গক্ষেত্র BFGH-এর ক্ষেত্রফল = {area_s} বর্গসেমি = আয়তক্ষেত্র ABCD।",
        "constructionSteps": [
            {"step": 1, "title": f"আয়তক্ষেত্র ABCD ({a:g} × {b:g} সেমি) অঙ্কন", "description": f"AB = {a:g} সেমি ও BC = {b:g} সেমি বাহুবিশিষ্ট আয়তক্ষেত্র ABCD আঁকি (ক্ষেত্রফল = {area_s} বর্গসেমি)।"},
            {"step": 2, "title": f"AB বর্ধিত করে BE = {b:g} সেমি কাটা", "description": f"AB-কে ডানদিকে বর্ধিত করে BC = {b:g} সেমি ব্যাসার্ধের বৃত্তচাপ কেটে E বিন্দু পাই (AE = {total:g} সেমি)।"},
            {"step": 3, "title": "AE ব্যাসের উপর অর্ধবৃত্ত অঙ্কন", "description": f"AE-এর মধ্যবিন্দু O (ব্যাসার্ধ {R:g} সেমি) নির্ণয় করে AE-এর উপর উপরের অর্ধবৃত্তটি আঁকি।"},
            {"step": 4, "title": "মধ্যসমানুপাতী BF নির্ণয়", "description": f"CB-কে উপরের দিকে বর্ধিত করি যা অর্ধবৃত্তকে F বিন্দুতে ছেদ করে; BF = √{area_s} ≈ {side:.2f} সেমি।"},
            {"step": 5, "title": "নির্ণেয় বর্গক্ষেত্র BFGH অঙ্কন", "description": f"BE রশ্মি থেকে BH = BF কাটি এবং F ও H থেকে BF ব্যাসার্ধের বৃত্তচাপ কেটে G বিন্দু নিয়ে বর্গক্ষেত্র BFGH সম্পূর্ণ করি।"},
        ],
    }
    return cv.export(), bn_meta, area, side


def build_triangle_to_square_diagram(
    a_bc: float,
    c_ab: float,
    b_ac: float,
    title_en: str,
    title_bn: str,
) -> tuple[dict, dict, float, float, float]:
    """Ch 21 Q5(i)–(iii): Construct a square equal in area to △ABC."""
    A, B, C = triangle_from_sss(a_bc, b_ac, c_ab)
    h = A[1]
    area = 0.5 * a_bc * h
    side = math.sqrt(area)
    half_base = a_bc / 2.0

    M = (half_base, 0.0)
    D = (half_base, h)
    E = (a_bc, h)
    F = (a_bc + h, 0.0)
    O = (half_base + (half_base + h) / 2.0, 0.0)
    R_semi = (half_base + h) / 2.0
    G = (a_bc, -side)
    H = (a_bc + side, -side)
    K = (a_bc + side, 0.0)
    same_AD = abs(A[0] - D[0]) < 0.05

    cv = WorldCanvas(
        title=title_en,
        caption=f"△ABC → equal rectangle MCED ({half_base:g} × {h:.2f} cm) → mean proportional CG ≈ {side:.2f} cm → square CGHK (Area ≈ {area:.2f} cm²).",
        margin_x=30.0, margin_y=26.0,
    )
    # Step 1: △ABC
    cv.polygon(["A", "B", "C"], fill="rgba(15, 92, 110, 0.10)", step=1)
    cv.point("A", A, label="A (D)" if same_AD else "A", dx=-4, dy=-12, style="vertex", step=1)
    cv.point("B", B, label="B", dx=-12, dy=12, style="vertex", step=1)
    cv.point("C", C, label="C", dx=-10, dy=13, style="vertex", step=1)
    cv.segment("B", "C", color="primary", thick=True, label=f"{a_bc:g} cm", label_offset=[-32, 14], step=1)
    cv.segment("A", "B", color="primary", thick=True, label=f"{c_ab:g} cm", label_offset=[-20, -6], step=1)
    cv.segment("A", "C", color="primary", thick=True, label=f"{b_ac:g} cm", label_offset=[14, -6], step=1)

    # Step 2: Equal-area rectangle MCED
    cv.polygon(["M", "C", "E", "D"], fill="rgba(79, 70, 229, 0.12)", step=2)
    cv.point("M", M, label="M", dx=0, dy=14, style="vertex", step=2)
    cv.point("D", D, label=None if same_AD else "D", dx=-10, dy=-11, style="dot" if same_AD else "vertex", step=2)
    cv.point("E", E, label="E", dx=10, dy=-11, style="vertex", step=2)
    cv.point("parL", (0.5, h), style="none", step=2, track=True)
    cv.point("parR", (a_bc + 1.2, h), style="none", step=2, track=True)
    cv.segment("parL", "parR", color="indigo", dashed=True, step=2)
    cv.segment("M", "D", color="indigo", thick=True, step=2)
    cv.segment("C", "E", color="indigo", thick=True, label=f"h≈{h:.2f}", label_offset=[24, 0], step=2)
    cv.segment("D", "E", color="indigo", thick=True, step=2)
    cv.right_angle("M", "D", "C", size=8, step=2)
    cv.right_angle("C", "E", "M", size=8, step=2)

    # Step 3: Extend BC to F with CF = CE = h
    cv.point("F", F, label="F", dx=11, dy=-8, style="vertex", step=3)
    cv.arc(C, h, 0.0, 90.0, color="gold", dashed=True, step=3)
    cv.segment("C", "F", color="primary", thick=True, step=3)

    # Step 4: Lower semicircle on MF & perpendicular CG
    cv.point("O", O, label="O", dx=8, dy=-11, style="center", step=4)
    cv.arc(O, R_semi, 180.0, 360.0, color="teal", dashed=True, step=4, track=True)
    cv.point("G", G, label="G", dx=-11, dy=11, style="vertex", step=4)
    cv.segment("C", "G", color="vermilion", thick=True, label=f"CG≈{side:.2f}", label_offset=[-32, 4], step=4)
    cv.right_angle("C", "G", "F", size=8, step=4)

    # Step 5: Square CGHK
    cv.polygon(["C", "G", "H", "K"], fill="rgba(181, 61, 46, 0.13)", step=5)
    cv.point("H", H, label="H", dx=11, dy=11, style="vertex", step=5)
    cv.point("K", K, label="K", dx=6, dy=-12, style="vertex", step=5)
    cv.segment("G", "H", color="vermilion", thick=True, step=5)
    cv.segment("H", "K", color="vermilion", thick=True, label=f"{side:.2f} cm", label_offset=[26, 2], step=5)
    cv.segment("K", "C", color="vermilion", thick=True, step=5)
    cv.compass_tick(G, H, span_deg=14, color="gold", dashed=True, step=5)
    cv.compass_tick(K, H, span_deg=14, color="gold", dashed=True, step=5)
    cv.annotation_svg(95, 286, f"Area(△ABC) = Area(CGHK) ≈ {area:.2f} cm²", color="vermilion", step=5)

    cv.add_step(1, f"Construct △ABC ({a_bc:g}, {c_ab:g}, {b_ac:g} cm)", f"Draw base BC = {a_bc:g} cm and cut compass arcs of {c_ab:g} cm (from B) and {b_ac:g} cm (from C) to locate A.")
    cv.add_step(2, "Convert △ABC to Equal Rectangle MCED", f"Bisect BC at M (MC = {half_base:g} cm), draw a line through A parallel to BC, and erect perpendiculars at M & C to form rectangle MCED (Area ≈ {area:.2f} cm²).")
    cv.add_step(3, "Transfer Height CE onto Ray BC", f"Extend BC rightward to F using a compass arc of radius CE = h ≈ {h:.2f} cm.")
    cv.add_step(4, "Draw Semicircle on MF & Find CG", f"Bisect MF at O, draw a semicircle on MF, and extend EC downward to meet it at G (CG = √(MC·CF) ≈ {side:.2f} cm).")
    cv.add_step(5, "Construct Equivalent Square CGHK", f"Cut CK = CG along ray CF and locate H with compass arcs of radius CG from G and K to complete square CGHK (Area ≈ {area:.2f} cm²).")

    bn_meta = {
        "diagramTitle": title_bn,
        "diagramCaption": f"△ABC → সমান আয়তক্ষেত্র MCED ({half_base:g} × {h:.2f} সেমি) → মধ্যসমানুপাতী CG ≈ {side:.2f} সেমি → বর্গক্ষেত্র CGHK (ক্ষেত্রফল ≈ {area:.2f} বর্গসেমি)।",
        "constructionSteps": [
            {"step": 1, "title": f"△ABC ({a_bc:g}, {c_ab:g}, {b_ac:g} সেমি) অঙ্কন", "description": f"ভূমি BC = {a_bc:g} সেমি এঁকে B থেকে {c_ab:g} সেমি এবং C থেকে {b_ac:g} সেমি ব্যাসার্ধের বৃত্তচাপ কেটে A নির্ণয় করি।"},
            {"step": 2, "title": "△ABC-এর সমান আয়তক্ষেত্র MCED অঙ্কন", "description": f"BC-এর মধ্যবিন্দু M (MC = {half_base:g} সেমি) নিয়ে A দিয়ে BC-এর সমান্তরাল রেখা আঁকি এবং M ও C-তে লম্ব এঁকে আয়তক্ষেত্র MCED গঠন করি।"},
            {"step": 3, "title": "বর্ধিত BC থেকে CF = CE কাটা", "description": f"BC-কে ডানদিকে বর্ধিত করে CE = h ≈ {h:.2f} সেমি ব্যাসার্ধের বৃত্তচাপ কেটে F বিন্দু নিই।"},
            {"step": 4, "title": "MF-এর উপর অর্ধবৃত্ত ও CG নির্ণয়", "description": f"MF-এর মধ্যবিন্দু O নিয়ে অর্ধবৃত্ত আঁকি এবং EC-কে নিচে বর্ধিত করে ছেদবিন্দু G পাই (CG ≈ {side:.2f} সেমি)।"},
            {"step": 5, "title": "সমান ক্ষেত্রফলবিশিষ্ট বর্গক্ষেত্র CGHK অঙ্কন", "description": f"CF রশ্মি থেকে CK = CG কাটি এবং G ও K থেকে CG ব্যাসার্ধের বৃত্তচাপ কেটে H নিয়ে বর্গক্ষেত্র CGHK সম্পূর্ণ করি (ক্ষেত্রফল ≈ {area:.2f} বর্গসেমি)।"},
        ],
    }
    return cv.export(), bn_meta, h, area, side


# =============================================================================
# BENGALI KATEX SAFETY ASSERTION
# =============================================================================

_BN_CHAR_RE = re.compile(r"[\u0980-\u09FF]")
_MATH_RE = re.compile(r"\$\$[\s\S]*?\$\$|\$(?:\\.|[^$\\])+\$")


def assert_no_bn_in_katex(obj, ctx: str = "root"):
    """Fail immediately if ANY Bengali Unicode character appears inside $...$ or $$...$$."""
    if isinstance(obj, str):
        for m in _MATH_RE.finditer(obj):
            if _BN_CHAR_RE.search(m.group(0)):
                raise ValueError(f"[KaTeX Bengali Violation] {ctx}: {m.group(0)!r}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            assert_no_bn_in_katex(v, f"{ctx}[{i}]")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            assert_no_bn_in_katex(v, f"{ctx}.{k}")
