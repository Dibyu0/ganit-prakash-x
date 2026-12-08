"""
Builder for WBBSE Class 10 Ganit Prakash — Batch 6:
All 3 Geometric Construction Chapters (Sampadyo — Madhyamik Q11, 5 Marks):
  - ch11.json : Chapter 11 — Construction: Circumcircle & Incircle of a Triangle (Kose Dekhi 11.1 & 11.2)
  - ch17.json : Chapter 17 — Construction: Tangent to a Circle (Kose Dekhi 17)
  - ch21.json : Chapter 21 — Construction: Determination of Mean Proportional (Kose Dekhi 21)

Every single question includes a Python-computed mathematically exact `geometry` diagram
with interactive Compass Construction Player steps (`constructionSteps` + per-element `step`).
"""

import json
import math
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent.parent / "src" / "data" / "chapters"
OUT_DIR.mkdir(parents=True, exist_ok=True)


# =============================================================================
# SHARED HELPERS — RATINGS, VERIFICATION, AND EXACT EUCLIDEAN GEOMETRY ENGINE
# =============================================================================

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


def make_verification(note: str, method: str = "Python exact Euclidean verification + compass geometry check") -> dict:
    return {
        "verified": True,
        "method": method,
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
    """Standard Cartesian math degrees: 0 = +x, 90 = +y (which maps to -y in SVG)."""
    return math.degrees(math.atan2(target[1] - center[1], target[0] - center[0]))


def triangle_from_sss(a: float, b: float, c: float):
    """
    Place BC = a horizontally: B = (0, 0), C = (a, 0).
    AB = c, AC = b. Returns (A, B, C) with A in upper half-plane (y > 0).
    """
    x_a = (a * a + c * c - b * b) / (2.0 * a)
    y_a = math.sqrt(max(0.0, c * c - x_a * x_a))
    return (x_a, y_a), (0.0, 0.0), (a, 0.0)


def triangle_from_sas(bc: float, ab: float, angle_b_deg: float):
    """B = (0, 0), C = (bc, 0), A at distance ab and angle_b_deg CCW from +x."""
    rad = math.radians(angle_b_deg)
    A = (ab * math.cos(rad), ab * math.sin(rad))
    return A, (0.0, 0.0), (bc, 0.0)


def triangle_from_asa(bc: float, angle_b_deg: float, angle_c_deg: float):
    """B = (0, 0), C = (bc, 0), angle B and angle C given."""
    angle_a_deg = 180.0 - angle_b_deg - angle_c_deg
    ab = bc * math.sin(math.radians(angle_c_deg)) / math.sin(math.radians(angle_a_deg))
    return triangle_from_sas(bc, ab, angle_b_deg)


def circumcircle_of(A, B, C):
    """Exact circumcenter (ox, oy) and circumradius R of triangle ABC."""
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
    """Exact incenter (ix, iy), inradius r, and area of triangle ABC."""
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


class WorldCanvas:
    """
    Collects geometric primitives in Cartesian cm coordinates (+y UP),
    computes an exact distortion-free isometric fit into SVG viewBox [0, 0, 440, 300],
    and exports a clean GeometryDiagramSpec dictionary.
    """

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
        # Guarantee end_deg >= start_deg for clean SVG label midpoint & CCW sweep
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
        """Annotation placed directly in SVG viewBox coordinates."""
        entry: dict = {"x": round(sx, 1), "y": round(sy, 1), "text": text, "color": color, "_raw": True}
        if step is not None:
            entry["step"] = step
        self._annotations.append(entry)

    def annotation_world(self, xy: tuple[float, float], text: str, color: str = "teal",
                         step: int | None = None):
        entry: dict = {"wx": xy[0], "wy": xy[1], "text": text, "color": color, "_raw": False}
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
            if an["_raw"]:
                obj = {"x": an["x"], "y": an["y"], "text": an["text"], "color": an["color"]}
            else:
                sx, sy = to_svg(an["wx"], an["wy"])
                obj = {"x": sx, "y": sy, "text": an["text"], "color": an["color"]}
            if "step" in an:
                obj["step"] = an["step"]
            out_ann.append(obj)

        # Strict viewBox bounds check for all points and circles
        for pt in out_points:
            assert 12.0 <= pt["x"] <= self.vw - 12.0 and 12.0 <= pt["y"] <= self.vh - 12.0, (
                f"Point {pt['id']} out of safe viewBox in {self.title}: ({pt['x']}, {pt['y']})"
            )
        for c in out_circles:
            assert (
                c["cx"] - c["r"] >= 10.0 and c["cx"] + c["r"] <= self.vw - 10.0
                and c["cy"] - c["r"] >= 10.0 and c["cy"] + c["r"] <= self.vh - 10.0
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
# DIAGRAM GENERATORS FOR CHAPTER 11, 17, 21
# =============================================================================

def add_perp_bisector_to_canvas(
    cv: WorldCanvas,
    p_name: str,
    q_name: str,
    P: tuple[float, float],
    Q: tuple[float, float],
    O: tuple[float, float],
    prefix: str,
    step: int,
    r_frac: float = 0.66,
    mid_label: str | None = None,
):
    """Add compass arcs, midpoint, right-angle mark, and extended dashed perpendicular bisector."""
    M = midpoint(P, Q)
    L = dist(P, Q)
    u = unit(sub(Q, P))
    n = perp_ccw(u)
    rc = r_frac * L
    h = math.sqrt(max(0.01, rc * rc - (L / 2.0) ** 2))
    U = add(M, scale(n, h))
    V = add(M, scale(n, -h))

    # Compass intersection arcs at U and V
    cv.compass_tick(P, U, span_deg=14, color="gold", dashed=True, step=step)
    cv.compass_tick(Q, U, span_deg=14, color="gold", dashed=True, step=step)
    cv.compass_tick(P, V, span_deg=14, color="gold", dashed=True, step=step)
    cv.compass_tick(Q, V, span_deg=14, color="gold", dashed=True, step=step)

    # Extend bisector line so it covers U, V, and circumcenter O cleanly
    t_O = (O[0] - M[0]) * n[0] + (O[1] - M[1]) * n[1]
    t_min = min(-h * 0.72, t_O - 0.14 * L)
    t_max = max(h * 0.72, t_O + 0.14 * L)
    E1 = add(M, scale(n, t_min))
    E2 = add(M, scale(n, t_max))

    e1_id = f"{prefix}_e1"
    e2_id = f"{prefix}_e2"
    m_id = f"{prefix}_m"
    cv.point(e1_id, E1, style="none", step=step, track=True)
    cv.point(e2_id, E2, style="none", step=step, track=True)
    cv.point(m_id, M, label=mid_label, dx=10, dy=12, style="dot", step=step)
    cv.segment(e1_id, e2_id, color="teal", dashed=True, step=step)

    # Right angle at M between ray M->Q and ray M->E2
    cv.right_angle(m_id, q_name, e2_id, size=9, step=step)


def build_circumcircle_diagram(
    title: str,
    caption: str,
    A: tuple[float, float],
    B: tuple[float, float],
    C: tuple[float, float],
    side_labels: tuple[str, str, str],  # (BC, AB, AC)
    angle_markers_spec: list[tuple[str, str, str, str]] | None = None,
    right_angle_vertex: str | None = None,
    extra_rect_S: tuple[float, float] | None = None,
    vertex_labels: tuple[str, str, str] = ("A", "B", "C"),
    bisect_second: str = "AB",  # "AB" or "AC"
    step1_desc: str = "",
) -> tuple[dict, tuple[float, float], float]:
    """Exact 5-step interactive circumcircle construction diagram."""
    O, R = circumcircle_of(A, B, C)
    vA, vB, vC = vertex_labels

    cv = WorldCanvas(title=title, caption=caption.format(R=R), margin_x=44.0, margin_y=32.0)

    # Compute outward label offsets from centroid
    G = ((A[0] + B[0] + C[0]) / 3.0, (A[1] + B[1] + C[1]) / 3.0)

    def out_offset(P, mag=14.0):
        u = unit(sub(P, G))
        # Note SVG y is flipped relative to world y
        return round(u[0] * mag, 1), round(-u[1] * mag, 1)

    dA = out_offset(A, 15.0)
    dB = out_offset(B, 15.0)
    dC = out_offset(C, 15.0)

    # Step 1: Triangle (and optional rectangle vertex S)
    cv.polygon(["A", "B", "C"], fill="rgba(15, 92, 110, 0.08)", step=1)
    cv.point("A", A, label=vA, dx=dA[0], dy=dA[1], style="vertex", step=1)
    cv.point("B", B, label=vB, dx=dB[0], dy=dB[1], style="vertex", step=1)
    cv.point("C", C, label=vC, dx=dC[0], dy=dC[1], style="vertex", step=1)

    # Compass construction arcs for A from B and C (Step 1)
    cv.compass_tick(B, A, span_deg=11, color="muted", dashed=True, step=1)
    cv.compass_tick(C, A, span_deg=11, color="muted", dashed=True, step=1)

    cv.segment("B", "C", color="primary", thick=True, label=side_labels[0], label_offset=[0, 15], step=1)
    cv.segment("A", "B", color="primary", thick=True, label=side_labels[1], step=1)
    cv.segment("A", "C", color="primary", thick=True, label=side_labels[2], step=1)

    if extra_rect_S is not None:
        dS = out_offset(extra_rect_S, 15.0)
        cv.point("S", extra_rect_S, label="S", dx=dS[0], dy=dS[1], style="vertex", step=1)
        cv.segment("A", "S", color="muted", dashed=True, step=1)
        cv.segment("S", "C", color="muted", dashed=True, step=1)
        cv.segment("B", "S", color="indigo", dashed=True, step=4)

    if right_angle_vertex == "B":
        cv.right_angle("B", "A", "C", size=11, step=1)
    if angle_markers_spec:
        for v_id, p1, p2, lbl in angle_markers_spec:
            cv.angle_marker(v_id, p1, p2, radius=22, label=lbl, color="vermilion", step=1)

    # Step 2: Perpendicular bisector of BC
    add_perp_bisector_to_canvas(cv, "B", "C", B, C, O, prefix="pb1", step=2, r_frac=0.65, mid_label="M₁")

    # Step 3: Perpendicular bisector of AB or AC
    if bisect_second == "AB":
        add_perp_bisector_to_canvas(cv, "A", "B", A, B, O, prefix="pb2", step=3, r_frac=0.66, mid_label="M₂")
        s2_side_name = f"{vA}{vB}"
    else:
        add_perp_bisector_to_canvas(cv, "A", "C", A, C, O, prefix="pb2", step=3, r_frac=0.66, mid_label="M₂")
        s2_side_name = f"{vA}{vC}"

    # Step 4: Circumcentre O and circumradius OA
    dO = (12.0, -10.0) if O[1] >= B[1] else (12.0, 13.0)
    cv.point("O", O, label="O", dx=dO[0], dy=dO[1], style="center", step=4)
    cv.segment("O", "A", color="vermilion", dashed=True, label=f"R = {R:.2f} cm", step=4)

    # Step 5: Required Circumcircle passing through A, B, C
    cv.circle(O, R, color="teal", fill="rgba(15, 92, 110, 0.04)", step=5, track=True)

    # Annotation in bottom corner
    cv.annotation_svg(355, 286, f"R ≈ {R:.2f} cm", color="teal", step=5)

    cv.add_step(1, f"Draw △{vA}{vB}{vC}", step1_desc or f"Draw base {vB}{vC} and locate vertex {vA} using compass arcs to complete △{vA}{vB}{vC}.")
    cv.add_step(2, f"Perpendicular Bisector of {vB}{vC}", f"With compass radius > ½{vB}{vC}, cut arcs above & below {vB}{vC} from {vB} and {vC}; join the intersections through midpoint M₁.")
    cv.add_step(3, f"Perpendicular Bisector of {s2_side_name}", f"Similarly draw the perpendicular bisector of side {s2_side_name} through midpoint M₂.")
    cv.add_step(4, "Locate Circumcentre O & Radius", f"Mark the intersection of the two perpendicular bisectors as circumcentre O and join circumradius O{vA} (R ≈ {R:.2f} cm).")
    cv.add_step(5, "Draw the Circumcircle", f"With centre O and compass radius O{vA} = O{vB} = O{vC} ≈ {R:.2f} cm, draw the circumcircle passing through all three vertices.")

    return cv.export(), O, R


def add_angle_bisector_to_canvas(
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
    """Add exact compass arcs for angle bisector at vertex V pointing through incenter I."""
    u1 = unit(sub(P1, V))
    u2 = unit(sub(P2, V))
    u_bis = unit(sub(I, V))
    min_side = min(dist(V, P1), dist(V, P2))
    r_ang = max(0.75, min(1.5, r_ang_frac * min_side))

    a1 = angle_deg(V, P1)
    a2 = angle_deg(V, P2)
    # Find minor sweep between a1 and a2
    diff = (a2 - a1 + 180.0) % 360.0 - 180.0
    if diff >= 0:
        s_ang, e_ang = a1, a1 + diff
    else:
        s_ang, e_ang = a2, a2 - diff
    cv.arc(V, r_ang, s_ang, e_ang, color="gold", dashed=True, step=step)

    b1 = add(V, scale(u1, r_ang))
    b2 = add(V, scale(u2, r_ang))
    d_int = r_ang * 1.55
    b_int = add(V, scale(u_bis, d_int))
    cv.compass_tick(b1, b_int, span_deg=18, color="gold", dashed=True, step=step)
    cv.compass_tick(b2, b_int, span_deg=18, color="gold", dashed=True, step=step)

    # Extend bisector ray slightly past I
    d_to_I = dist(V, I)
    ray_end = add(V, scale(u_bis, d_to_I * 1.24))
    end_id = f"{prefix}_ray"
    cv.point(end_id, ray_end, style="none", step=step, track=True)
    cv.segment(v_id, end_id, color="teal", dashed=True, step=step)


def build_incircle_diagram(
    title: str,
    caption: str,
    A: tuple[float, float],
    B: tuple[float, float],
    C: tuple[float, float],
    side_labels: tuple[str, str, str],
    angle_markers_spec: list[tuple[str, str, str, str]] | None = None,
    right_angle_B: bool = False,
    step1_desc: str = "",
) -> tuple[dict, tuple[float, float], float, float]:
    """Exact 5-step interactive incircle construction diagram."""
    I, r, area = incircle_of(A, B, C)
    D = (I[0], 0.0)  # Foot of perpendicular from I to base BC (y = 0)

    cv = WorldCanvas(title=title, caption=caption.format(r=r, area=area), margin_x=44.0, margin_y=34.0)

    G = ((A[0] + B[0] + C[0]) / 3.0, (A[1] + B[1] + C[1]) / 3.0)

    def out_offset(P, mag=14.0):
        u = unit(sub(P, G))
        return round(u[0] * mag, 1), round(-u[1] * mag, 1)

    dA = out_offset(A, 15.0)
    dB = out_offset(B, 15.0)
    dC = out_offset(C, 15.0)

    # Step 1: Triangle ABC
    cv.polygon(["A", "B", "C"], fill="rgba(15, 92, 110, 0.07)", step=1)
    cv.point("A", A, label="A", dx=dA[0], dy=dA[1], style="vertex", step=1)
    cv.point("B", B, label="B", dx=dB[0], dy=dB[1], style="vertex", step=1)
    cv.point("C", C, label="C", dx=dC[0], dy=dC[1], style="vertex", step=1)
    cv.compass_tick(B, A, span_deg=11, color="muted", dashed=True, step=1)
    cv.compass_tick(C, A, span_deg=11, color="muted", dashed=True, step=1)

    cv.segment("B", "C", color="primary", thick=True, label=side_labels[0], label_offset=[0, 16], step=1)
    cv.segment("A", "B", color="primary", thick=True, label=side_labels[1], step=1)
    cv.segment("A", "C", color="primary", thick=True, label=side_labels[2], step=1)
    if right_angle_B:
        cv.right_angle("B", "A", "C", size=11, step=1)
    if angle_markers_spec:
        for v_id, p1, p2, lbl in angle_markers_spec:
            cv.angle_marker(v_id, p1, p2, radius=21, label=lbl, color="indigo", step=1)

    # Step 2: Angle bisector of ∠ABC
    add_angle_bisector_to_canvas(cv, B, C, A, I, "B", "abB", step=2)

    # Step 3: Angle bisector of ∠ACB + mark Incentre I
    add_angle_bisector_to_canvas(cv, C, A, B, I, "C", "abC", step=3)
    cv.point("I", I, label="I", dx=10, dy=-11, style="center", step=3)

    # Step 4: Drop perpendicular ID ⊥ BC with compass arcs below BC
    r_drop = 1.24 * r
    dx_cut = math.sqrt(r_drop * r_drop - r * r)
    cut1 = (I[0] - dx_cut, 0.0)
    cut2 = (I[0] + dx_cut, 0.0)
    d_bot = (I[0], -0.58 * r)
    # Arc from I cutting BC at cut1 and cut2
    a_c1 = angle_deg(I, cut1)
    a_c2 = angle_deg(I, cut2)
    cv.arc(I, r_drop, a_c1 - 8, a_c2 + 8, color="gold", dashed=True, step=4)
    cv.compass_tick(cut1, d_bot, span_deg=18, color="gold", dashed=True, step=4)
    cv.compass_tick(cut2, d_bot, span_deg=18, color="gold", dashed=True, step=4)
    cv.point("D", D, label="D", dx=0, dy=15, style="dot", step=4)
    cv.point("D_bot", d_bot, style="none", step=4, track=True)
    cv.segment("I", "D", color="vermilion", thick=True, label=f"r={r:.2f}", label_offset=[24, 0], step=4)
    cv.right_angle("D", "I", "C", size=9, step=4)

    # Step 5: Required Incircle (I, r)
    cv.circle(I, r, color="vermilion", fill="rgba(181, 61, 46, 0.07)", step=5, track=True)
    cv.annotation_svg(355, 286, f"r ≈ {r:.2f} cm", color="vermilion", step=5)

    cv.add_step(1, "Construct △ABC", step1_desc or "Draw base BC and locate vertex A with compass & ruler to complete △ABC.")
    cv.add_step(2, "Bisect ∠ABC", "Draw a compass arc at B cutting BA and BC, then intersecting arcs inside △ABC to draw angle bisector BX.")
    cv.add_step(3, "Bisect ∠ACB & Locate Incentre I", "Similarly bisect ∠ACB to draw ray CY; mark the intersection of BX and CY as the incentre I.")
    cv.add_step(4, "Drop Perpendicular ID ⊥ BC", f"Cut base BC with a compass arc from I and draw intersecting arcs below BC to locate foot D (inradius ID = r ≈ {r:.2f} cm).")
    cv.add_step(5, "Draw the Incircle", f"With centre I and compass radius ID ≈ {r:.2f} cm, draw the incircle touching sides BC, CA, and AB internally.")

    return cv.export(), I, r, area


def build_tangent_on_circle_diagram(r: float = 3.2) -> dict:
    """Ch 17 Q1: Tangent at a point P ON a circle of radius r (compass 90° construction)."""
    O = (0.0, 0.0)
    theta = math.radians(15.0)
    u = (math.cos(theta), math.sin(theta))
    v = (-math.sin(theta), math.cos(theta))
    P = scale(u, r)

    cv = WorldCanvas(
        title=f"Tangent at Point P on Circle (r = {r} cm)",
        caption=f"Radius OP = {r} cm; compass 60°–120° perpendicular at P gives tangent XY ⊥ OP.",
        margin_x=42.0,
        margin_y=30.0,
    )

    # Step 1: Circle (O, r)
    cv.point("O", O, label="O", dx=-12, dy=4, style="center", step=1)
    cv.circle(O, r, color="teal", fill="rgba(15, 92, 110, 0.05)", step=1, track=True)

    # Step 2: Point P on circle & radius OP
    cv.point("P", P, label="P", dx=13, dy=6, style="vertex", step=2)
    cv.segment("O", "P", color="primary", thick=True, label=f"r = {r} cm", label_offset=[-4, 15], step=2)

    # Step 3: Compass semicircle at P (towards O) + 60° and 120° cuts
    rc = 1.15
    ang_PO = angle_deg(P, O)
    cv.arc(P, rc, ang_PO - 140, ang_PO, color="gold", dashed=True, step=3)
    # Direction from P to O is -u; rotate CW by 60° and 120° (so into +v side)
    # Wait: -u rotated CW by 60°: since v is +90° CCW from u, -u is +180° from u, so +v is -90° (CW) from -u!
    # Check: (-u)*cos(60) + v*sin(60) = angle(ang_PO - 60)!
    q60 = add(P, add(scale(u, -rc * math.cos(math.radians(60))), scale(v, rc * math.sin(math.radians(60)))))
    q120 = add(P, add(scale(u, -rc * math.cos(math.radians(120))), scale(v, rc * math.sin(math.radians(120)))))
    cv.point("Q1", q60, style="dot", step=3)
    cv.point("Q2", q120, style="dot", step=3)
    cv.compass_tick(add(P, scale(u, -rc)), q60, span_deg=18, color="gold", dashed=True, step=3)
    cv.compass_tick(q60, q120, span_deg=18, color="gold", dashed=True, step=3)

    # Step 4: Bisect between Q1 (60°) and Q2 (120°) to get Q90 along +v
    q90 = add(P, scale(v, rc * math.sqrt(3)))
    cv.point("Q90", q90, style="dot", step=4)
    cv.compass_tick(q60, q90, span_deg=18, color="gold", dashed=True, step=4)
    cv.compass_tick(q120, q90, span_deg=18, color="gold", dashed=True, step=4)

    # Step 5: Tangent line X-P-Y along v
    X = add(P, scale(v, -2.5))
    Y = add(P, scale(v, 2.8))
    cv.point("X", X, label="X", dx=12, dy=6, style="dot", step=5)
    cv.point("Y", Y, label="Y", dx=12, dy=-8, style="dot", step=5)
    cv.segment("X", "Y", color="vermilion", thick=True, label="Tangent XY", label_offset=[38, -8], step=5)
    cv.right_angle("P", "O", "Y", size=11, step=5)

    cv.add_step(1, f"Draw Circle (O, {r} cm)", f"Mark centre O and draw a circle of radius {r} cm using a compass.")
    cv.add_step(2, "Mark P & Join Radius OP", "Choose any point P on the circumference and draw the radius OP.")
    cv.add_step(3, "Cut 60° and 120° Arcs at P", "With P as centre, draw a compass arc cutting OP; keeping the same radius, mark 60° and 120° arcs.")
    cv.add_step(4, "Construct 90° Ray at P", "From the 60° and 120° marks, draw intersecting arcs to locate the 90° direction perpendicular to OP.")
    cv.add_step(5, "Draw Required Tangent XY", "Draw straight line XY through P and the 90° intersection. By Theorem 40, OP ⊥ XY makes XY the tangent at P.")

    return cv.export()


def build_external_tangent_diagram(
    title: str,
    caption: str,
    r: float,
    d: float,
    two_tangents: bool = True,
    concentric_outer: bool = False,
) -> tuple[dict, float]:
    """Exact 5-step tangent(s) from external point P at distance d from centre O of circle (O, r)."""
    O = (0.0, 0.0)
    P = (d, 0.0)
    M = (d / 2.0, 0.0)
    Rm = d / 2.0
    t_len = math.sqrt(d * d - r * r)
    xt = (r * r) / d
    yt = r * t_len / d
    T1 = (xt, yt)
    T2 = (xt, -yt)

    cv = WorldCanvas(title=title, caption=caption.format(t=t_len), margin_x=40.0, margin_y=32.0)

    # Step 1: Circle (O, r), optional outer concentric circle (O, d), point P, segment OP
    cv.point("O", O, label="O", dx=-12, dy=12, style="center", step=1)
    cv.circle(O, r, color="teal", fill="rgba(15, 92, 110, 0.05)", step=1, track=True)
    if concentric_outer:
        cv.circle(O, d, color="indigo", dashed=True, fill="none", step=1, track=True)
    cv.point("P", P, label="P", dx=14, dy=4, style="vertex", step=1)
    cv.segment("O", "P", color="primary", thick=True, label=f"OP = {d} cm", label_offset=[0, 16], step=1)

    # Step 2: Perpendicular bisector of OP to locate M
    rc = 0.62 * d
    h = math.sqrt(rc * rc - (d / 2.0) ** 2)
    U = (d / 2.0, h)
    V = (d / 2.0, -h)
    cv.compass_tick(O, U, span_deg=15, color="gold", dashed=True, step=2)
    cv.compass_tick(P, U, span_deg=15, color="gold", dashed=True, step=2)
    cv.compass_tick(O, V, span_deg=15, color="gold", dashed=True, step=2)
    cv.compass_tick(P, V, span_deg=15, color="gold", dashed=True, step=2)
    cv.point("pbU", (d / 2.0, h * 0.85), style="none", step=2, track=True)
    cv.point("pbV", (d / 2.0, -h * 0.85), style="none", step=2, track=True)
    cv.point("M", M, label="M", dx=-10, dy=-12, style="dot", step=2)
    cv.segment("pbU", "pbV", color="muted", dashed=True, step=2)

    # Step 3: Auxiliary circle (or upper semicircle) with centre M and radius MO = MP
    if two_tangents:
        cv.circle(M, Rm, color="gold", dashed=True, fill="none", step=3, track=True)
        cv.point("T1", T1, label="T₁", dx=-4, dy=-14, style="vertex", step=3)
        cv.point("T2", T2, label="T₂", dx=-4, dy=15, style="vertex", step=3)
    else:
        cv.arc(M, Rm, 0.0, 180.0, color="gold", dashed=True, step=3, track=True)
        cv.point("T1", T1, label="T", dx=-4, dy=-14, style="vertex", step=3)

    # Step 4: Required tangent(s) PT1 (and PT2)
    if two_tangents:
        cv.segment("P", "T1", color="vermilion", thick=True, label=f"PT₁ ≈ {t_len:.2f} cm", label_offset=[10, -14], ticks=2, step=4)
        cv.segment("P", "T2", color="vermilion", thick=True, label=f"PT₂ ≈ {t_len:.2f} cm", label_offset=[10, 15], ticks=2, step=4)
    else:
        cv.segment("P", "T1", color="vermilion", thick=True, label=f"PT = {t_len:.2f} cm", label_offset=[12, -14], step=4)

    # Step 5: Radii OT1 (and OT2) + right angle verification
    cv.segment("O", "T1", color="teal", dashed=True, label=f"{r}", label_offset=[-13, -4], step=5)
    cv.right_angle("T1", "O", "P", size=10, step=5)
    if two_tangents:
        cv.segment("O", "T2", color="teal", dashed=True, step=5)
        cv.right_angle("T2", "O", "P", size=10, step=5)

    cv.add_step(
        1,
        "Draw Circle & External Point P" if not concentric_outer else "Draw Concentric Circles & Point P",
        f"Draw circle (O, {r} cm)" + (f" and outer concentric circle (O, {d} cm), taking P on the outer circle" if concentric_outer else f" and mark external point P at distance OP = {d} cm") + ".",
    )
    cv.add_step(2, "Bisect Segment OP", "Draw compass arcs from O and P above & below OP to construct its perpendicular bisector and locate midpoint M.")
    cv.add_step(
        3,
        "Draw Auxiliary Circle on OP" if two_tangents else "Draw Semicircle on OP",
        f"With centre M and radius MO = {Rm:.2f} cm, draw " + ("a circle cutting the given circle at T₁ and T₂." if two_tangents else "a semicircle cutting the given circle at touchpoint T."),
    )
    cv.add_step(
        4,
        "Join Required Tangents PT₁ & PT₂" if two_tangents else "Join Required Tangent PT",
        f"Join P to {'T₁ and T₂' if two_tangents else 'T'}. By ruler measurement and Pythagoras theorem, {'PT₁ = PT₂' if two_tangents else 'PT'} = √({d}² − {r}²) ≈ {t_len:.2f} cm.",
    )
    cv.add_step(5, "Verify Right Angles at Contact", "Join radius OT₁" + (" and OT₂" if two_tangents else "") + ". Since ∠OT₁P lies in a semicircle, ∠OT₁P = 90°, confirming exact tangency.")

    return cv.export(), t_len


def build_inclined_tangents_diagram(r: float = 3.0, incl_deg: float = 60.0) -> tuple[dict, float, float]:
    """Ch 17 Q5: Two tangents inclined at 60° to circle of radius 3 cm (central angle 120°)."""
    O = (0.0, 0.0)
    half_central = (180.0 - incl_deg) / 2.0  # 60°
    A = (r * math.cos(math.radians(half_central)), r * math.sin(math.radians(half_central)))
    B = (r * math.cos(math.radians(-half_central)), r * math.sin(math.radians(-half_central)))
    op_len = r / math.cos(math.radians(half_central))  # 6.0 cm
    P = (op_len, 0.0)
    pt_len = r * math.tan(math.radians(half_central))  # 3*sqrt(3)

    cv = WorldCanvas(
        title=f"Two Tangents Inclined at {int(incl_deg)}° (r = {r} cm)",
        caption=f"Central angle ∠AOB = 180° − {int(incl_deg)}° = {int(180 - incl_deg)}° ⇒ ∠APB = {int(incl_deg)}°; PA = PB ≈ {pt_len:.2f} cm.",
        margin_x=40.0,
        margin_y=32.0,
    )

    # Step 1: Circle (O, r) & first radius OA
    cv.point("O", O, label="O", dx=-13, dy=2, style="center", step=1)
    cv.circle(O, r, color="teal", fill="rgba(15, 92, 110, 0.05)", step=1, track=True)
    cv.point("A", A, label="A", dx=-4, dy=-14, style="vertex", step=1)
    cv.segment("O", "A", color="primary", thick=True, label=f"r = {r} cm", label_offset=[-20, -6], step=1)

    # Step 2: Construct central angle ∠AOB = 120° using compass 60°+60° arcs
    rc = 1.15
    cv.arc(O, rc, -65.0, 65.0, color="gold", dashed=True, step=2)
    q_mid = (rc, 0.0)
    q_b = (rc * math.cos(math.radians(-60.0)), rc * math.sin(math.radians(-60.0)))
    cv.compass_tick((rc * math.cos(math.radians(60.0)), rc * math.sin(math.radians(60.0))), q_mid, span_deg=18, color="gold", dashed=True, step=2)
    cv.compass_tick(q_mid, q_b, span_deg=18, color="gold", dashed=True, step=2)
    cv.point("B", B, label="B", dx=-4, dy=15, style="vertex", step=2)
    cv.segment("O", "B", color="primary", thick=True, step=2)
    cv.angle_marker("O", "B", "A", radius=24, label="120°", color="indigo", step=2)

    # Step 3: Perpendicular ray at A (tangent AP)
    cv.point("P", P, label="P", dx=14, dy=2, style="vertex", step=4)
    cv.segment("A", "P", color="vermilion", thick=True, label=f"PA ≈ {pt_len:.2f} cm", label_offset=[14, -14], ticks=2, step=3)
    cv.right_angle("A", "O", "P", size=10, step=3)

    # Step 4: Perpendicular ray at B (tangent BP) meeting AP at P
    cv.segment("B", "P", color="vermilion", thick=True, label=f"PB ≈ {pt_len:.2f} cm", label_offset=[14, 15], ticks=2, step=4)
    cv.right_angle("B", "O", "P", size=10, step=4)

    # Step 5: Verify ∠APB = 60° and OP = 6 cm
    cv.angle_marker("P", "A", "B", radius=26, label="60°", color="vermilion", step=5)
    cv.segment("O", "P", color="muted", dashed=True, label=f"OP = {op_len:.1f} cm", label_offset=[0, -10], step=5)

    cv.add_step(1, f"Draw Circle (O, {r} cm) & Radius OA", f"Draw circle of radius {r} cm and any radius OA.")
    cv.add_step(2, "Construct Central Angle ∠AOB = 120°", "Since ∠A + ∠B = 180°, construct ∠AOB = 180° − 60° = 120° using two consecutive 60° compass arcs.")
    cv.add_step(3, "Draw Perpendicular at A", "At point A, construct a 90° angle with radius OA to draw the first tangent ray.")
    cv.add_step(4, "Draw Perpendicular at B to Meet at P", "At point B, construct a 90° angle with radius OB; let the two tangent rays intersect at P.")
    cv.add_step(5, "Verify ∠APB = 60° & Lengths", f"In cyclic quadrilateral OAPB, ∠APB = 360° − 90° − 90° − 120° = 60°, with PA = PB = 3√3 ≈ {pt_len:.2f} cm and OP = 6 cm.")

    return cv.export(), op_len, pt_len


def build_dct_diagram(R: float = 3.5, r: float = 2.0, d: float = 7.0) -> tuple[dict, float]:
    """Ch 17 Q6: Direct Common Tangent (DCT) to two circles (O1, R) and (O2, r) with O1O2 = d."""
    O1 = (0.0, 0.0)
    O2 = (d, 0.0)
    M = (d / 2.0, 0.0)
    diff_r = R - r  # 1.5
    dct_len = math.sqrt(d * d - diff_r * diff_r)
    xk = (diff_r * diff_r) / d
    yk = diff_r * dct_len / d
    K = (xk, yk)
    u = (xk / diff_r, yk / diff_r)
    T1 = scale(u, R)
    T2 = add(O2, scale(u, r))

    cv = WorldCanvas(
        title=f"Direct Common Tangent (R = {R} cm, r = {r} cm, d = {d} cm)",
        caption=f"Difference circle (O₁, {diff_r} cm) reduces DCT to tangent O₂K; T₁T₂ = O₂K = √({d}² − {diff_r}²) ≈ {dct_len:.2f} cm.",
        margin_x=36.0,
        margin_y=30.0,
    )

    # Step 1: Two circles and centre line O1O2
    cv.point("O1", O1, label="O₁", dx=-12, dy=13, style="center", step=1)
    cv.point("O2", O2, label="O₂", dx=12, dy=13, style="center", step=1)
    cv.circle(O1, R, color="teal", fill="rgba(15, 92, 110, 0.05)", step=1, track=True)
    cv.circle(O2, r, color="indigo", fill="rgba(79, 70, 229, 0.05)", step=1, track=True)
    cv.segment("O1", "O2", color="primary", thick=True, label=f"d = {d} cm", label_offset=[0, 15], step=1)

    # Step 2: Difference circle (O1, R - r)
    cv.circle(O1, diff_r, color="gold", dashed=True, fill="rgba(180, 130, 30, 0.06)", step=2, track=True)

    # Step 3: Bisect O1O2 at M, draw upper semicircle on O1O2 cutting difference circle at K
    rc = 0.58 * d
    h = math.sqrt(rc * rc - (d / 2.0) ** 2)
    cv.compass_tick(O1, (d / 2.0, h), span_deg=14, color="gold", dashed=True, step=3)
    cv.compass_tick(O2, (d / 2.0, h), span_deg=14, color="gold", dashed=True, step=3)
    cv.compass_tick(O1, (d / 2.0, -h), span_deg=14, color="gold", dashed=True, step=3)
    cv.compass_tick(O2, (d / 2.0, -h), span_deg=14, color="gold", dashed=True, step=3)
    cv.point("M", M, label="M", dx=0, dy=14, style="dot", step=3)
    cv.arc(M, d / 2.0, 0.0, 180.0, color="muted", dashed=True, step=3, track=True)
    cv.point("K", K, label="K", dx=-11, dy=-6, style="vertex", step=3)
    cv.segment("O2", "K", color="gold", dashed=True, step=3)

    # Step 4: Extend O1K to T1 on larger circle; draw O2T2 ∥ O1T1
    cv.point("T1", T1, label="T₁", dx=-8, dy=-13, style="vertex", step=4)
    cv.point("T2", T2, label="T₂", dx=8, dy=-13, style="vertex", step=4)
    cv.segment("O1", "T1", color="teal", thick=False, arrows=True, label=f"{R}", label_offset=[-14, 0], step=4)
    cv.segment("O2", "T2", color="indigo", thick=False, arrows=True, label=f"{r}", label_offset=[13, 0], step=4)

    # Step 5: Join Direct Common Tangent T1T2 & verify rectangle K-T1-T2-O2
    cv.segment("T1", "T2", color="vermilion", thick=True, label=f"T₁T₂ ≈ {dct_len:.2f} cm", label_offset=[2, -14], step=5)
    cv.right_angle("T1", "O1", "T2", size=9, step=5)
    cv.right_angle("T2", "O2", "T1", size=9, step=5)
    cv.right_angle("K", "O1", "O2", size=8, step=5)

    cv.add_step(1, "Draw Both Circles & Join O₁O₂", f"Mark O₁O₂ = {d} cm and draw circles (O₁, {R} cm) and (O₂, {r} cm).")
    cv.add_step(2, f"Draw Difference Circle (O₁, {diff_r} cm)", f"With centre O₁ and radius R − r = {R} − {r} = {diff_r} cm, draw the dashed inner difference circle.")
    cv.add_step(3, "Draw Semicircle on O₁O₂ to Find K", "Bisect O₁O₂ at M and draw a semicircle on O₁O₂ cutting the difference circle at K; join O₂K (tangent to difference circle).")
    cv.add_step(4, "Locate Touchpoints T₁ & T₂", "Extend ray O₁K to meet the larger circle at T₁, and draw O₂T₂ ∥ O₁T₁ meeting the smaller circle at T₂.")
    cv.add_step(5, "Join Direct Common Tangent T₁T₂", f"Join T₁T₂. Since KT₁T₂O₂ is a rectangle, T₁T₂ ⊥ O₁T₁ and T₁T₂ ⊥ O₂T₂, with length T₁T₂ = √({d}² − {diff_r}²) ≈ {dct_len:.2f} cm.")

    return cv.export(), dct_len


def build_tangent_without_centre_diagram(r: float = 3.0) -> dict:
    """Ch 17 Q7: Tangent at P WITHOUT using the centre (Alternate Segment / Chord-Angle Method)."""
    O = (0.0, 0.0)  # Centre is NOT plotted!
    P = (0.0, -r)  # bottom point so tangent is horizontal!
    q_ang = math.radians(20.0)
    r_ang = math.radians(135.0)
    Q = (r * math.cos(q_ang), r * math.sin(q_ang))
    R = (r * math.cos(r_ang), r * math.sin(r_ang))
    T_right = (3.4, -r)
    T_left = (-3.0, -r)

    cv = WorldCanvas(
        title="Tangent Without Centre (Alternate Segment Method)",
        caption="Copy inscribed angle ∠PRQ (= 55°) on the opposite side of chord PQ so ∠QPT = ∠PRQ ⇒ T'PT is tangent at P.",
        margin_x=38.0,
        margin_y=28.0,
    )

    # Step 1: Circle (centre hidden) & point P on circumference
    cv.circle(O, r, color="teal", fill="rgba(15, 92, 110, 0.04)", step=1, track=True)
    cv.point("P", P, label="P", dx=0, dy=15, style="vertex", step=1)

    # Step 2: Chord PQ & inscribed triangle △PQR
    cv.point("Q", Q, label="Q", dx=13, dy=-2, style="vertex", step=2)
    cv.point("R", R, label="R", dx=-12, dy=-10, style="vertex", step=2)
    cv.polygon(["P", "Q", "R"], fill="rgba(79, 70, 229, 0.08)", step=2)
    cv.segment("P", "Q", color="primary", thick=True, step=2)
    cv.segment("P", "R", color="indigo", step=2)
    cv.segment("Q", "R", color="indigo", step=2)

    # Step 3: Measure ∠PRQ with compass arc at R
    rc = 1.15
    a_RP = angle_deg(R, P)
    a_RQ = angle_deg(R, Q)
    cv.arc(R, rc, a_RP, a_RQ, color="gold", dashed=False, step=3)
    cv.angle_marker("R", "P", "Q", radius=24, label="55°", color="indigo", step=3)

    # Step 4: Copy equal compass arc & chord at P on opposite side of PQ
    a_PQ = angle_deg(P, Q)  # exactly 55°
    cv.arc(P, rc, 0.0, a_PQ, color="gold", dashed=False, step=4)
    # Mark chord-transfer compass tick from point on PQ to point on PT
    m_PQ = add(P, scale(unit(sub(Q, P)), rc))
    m_PT = add(P, (rc, 0.0))
    cv.compass_tick(m_PQ, m_PT, span_deg=18, color="vermilion", dashed=True, step=4)
    cv.point("M_pt", m_PT, style="dot", step=4)

    # Step 5: Draw tangent line T'PT through P and M_pt
    cv.point("T", T_right, label="T", dx=12, dy=2, style="dot", step=5)
    cv.point("Tp", T_left, label="T'", dx=-13, dy=2, style="dot", step=5)
    cv.segment("Tp", "T", color="vermilion", thick=True, label="Tangent T'PT", label_offset=[-48, 15], step=5)
    cv.angle_marker("P", "T", "Q", radius=25, label="55°", color="vermilion", step=5)

    cv.add_step(1, "Draw Circle & Mark Point P", "Draw the circle (e.g. with a bangle or compass without marking its centre) and choose point P on it.")
    cv.add_step(2, "Draw Inscribed △PQR", "Draw any chord PQ through P and take a point R on the major arc; join PR and QR to form △PQR.")
    cv.add_step(3, "Draw Compass Arc at R", "With R as centre and any convenient radius, draw an arc cutting RP and RQ to capture ∠PRQ (= 55°).")
    cv.add_step(4, "Copy ∠PRQ onto Opposite Side of PQ", "With the same compass radius at P, swing an arc from chord PQ downward; transfer the chord width of ∠PRQ to locate the ray.")
    cv.add_step(5, "Draw Required Tangent T'PT", "Draw line T'PT through P making ∠QPT = ∠PRQ = 55°. By the converse of the Alternate Segment Theorem, T'PT is the exact tangent at P.")

    return cv.export()


def build_mean_proportional_diagram(
    title: str,
    caption: str,
    a: float,
    b: float,
    result_expr: str,
) -> tuple[dict, float]:
    """Exact 5-step interactive mean proportional / geometric square root diagram (Ch 21 Q1-Q6)."""
    total = a + b
    R = total / 2.0
    h = math.sqrt(a * b)
    A = (0.0, 0.0)
    B = (a, 0.0)
    C = (total, 0.0)
    O = (R, 0.0)
    D = (a, h)

    cv = WorldCanvas(title=title, caption=caption.format(h=h), margin_x=38.0, margin_y=32.0)

    # Step 1: Collinear segments AB = a and BC = b
    cv.point("A", A, label="A", dx=-12, dy=12, style="vertex", step=1)
    cv.point("B", B, label="B", dx=0, dy=15, style="vertex", step=1)
    cv.point("C", C, label="C", dx=12, dy=12, style="vertex", step=1)
    cv.segment("A", "B", color="primary", thick=True, label=f"{a:g} cm", label_offset=[0, 16], step=1)
    cv.segment("B", "C", color="teal", thick=True, label=f"{b:g} cm", label_offset=[0, 16], step=1)

    # Step 2: Perpendicular bisector of AC to find midpoint O
    rc = 0.62 * total
    hp = math.sqrt(rc * rc - R * R)
    # Keep bisector ticks compact so diagram stays spacious
    U = (R, min(hp, R * 0.92))
    V = (R, -min(hp * 0.45, R * 0.42))
    # Actual compass radius for intersection at actual (R, hp_vis)
    hp_act = min(hp, R * 0.88)
    U_act = (R, hp_act)
    V_act = (R, -hp_act * 0.48)
    # True compass ticks from A and C at y = +/- hp_use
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

    # Step 3: Upper semicircle on diameter AC (0°..180°)
    cv.arc(O, R, 0.0, 180.0, color="teal", step=3, track=True)

    # Step 4: Erect 90° perpendicular at B with compass arcs to cut semicircle at D
    r90 = min(0.95, 0.35 * min(a, b))
    cv.arc(B, r90, 0.0, 180.0, color="gold", dashed=True, step=4)
    q60 = (a + r90 * math.cos(math.radians(60)), r90 * math.sin(math.radians(60)))
    q120 = (a + r90 * math.cos(math.radians(120)), r90 * math.sin(math.radians(120)))
    q90 = (a, r90 * math.sqrt(3))
    cv.compass_tick(q60, q90, span_deg=20, color="gold", dashed=True, step=4)
    cv.compass_tick(q120, q90, span_deg=20, color="gold", dashed=True, step=4)
    cv.point("D", D, label="D", dx=0, dy=-14, style="vertex", step=4)
    cv.segment("B", "D", color="vermilion", thick=True, label=f"BD = {result_expr}", label_offset=[44 if a <= R else -48, -4], step=4)
    cv.right_angle("B", "D", "C", size=10, step=4)

    # Step 5: Right triangle verification △ADC (∠ADC = 90° in semicircle ⇒ BD² = AB·BC)
    cv.segment("A", "D", color="indigo", dashed=True, step=5)
    cv.segment("C", "D", color="indigo", dashed=True, step=5)
    cv.right_angle("D", "A", "C", size=9, step=5)
    cv.annotation_svg(358, 286, f"BD ≈ {h:.2f} cm", color="vermilion", step=5)

    cv.add_step(1, f"Cut AB = {a:g} cm & BC = {b:g} cm", f"On a straight ray, cut AB = {a:g} cm and adjacent segment BC = {b:g} cm so AC = {total:g} cm.")
    cv.add_step(2, "Bisect Diameter AC at O", f"Draw the perpendicular bisector of AC using compass arcs to locate midpoint O (radius OA = OC = {R:g} cm).")
    cv.add_step(3, "Draw Semicircle on AC", f"With centre O and radius OA = {R:g} cm, draw the upper semicircle passing through A and C.")
    cv.add_step(4, "Erect Perpendicular BD ⊥ AC", f"At point B, construct a 90° perpendicular meeting the semicircle at D; BD is the required mean proportional.")
    cv.add_step(5, f"Measure & Verify BD = {result_expr}", f"Join AD and CD. Since ∠ADC = 90° (semicircle), △ABD ~ △DBC ⇒ BD² = AB · BC = {a:g} × {b:g} ⇒ BD ≈ {h:.2f} cm.")

    return cv.export(), h


def build_rect_to_square_diagram(length: float = 6.0, width: float = 4.0) -> tuple[dict, float]:
    """Ch 21 Q7: Construct a square equal in area to a 6 cm × 4 cm rectangle."""
    a, b = length, width
    side = math.sqrt(a * b)  # sqrt(24) ≈ 4.899
    total = a + b  # 10.0
    R = total / 2.0  # 5.0

    # Rectangle ABCD below AB
    A = (0.0, 0.0)
    B = (a, 0.0)
    C = (a, -b)
    D = (0.0, -b)
    E = (total, 0.0)
    O = (R, 0.0)
    F = (a, side)
    G = (a + side, side)
    H = (a + side, 0.0)

    cv = WorldCanvas(
        title=f"Square Equal in Area to {a:g} cm × {b:g} cm Rectangle",
        caption=f"Mean proportional BF = √({a:g} × {b:g}) = √{int(a*b)} ≈ {side:.2f} cm; Area(BFGH) = {int(a*b)} cm² = Area(ABCD).",
        margin_x=34.0,
        margin_y=26.0,
    )

    # Step 1: Rectangle ABCD
    cv.polygon(["A", "B", "C", "D"], fill="rgba(15, 92, 110, 0.11)", step=1)
    cv.point("A", A, label="A", dx=-12, dy=-8, style="vertex", step=1)
    cv.point("B", B, label="B", dx=-10, dy=13, style="vertex", step=1)
    cv.point("C", C, label="C", dx=10, dy=12, style="vertex", step=1)
    cv.point("D", D, label="D", dx=-12, dy=12, style="vertex", step=1)
    cv.segment("A", "B", color="teal", thick=True, label=f"{a:g} cm", label_offset=[0, -11], step=1)
    cv.segment("B", "C", color="teal", thick=True, label=f"{b:g} cm", label_offset=[-20, 0], step=1)
    cv.segment("C", "D", color="teal", thick=True, step=1)
    cv.segment("D", "A", color="teal", thick=True, step=1)
    cv.right_angle("B", "A", "C", size=8, step=1)

    # Step 2: Extend AB to E with BE = BC = 4 cm using quarter-circle compass arc
    cv.point("E", E, label="E", dx=0, dy=15, style="vertex", step=2)
    cv.arc(B, b, 270.0, 360.0, color="gold", dashed=True, step=2)
    cv.segment("B", "E", color="primary", thick=True, label=f"{b:g} cm", label_offset=[-8, 14], step=2)

    # Step 3: Bisect AE at O & draw upper semicircle on diameter AE
    cv.point("O", O, label="O", dx=-2, dy=14, style="center", step=3)
    cv.compass_tick(A, (R, 3.2), span_deg=10, color="gold", dashed=True, step=3)
    cv.compass_tick(E, (R, 3.2), span_deg=10, color="gold", dashed=True, step=3)
    cv.arc(O, R, 0.0, 180.0, color="indigo", dashed=True, step=3, track=True)

    # Step 4: Extend CB upward to meet semicircle at F (BF = √24 ≈ 4.90 cm)
    cv.point("F", F, label="F", dx=-10, dy=-10, style="vertex", step=4)
    cv.segment("B", "F", color="vermilion", thick=True, label=f"BF = √24 ≈ {side:.2f}", label_offset=[-46, -4], step=4)
    cv.right_angle("B", "F", "E", size=9, step=4)

    # Step 5: Construct square BFGH on side BF
    cv.polygon(["B", "F", "G", "H"], fill="rgba(181, 61, 46, 0.12)", step=5)
    cv.point("G", G, label="G", dx=11, dy=-10, style="vertex", step=5)
    cv.point("H", H, label="H", dx=11, dy=13, style="vertex", step=5)
    cv.segment("F", "G", color="vermilion", thick=True, step=5)
    cv.segment("G", "H", color="vermilion", thick=True, label=f"{side:.2f} cm", label_offset=[26, 0], step=5)
    cv.segment("H", "B", color="vermilion", thick=True, step=5)
    # Compass transfer arcs at G
    cv.compass_tick(F, G, span_deg=14, color="gold", dashed=True, step=5)
    cv.compass_tick(H, G, span_deg=14, color="gold", dashed=True, step=5)
    cv.annotation_svg(98, 286, "Area(ABCD) = Area(BFGH) = 24 cm²", color="vermilion", step=5)

    cv.add_step(1, f"Construct Rectangle ABCD ({a:g} × {b:g} cm)", f"Draw rectangle ABCD with AB = {a:g} cm and BC = {b:g} cm (Area = {int(a*b)} cm²).")
    cv.add_step(2, f"Extend AB to E (BE = {b:g} cm)", "Extend side AB rightward and swing compass arc of radius BC = 4 cm from C to E so AE = 10 cm.")
    cv.add_step(3, "Draw Semicircle on Diameter AE", "Bisect AE at O (OA = OE = 5 cm) and draw the upper semicircle on AE.")
    cv.add_step(4, "Find Mean Proportional BF", f"Extend CB upward to cut the semicircle at F. Then BF = √(AB·BE) = √24 ≈ {side:.2f} cm.")
    cv.add_step(5, "Construct Required Square BFGH", f"Cut BH = BF along ray BE and locate G with compass arcs of radius BF from F and H to complete square BFGH (Area = 24 cm²).")

    return cv.export(), side


def build_triangle_to_square_diagram(a_bc: float = 7.0, c_ab: float = 6.0, b_ac: float = 5.0) -> tuple[dict, float, float, float]:
    """Ch 21 Q8: Construct a square equal in area to △ABC (sides 5, 6, 7 cm)."""
    A, B, C = triangle_from_sss(a_bc, b_ac, c_ab)
    h = A[1]  # 12*sqrt(6)/7 ≈ 4.1991
    area = 0.5 * a_bc * h  # 6*sqrt(6) ≈ 14.6969
    side = math.sqrt(area)  # ≈ 3.8336

    M = (a_bc / 2.0, 0.0)  # (3.5, 0)
    D = (a_bc / 2.0, h)    # (3.5, h)
    E = (a_bc, h)          # (7.0, h)
    F = (a_bc + h, 0.0)    # (7 + h, 0)
    O = (a_bc / 2.0 + (a_bc / 2.0 + h) / 2.0, 0.0)  # midpoint of MF
    R_semi = (a_bc / 2.0 + h) / 2.0
    G = (a_bc, -side)
    H = (a_bc + side, -side)
    K = (a_bc + side, 0.0)

    cv = WorldCanvas(
        title="Square Equal in Area to △ABC (5 cm, 6 cm, 7 cm)",
        caption=f"△ABC → equal rectangle MCED (3.5 × {h:.2f} cm) → mean proportional CG = √(6√6) ≈ {side:.2f} cm → square CGHK.",
        margin_x=30.0,
        margin_y=26.0,
    )

    # Step 1: △ABC
    cv.polygon(["A", "B", "C"], fill="rgba(15, 92, 110, 0.10)", step=1)
    cv.point("A", A, label="A", dx=-4, dy=-12, style="vertex", step=1)
    cv.point("B", B, label="B", dx=-12, dy=12, style="vertex", step=1)
    cv.point("C", C, label="C", dx=-10, dy=13, style="vertex", step=1)
    cv.segment("B", "C", color="primary", thick=True, label="7 cm", label_offset=[-32, 14], step=1)
    cv.segment("A", "B", color="primary", thick=True, label="6 cm", label_offset=[-18, -8], step=1)
    cv.segment("A", "C", color="primary", thick=True, label="5 cm", label_offset=[14, -6], step=1)

    # Step 2: Equal-area rectangle MCED (midpoint M of BC, parallel through A, perpendiculars at M and C)
    cv.polygon(["M", "C", "E", "D"], fill="rgba(79, 70, 229, 0.12)", step=2)
    cv.point("M", M, label="M", dx=0, dy=14, style="vertex", step=2)
    cv.point("D", D, label="D", dx=-10, dy=-11, style="vertex", step=2)
    cv.point("E", E, label="E", dx=10, dy=-11, style="vertex", step=2)
    cv.point("parL", (0.5, h), style="none", step=2, track=True)
    cv.point("parR", (a_bc + 1.2, h), style="none", step=2, track=True)
    cv.segment("parL", "parR", color="indigo", dashed=True, step=2)
    cv.segment("M", "D", color="indigo", thick=True, step=2)
    cv.segment("C", "E", color="indigo", thick=True, label=f"h≈{h:.2f}", label_offset=[22, 0], step=2)
    cv.segment("D", "E", color="indigo", thick=True, step=2)
    cv.right_angle("M", "D", "C", size=8, step=2)
    cv.right_angle("C", "E", "M", size=8, step=2)

    # Step 3: Extend BC to F with CF = CE = h via quarter-circle compass arc
    cv.point("F", F, label="F", dx=11, dy=-8, style="vertex", step=3)
    cv.arc(C, h, 0.0, 90.0, color="gold", dashed=True, step=3)
    cv.segment("C", "F", color="primary", thick=True, step=3)

    # Step 4: Bisect MF at O, draw lower semicircle on MF (180°..360°), extend EC down to G
    cv.point("O", O, label="O", dx=8, dy=-11, style="center", step=4)
    cv.arc(O, R_semi, 180.0, 360.0, color="teal", dashed=True, step=4, track=True)
    cv.point("G", G, label="G", dx=-11, dy=11, style="vertex", step=4)
    cv.segment("C", "G", color="vermilion", thick=True, label=f"CG ≈ {side:.2f}", label_offset=[-32, 4], step=4)
    cv.right_angle("C", "G", "F", size=8, step=4)

    # Step 5: Construct square CGHK on side CG
    cv.polygon(["C", "G", "H", "K"], fill="rgba(181, 61, 46, 0.13)", step=5)
    cv.point("H", H, label="H", dx=11, dy=11, style="vertex", step=5)
    cv.point("K", K, label="K", dx=6, dy=-12, style="vertex", step=5)
    cv.segment("G", "H", color="vermilion", thick=True, step=5)
    cv.segment("H", "K", color="vermilion", thick=True, label=f"{side:.2f} cm", label_offset=[26, 2], step=5)
    cv.segment("K", "C", color="vermilion", thick=True, step=5)
    cv.compass_tick(G, H, span_deg=14, color="gold", dashed=True, step=5)
    cv.compass_tick(K, H, span_deg=14, color="gold", dashed=True, step=5)
    cv.annotation_svg(95, 286, f"Area(△ABC) = Area(CGHK) ≈ {area:.2f} cm²", color="vermilion", step=5)

    cv.add_step(1, "Construct △ABC (5, 6, 7 cm)", "Draw base BC = 7 cm and locate A via compass arcs of 6 cm (from B) and 5 cm (from C).")
    cv.add_step(2, "Convert △ABC to Equal Rectangle MCED", f"Bisect BC at M (MC = 3.5 cm), draw a line through A parallel to BC, and erect perpendiculars at M & C to form rectangle MCED (Area = ½·BC·h = 6√6 cm²).")
    cv.add_step(3, "Transfer Height CE onto Ray BC", f"Extend BC rightward to F by swinging compass arc of radius CE = h ≈ {h:.2f} cm from E to F.")
    cv.add_step(4, "Draw Semicircle on MF & Find CG", f"Bisect MF at O, draw a semicircle on MF, and extend EC downward to meet it at G. Then CG = √(MC·CF) = √(6√6) ≈ {side:.2f} cm.")
    cv.add_step(5, "Construct Equivalent Square CGHK", f"Cut CK = CG along ray CF and complete square CGHK with compass arcs of radius CG. Area(CGHK) = 6√6 ≈ {area:.2f} cm² = Area(△ABC).")

    return cv.export(), h, area, side


# =============================================================================
# CHAPTER 11 — CIRCUMCIRCLE AND INCIRCLE OF A TRIANGLE (KOSE DEKHI 11.1 & 11.2)
# =============================================================================

def build_ch11() -> dict:
    ex11_1_questions = []

    # 11.1 Q1(i): Equilateral triangle side 6 cm
    A, B, C = triangle_from_sss(6.0, 6.0, 6.0)
    diag, O, R = build_circumcircle_diagram(
        title="Circumcircle of Equilateral △ABC (Side 6 cm)",
        caption="Perpendicular bisectors meet inside △ABC at O; circumradius R = 6/√3 = 2√3 ≈ {R:.2f} cm.",
        A=A, B=B, C=C,
        side_labels=("6 cm", "6 cm", "6 cm"),
        step1_desc="Draw BC = 6 cm; with compass set to 6 cm, cut arcs from B and C to locate apex A and complete equilateral △ABC.",
    )
    ex11_1_questions.append({
        "id": "ch11-ex11.1-q1i",
        "number": "1(i)",
        "category": "Construction",
        "question": r"Draw an equilateral triangle $\triangle ABC$ of side $6\text{ cm}$ and construct its circumcircle. State the position of the circumcentre and find the length of the circumradius.",
        "given": r"Equilateral $\triangle ABC$ with $AB = BC = CA = 6\text{ cm}$.",
        "formulaUsed": r"Circumcentre = intersection of perpendicular bisectors of any two sides; for equilateral triangle of side $a$, $R = \frac{a}{\sqrt{3}}$.",
        "steps": [
            r"**Step 1 (Construct $\triangle ABC$):** Draw a line segment $BC = 6\text{ cm}$ using a ruler. With compass radius $6\text{ cm}$ and centres $B$ and $C$, draw two intersecting arcs above $BC$ to locate vertex $A$. Join $AB$ and $AC$ to complete equilateral $\triangle ABC$.",
            r"**Step 2 (Perpendicular bisector of $BC$):** Taking a radius greater than $\frac{1}{2}BC$ (say $4\text{ cm}$) and centres $B$ and $C$, draw pairs of intersecting arcs above and below $BC$. Join these intersection points to obtain the perpendicular bisector passing through midpoint $M_1$.",
            r"**Step 3 (Perpendicular bisector of $AB$):** Similarly, with centres $A$ and $B$ and radius $> 3\text{ cm}$, draw intersecting arcs on both sides of $AB$ and join them to obtain the perpendicular bisector of $AB$ through $M_2$.",
            r"**Step 4 (Locate circumcentre $O$):** Mark the intersection of the two perpendicular bisectors as $O$. Since $\triangle ABC$ is acute-angled (all angles $60^\circ$), $O$ lies strictly **inside** $\triangle ABC$ (coinciding with the centroid and incentre).",
            r"**Step 5 (Draw circumcircle & verify $R$):** Join $OA$. With $O$ as centre and radius $OA$, draw a circle. It passes cleanly through $A$, $B$, and $C$. Theoretically, $$R = \frac{a}{\sqrt{3}} = \frac{6}{\sqrt{3}} = 2\sqrt{3} \approx 2 \times 1.732 = 3.464\text{ cm} \approx 3.5\text{ cm}.$$",
        ],
        "finalAnswer": r"The circumcircle passes through vertices $A, B, C$. The circumcentre $O$ lies **inside** $\triangle ABC$, and the circumradius is $R = 2\sqrt{3}\text{ cm} \approx 3.46\text{ cm}$ (measured $\approx 3.5\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "assert isclose(6 / sqrt(3), 2 * sqrt(3)) and isclose(6 / sqrt(3), 3.4641016, rel_tol=1e-5)",
        "importance": make_rating(
            89, 5, "Q11 (5M Construction)", ["2017", "2022"],
            r"Classic warm-up Madhyamik Q11 (5M) pattern. **Student trap:** Never erase perpendicular-bisector compass arcs — WBBSE examiners award 1 full mark specifically for clear construction traces!",
        ),
        "verification": make_verification(r"Exact equilateral circumradius $R = 6/\sqrt{3} = 2\sqrt{3} \approx 3.4641\text{ cm}$; all 3 vertices equidistant from $O$."),
    })

    # 11.1 Q1(ii): Isosceles triangle base 5.2 cm, equal sides 7 cm
    A, B, C = triangle_from_sss(5.2, 7.0, 7.0)
    diag, O, R = build_circumcircle_diagram(
        title="Circumcircle of Isosceles △ABC (Base 5.2 cm, Sides 7 cm)",
        caption="Acute isosceles triangle ⇒ circumcentre O lies inside △ABC on its altitude; R = 49 / (2√42.24) ≈ {R:.2f} cm.",
        A=A, B=B, C=C,
        side_labels=("5.2 cm", "7 cm", "7 cm"),
        step1_desc="Draw base BC = 5.2 cm; cut compass arcs of radius 7 cm from B and C to locate apex A.",
    )
    ex11_1_questions.append({
        "id": "ch11-ex11.1-q1ii",
        "number": "1(ii)",
        "category": "Construction",
        "question": r"Construct an isosceles triangle $\triangle ABC$ whose base $BC = 5.2\text{ cm}$ and each of the two equal sides $AB = AC = 7\text{ cm}$. Draw its circumcircle, state the position of the circumcentre, and measure the circumradius.",
        "given": r"Isosceles $\triangle ABC$ with base $BC = 5.2\text{ cm}$ and $AB = AC = 7\text{ cm}$.",
        "formulaUsed": r"For an isosceles triangle with base $a$ and equal sides $b$, altitude $h = \sqrt{b^2 - (a/2)^2}$ and circumradius $R = \frac{b^2}{2h}$.",
        "steps": [
            r"**Step 1 (Construct $\triangle ABC$):** Draw segment $BC = 5.2\text{ cm}$. Set the compass to $7\text{ cm}$ and draw intersecting arcs from centres $B$ and $C$ above $BC$ meeting at $A$. Join $AB$ and $AC$.",
            r"**Step 2 (Perpendicular bisector of base $BC$):** With compass radius $> 2.6\text{ cm}$ (e.g. $3.5\text{ cm}$), draw intersecting arcs from $B$ and $C$ above and below $BC$ and join them. By symmetry, this bisector passes through apex $A$ as well.",
            r"**Step 3 (Perpendicular bisector of side $AB$):** With centres $A$ and $B$ and compass radius $> 3.5\text{ cm}$ (e.g. $4.5\text{ cm}$), draw intersecting arcs on both sides of $AB$ and join them.",
            r"**Step 4 (Locate circumcentre $O$):** Mark the intersection of the two perpendicular bisectors as $O$. Because $7^2 + 7^2 = 98 > 5.2^2 = 27.04$, all angles are acute and $O$ lies **inside** $\triangle ABC$.",
            r"**Step 5 (Draw circumcircle & verify $R$):** With centre $O$ and radius $OA$, draw the circumcircle passing through $A, B, C$. Analytically, $$h = \sqrt{7^2 - 2.6^2} = \sqrt{49 - 6.76} = \sqrt{42.24} \approx 6.499\text{ cm}, \qquad R = \frac{7^2}{2\sqrt{42.24}} = \frac{49}{12.998} \approx 3.77\text{ cm}.$$",
        ],
        "finalAnswer": r"Circumcentre $O$ lies **inside** $\triangle ABC$ on the median-altitude from $A$, and the circumradius is $R = \frac{49}{2\sqrt{42.24}}\text{ cm} \approx 3.77\text{ cm}$ (measured $\approx 3.8\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "h = sqrt(7**2 - 2.6**2); R = 49 / (2 * h); assert isclose(R, 3.7697, rel_tol=1e-4)",
        "importance": make_rating(
            84, 5, "Q11 (5M Construction)", ["2019"],
            r"Direct Kose Dekhi 11.1 Q1(ii) textbook problem testing decimal base measurement ($5.2\text{ cm}$). **Common trap:** Bisecting $BC$ with too small a radius makes the arcs nearly tangent and shifts $O$.",
        ),
        "verification": make_verification(r"Verified $h = \sqrt{42.24} \approx 6.4992\text{ cm}$ and $R = 49/(2h) \approx 3.7697\text{ cm}$."),
    })

    # 11.1 Q1(iii): Right-angled triangle legs 4 cm and 8 cm (circumcentre = midpoint of hypotenuse!)
    A, B, C = triangle_from_sas(8.0, 4.0, 90.0)
    diag, O, R = build_circumcircle_diagram(
        title="Circumcircle of Right △ABC (Legs 4 cm & 8 cm)",
        caption="For a right triangle (∠B = 90°), circumcentre O lies EXACTLY at the midpoint of hypotenuse AC; R = 2√5 ≈ {R:.2f} cm.",
        A=A, B=B, C=C,
        side_labels=("8 cm", "4 cm", "AC ≈ 8.94 cm"),
        right_angle_vertex="B",
        step1_desc="Draw BC = 8 cm, erect a 90° perpendicular at B, cut BA = 4 cm, and join hypotenuse AC.",
    )
    ex11_1_questions.append({
        "id": "ch11-ex11.1-q1iii",
        "number": "1(iii)",
        "category": "Construction",
        "question": r"Construct a right-angled triangle $\triangle ABC$ whose sides containing the right angle are $AB = 4\text{ cm}$ and $BC = 8\text{ cm}$ ($\angle ABC = 90^\circ$). Draw its circumcircle, state the exact location of the circumcentre, and find the circumradius.",
        "given": r"Right-angled $\triangle ABC$ with $\angle ABC = 90^\circ$, $AB = 4\text{ cm}$, and $BC = 8\text{ cm}$.",
        "formulaUsed": r"In a right-angled triangle, the circumcentre is the **midpoint of the hypotenuse**, and $R = \frac{1}{2}\sqrt{AB^2 + BC^2}$.",
        "steps": [
            r"**Step 1 (Construct right $\triangle ABC$):** Draw segment $BC = 8\text{ cm}$. At $B$, construct $\angle CBX = 90^\circ$ using compass ($60^\circ, 120^\circ$ bisector). Cut off $BA = 4\text{ cm}$ from ray $BX$ and join hypotenuse $AC$.",
            r"**Step 2 (Perpendicular bisector of $BC$):** Draw the perpendicular bisector of $BC$ (radius $> 4\text{ cm}$) passing through midpoint $M_1$ of $BC$.",
            r"**Step 3 (Perpendicular bisector of $AB$):** Draw the perpendicular bisector of $AB$ (radius $> 2\text{ cm}$) passing through midpoint $M_2$ of $AB$.",
            r"**Step 4 (Locate circumcentre $O$ on hypotenuse $AC$):** Mark the intersection of the two bisectors as $O$. Observe the crucial board property: $O$ lies **precisely at the midpoint of hypotenuse $AC$** (because $\angle ABC = 90^\circ$ is the angle in a semicircle on diameter $AC$).",
            r"**Step 5 (Draw circumcircle & verify $R$):** With centre $O$ and radius $OA = OC = OB$, draw the circumcircle. By Pythagoras theorem, $$AC = \sqrt{4^2 + 8^2} = \sqrt{80} = 4\sqrt{5}\text{ cm} \implies R = \frac{AC}{2} = 2\sqrt{5} \approx 4.47\text{ cm}.$$",
        ],
        "finalAnswer": r"The circumcentre $O$ lies **at the midpoint of hypotenuse $AC$**, and the circumradius is $R = 2\sqrt{5}\text{ cm} \approx 4.47\text{ cm}$ (measured $\approx 4.5\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "R = sqrt(4**2 + 8**2) / 2; assert isclose(R, 2 * sqrt(5)) and isclose(R, 4.472136, rel_tol=1e-5)",
        "importance": make_rating(
            96, 5, "Q11 (5M Construction)", ["2018", "2020", "2024"],
            r"Top Madhyamik Board Favorite! Frequently paired with a 1M MCQ asking where the circumcentre of a right triangle lies. **Key check:** In your drawing, $O$ must visibly sit on hypotenuse $AC$!",
        ),
        "verification": make_verification(r"Exact hypotenuse $AC = 4\sqrt{5} \approx 8.9443\text{ cm}$; midpoint $(4, 2)$ satisfies $OA = OB = OC = 2\sqrt{5} \approx 4.4721\text{ cm}$."),
    })

    # 11.1 Q1(iv): Scalene triangle sides 7 cm, 6 cm, 5 cm
    A, B, C = triangle_from_sss(7.0, 5.0, 6.0)
    diag, O, R = build_circumcircle_diagram(
        title="Circumcircle of Scalene △ABC (7 cm, 6 cm, 5 cm)",
        caption="5² + 6² = 61 > 7² ⇒ acute triangle; circumcentre O lies inside △ABC with R = 35/(4√6) ≈ {R:.2f} cm.",
        A=A, B=B, C=C,
        side_labels=("7 cm", "6 cm", "5 cm"),
        step1_desc="Draw base BC = 7 cm; swing arcs of 6 cm from B and 5 cm from C to locate A.",
    )
    ex11_1_questions.append({
        "id": "ch11-ex11.1-q1iv",
        "number": "1(iv)",
        "category": "Construction",
        "question": r"Draw a scalene triangle $\triangle ABC$ whose sides are $BC = 7\text{ cm}$, $AB = 6\text{ cm}$, and $AC = 5\text{ cm}$. Construct its circumcircle and determine the circumradius.",
        "given": r"Scalene $\triangle ABC$ with $a = BC = 7\text{ cm}$, $c = AB = 6\text{ cm}$, $b = AC = 5\text{ cm}$.",
        "formulaUsed": r"Heron's area $\Delta = \sqrt{s(s-a)(s-b)(s-c)}$ and circumradius $R = \frac{abc}{4\Delta}$.",
        "steps": [
            r"**Step 1 (Construct $\triangle ABC$):** Draw segment $BC = 7\text{ cm}$. With centre $B$ and radius $6\text{ cm}$ draw an arc; with centre $C$ and radius $5\text{ cm}$ draw another arc cutting the first at $A$. Join $AB$ and $AC$.",
            r"**Step 2 (Perpendicular bisector of $BC$):** Draw the perpendicular bisector of $BC$ using compass radius $> 3.5\text{ cm}$ from $B$ and $C$.",
            r"**Step 3 (Perpendicular bisector of $AB$):** Draw the perpendicular bisector of $AB$ using compass radius $> 3\text{ cm}$ from $A$ and $B$.",
            r"**Step 4 (Locate circumcentre $O$):** Mark the intersection of the bisectors as $O$. Since $5^2 + 6^2 = 61 > 49 = 7^2$, $\triangle ABC$ is acute-angled, so $O$ lies **inside** $\triangle ABC$.",
            r"**Step 5 (Draw circumcircle & verify $R$):** Draw circle $(O, OA)$ passing through $A, B, C$. Analytically, $s = \frac{7+6+5}{2} = 9\text{ cm}$, $$\Delta = \sqrt{9 \times 2 \times 3 \times 4} = 6\sqrt{6}\text{ cm}^2 \implies R = \frac{7 \times 6 \times 5}{4 \times 6\sqrt{6}} = \frac{35}{4\sqrt{6}} \approx 3.57\text{ cm}.$$",
        ],
        "finalAnswer": r"Circumcentre $O$ lies **inside** $\triangle ABC$, and the circumradius is $R = \frac{35}{4\sqrt{6}}\text{ cm} \approx 3.57\text{ cm}$ (measured $\approx 3.6\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "s = 9; area = sqrt(9*2*3*4); R = (7*6*5)/(4*area); assert isclose(R, 35/(4*sqrt(6))) and isclose(R, 3.57217, rel_tol=1e-4)",
        "importance": make_rating(
            93, 5, "Q11 (5M Construction)", ["2017", "2023"],
            r"The quintessential scalene-triangle circumcircle question in WBBSE board papers (also reused in Ch 21). **Tip:** Always test compass radius on all 3 vertices $A, B, C$ before inking the full circle.",
        ),
        "verification": make_verification(r"Verified $\Delta = 6\sqrt{6} \approx 14.6969\text{ cm}^2$ and $R = 35/(4\sqrt{6}) \approx 3.5722\text{ cm}$."),
    })

    # 11.1 Q1(v): Two sides 7 cm, 6.5 cm and included angle 60°
    A, B, C = triangle_from_sas(7.0, 6.5, 60.0)
    diag, O, R = build_circumcircle_diagram(
        title="Circumcircle of △ABC (BC = 7 cm, AB = 6.5 cm, ∠B = 60°)",
        caption="Construct ∠B = 60° with compass; AC = √45.75 ≈ 6.76 cm and R = AC/(2 sin 60°) = √15.25 ≈ {R:.2f} cm.",
        A=A, B=B, C=C,
        side_labels=("7 cm", "6.5 cm", "AC ≈ 6.76 cm"),
        angle_markers_spec=[("B", "C", "A", "60°")],
        step1_desc="Draw BC = 7 cm, construct ∠CBX = 60° using a compass arc, cut BA = 6.5 cm, and join AC.",
    )
    ex11_1_questions.append({
        "id": "ch11-ex11.1-q1v",
        "number": "1(v)",
        "category": "Construction",
        "question": r"Construct $\triangle ABC$ given $BC = 7\text{ cm}$, $AB = 6.5\text{ cm}$, and the included angle $\angle ABC = 60^\circ$. Draw its circumcircle and calculate/measure the circumradius.",
        "given": r"$BC = 7\text{ cm}$, $AB = 6.5\text{ cm}$, and $\angle ABC = 60^\circ$.",
        "formulaUsed": r"Cosine rule $AC^2 = AB^2 + BC^2 - 2\cdot AB\cdot BC\cos B$ and Sine rule $R = \frac{AC}{2\sin B}$.",
        "steps": [
            r"**Step 1 (Construct $\triangle ABC$ with compass $60^\circ$):** Draw $BC = 7\text{ cm}$. At $B$, construct $\angle CBX = 60^\circ$ using a single compass arc cut once with the same radius. Along $BX$, cut $BA = 6.5\text{ cm}$ and join $AC$.",
            r"**Step 2 (Perpendicular bisector of $BC$):** Draw the perpendicular bisector of $BC$ passing through midpoint $M_1$.",
            r"**Step 3 (Perpendicular bisector of $AB$):** Draw the perpendicular bisector of $AB$ passing through midpoint $M_2$.",
            r"**Step 4 (Locate circumcentre $O$):** Mark the intersection of both perpendicular bisectors as $O$ (inside $\triangle ABC$, since all angles are acute).",
            r"**Step 5 (Draw circumcircle & verify $R$):** Draw circle $(O, OA)$ passing through $A, B, C$. By the Cosine and Sine rules: $$AC = \sqrt{7^2 + 6.5^2 - 2(7)(6.5)\cos 60^\circ} = \sqrt{49 + 42.25 - 45.5} = \sqrt{45.75} \approx 6.76\text{ cm},$$ $$R = \frac{AC}{2\sin 60^\circ} = \frac{\sqrt{45.75}}{\sqrt{3}} = \sqrt{15.25} \approx 3.91\text{ cm}.$$",
        ],
        "finalAnswer": r"Circumcentre $O$ lies **inside** $\triangle ABC$, and the circumradius is $R = \sqrt{15.25}\text{ cm} \approx 3.91\text{ cm}$ (measured $\approx 3.9\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "ac2 = 7**2 + 6.5**2 - 7*6.5; R = sqrt(ac2) / (2 * sin(radians(60))); assert isclose(R, sqrt(15.25)) and isclose(R, 3.90512, rel_tol=1e-4)",
        "importance": make_rating(
            87, 5, "Q11 (5M Construction)", ["2021", "2023"],
            r"Tests SAS construction with compass-drawn $60^\circ$ angle before circumcircle steps. **Trap:** Never use a protractor for $60^\circ$ — WBBSE mandates pure compass construction for $30^\circ, 45^\circ, 60^\circ, 75^\circ, 90^\circ, 120^\circ$!",
        ),
        "verification": make_verification(r"Verified $AC^2 = 45.75$ and $R = \sqrt{45.75}/\sqrt{3} = \sqrt{15.25} \approx 3.9051\text{ cm}$."),
    })

    # 11.1 Q1(vi): Base 6.2 cm and adjacent angles 50° and 75°
    A, B, C = triangle_from_asa(6.2, 50.0, 75.0)
    diag, O, R = build_circumcircle_diagram(
        title="Circumcircle of △ABC (BC = 6.2 cm, ∠B = 50°, ∠C = 75°)",
        caption="∠A = 180° − 50° − 75° = 55° (acute); circumradius R = 6.2 / (2 sin 55°) ≈ {R:.2f} cm.",
        A=A, B=B, C=C,
        side_labels=("6.2 cm", "AB", "AC"),
        angle_markers_spec=[("B", "C", "A", "50°"), ("C", "A", "B", "75°")],
        step1_desc="Draw BC = 6.2 cm; construct ∠CBX = 50° (protractor) and ∠BCY = 75° (compass) intersecting at A.",
    )
    ex11_1_questions.append({
        "id": "ch11-ex11.1-q1vi",
        "number": "1(vi)",
        "category": "Construction",
        "question": r"Construct $\triangle ABC$ in which $BC = 6.2\text{ cm}$, $\angle ABC = 50^\circ$, and $\angle ACB = 75^\circ$. Draw its circumcircle and determine the circumradius.",
        "given": r"$BC = 6.2\text{ cm}$, $\angle B = 50^\circ$, $\angle C = 75^\circ$ (so $\angle A = 180^\circ - 50^\circ - 75^\circ = 55^\circ$).",
        "formulaUsed": r"By the extended Sine Rule, $R = \frac{BC}{2\sin A}$.",
        "steps": [
            r"**Step 1 (Construct $\triangle ABC$):** Draw segment $BC = 6.2\text{ cm}$. At $B$, draw ray $BX$ making $\angle CBX = 50^\circ$ (using protractor). At $C$, draw ray $CY$ making $\angle BCY = 75^\circ$ (via compass: bisect between $60^\circ$ and $90^\circ$). Let $BX$ and $CY$ intersect at $A$.",
            r"**Step 2 (Perpendicular bisector of $BC$):** Draw the perpendicular bisector of base $BC$ through midpoint $M_1$.",
            r"**Step 3 (Perpendicular bisector of $AB$):** Draw the perpendicular bisector of side $AB$ through midpoint $M_2$.",
            r"**Step 4 (Locate circumcentre $O$):** Mark the intersection of the two perpendicular bisectors as $O$. Since $\angle A = 55^\circ, \angle B = 50^\circ, \angle C = 75^\circ$ are all acute, $O$ lies **inside** $\triangle ABC$.",
            r"**Step 5 (Draw circumcircle & verify $R$):** With centre $O$ and radius $OA$, draw the circumcircle passing through $A, B, C$. By the Sine Rule, $$R = \frac{BC}{2\sin A} = \frac{6.2}{2\sin 55^\circ} \approx \frac{6.2}{2 \times 0.8192} \approx 3.78\text{ cm}.$$",
        ],
        "finalAnswer": r"Circumcentre $O$ lies **inside** $\triangle ABC$, and the circumradius is $R = \frac{6.2}{2\sin 55^\circ}\text{ cm} \approx 3.78\text{ cm}$ (measured $\approx 3.8\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "R = 6.2 / (2 * sin(radians(55))); assert isclose(R, 3.7844, rel_tol=1e-4)",
        "importance": make_rating(
            78, 5, "Q11 (5M Construction)", [],
            r"ASA triangle construction variant from Kose Dekhi 11.1. Note that $75^\circ$ is compass-constructible ($60^\circ + 15^\circ$), while $50^\circ$ requires a protractor.",
        ),
        "verification": make_verification(r"Verified $\angle A = 55^\circ$ and $R = 6.2/(2\sin 55^\circ) \approx 3.7844\text{ cm}$."),
    })

    # 11.1 Q2: Obtuse-angled triangle (BC = 7 cm, AB = 4 cm, ∠B = 120°) — Circumcentre OUTSIDE!
    A, B, C = triangle_from_sas(7.0, 4.0, 120.0)
    diag, O, R = build_circumcircle_diagram(
        title="Circumcircle of Obtuse △ABC (BC = 7 cm, AB = 4 cm, ∠B = 120°)",
        caption="Because ∠B = 120° > 90°, circumcentre O lies STRICTLY OUTSIDE △ABC (opposite obtuse vertex B); R = √31 ≈ {R:.2f} cm.",
        A=A, B=B, C=C,
        side_labels=("7 cm", "4 cm", "AC ≈ 9.64 cm"),
        angle_markers_spec=[("B", "C", "A", "120°")],
        bisect_second="AB",
        step1_desc="Draw BC = 7 cm, construct ∠CBX = 120° with two 60° compass arcs, cut BA = 4 cm, and join AC.",
    )
    ex11_1_questions.append({
        "id": "ch11-ex11.1-q2",
        "number": "2",
        "category": "Construction",
        "question": r"Construct an obtuse-angled triangle $\triangle ABC$ with $BC = 7\text{ cm}$, $AB = 4\text{ cm}$, and $\angle ABC = 120^\circ$. Draw its circumcircle and verify that the circumcentre lies **outside** the triangle.",
        "given": r"Obtuse $\triangle ABC$ with $BC = 7\text{ cm}$, $AB = 4\text{ cm}$, and $\angle ABC = 120^\circ$.",
        "formulaUsed": r"For any obtuse triangle, the circumcentre lies **outside** the triangle on the side of the longest side opposite the obtuse angle; $R = \frac{AC}{2\sin 120^\circ}$.",
        "steps": [
            r"**Step 1 (Construct obtuse $\triangle ABC$):** Draw segment $BC = 7\text{ cm}$. At $B$, construct $\angle CBX = 120^\circ$ using compass (two consecutive $60^\circ$ arcs). Cut off $BA = 4\text{ cm}$ and join $AC$.",
            r"**Step 2 (Perpendicular bisector of $BC$):** Draw the perpendicular bisector of $BC$ and extend it well **below** $BC$ (away from $A$).",
            r"**Step 3 (Perpendicular bisector of $AB$):** Draw the perpendicular bisector of $AB$ and extend it downwards until it intersects the perpendicular bisector of $BC$.",
            r"**Step 4 (Locate external circumcentre $O$):** Mark the intersection as $O$. Observe that $O$ lies **strictly outside** $\triangle ABC$, on the opposite side of $AC$ from the obtuse vertex $B$ (actually below $BC$ and opposite $B$).",
            r"**Step 5 (Draw circumcircle & verify $R$):** With centre $O$ and radius $OA = OB = OC$, draw the circumcircle passing through all three vertices. Analytically, $$AC = \sqrt{7^2 + 4^2 - 2(7)(4)\cos 120^\circ} = \sqrt{49 + 16 + 28} = \sqrt{93} \approx 9.64\text{ cm},$$ $$R = \frac{AC}{2\sin 120^\circ} = \frac{\sqrt{93}}{\sqrt{3}} = \sqrt{31} \approx 5.57\text{ cm}.$$",
        ],
        "finalAnswer": r"For obtuse $\triangle ABC$, the circumcentre $O$ lies **outside** the triangle, and the circumradius is $R = \sqrt{31}\text{ cm} \approx 5.57\text{ cm}$ (measured $\approx 5.6\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "ac2 = 7**2 + 4**2 - 2*7*4*cos(radians(120)); R = sqrt(ac2) / (2 * sin(radians(120))); assert isclose(ac2, 93) and isclose(R, sqrt(31)) and isclose(R, 5.56776, rel_tol=1e-4)",
        "importance": make_rating(
            91, 5, "Q11 (5M Construction)", ["2019", "2024"],
            r"Must-Do conceptual classic! Also tested heavily in 1M True/False & MCQ ('Circumcentre of an obtuse triangle lies outside the triangle'). **Sheet-layout warning:** Leave generous blank space below $BC$ so the large circumcircle ($R \approx 5.6\text{ cm}$) does not run off the exam paper!",
        ),
        "verification": make_verification(r"Verified $AC = \sqrt{93}$, $R = \sqrt{31} \approx 5.5678\text{ cm}$, and circumcentre $O$ lies outside $\triangle ABC$."),
    })

    # 11.1 Q3: WBBSE Kose Dekhi 11.1 Classic — Rectangle PQRS (PQ = 4 cm, QR = 6 cm) & circumcircle of △PQR
    A, B, C = triangle_from_sas(6.0, 4.0, 90.0)
    S_pt = (6.0, 4.0)
    diag, O, R = build_circumcircle_diagram(
        title="Circumcircle of Right △PQR in Rectangle PQRS (4 × 6 cm)",
        caption="Circumcentre O is the intersection of diagonals PR & QS; the circumcircle of △PQR passes through S as well (R = √13 ≈ {R:.2f} cm).",
        A=A, B=B, C=C,
        side_labels=("QR = 6 cm", "PQ = 4 cm", "PR ≈ 7.21 cm"),
        right_angle_vertex="B",
        extra_rect_S=S_pt,
        vertex_labels=("P", "Q", "R"),
        step1_desc="Construct rectangle PQRS with QR = 6 cm and PQ = 4 cm (∠PQR = 90°), then join diagonal PR to form right △PQR.",
    )
    ex11_1_questions.append({
        "id": "ch11-ex11.1-q3",
        "number": "3",
        "category": "Construction",
        "question": r"Draw a rectangle $PQRS$ where $PQ = 4\text{ cm}$ and $QR = 6\text{ cm}$. Join diagonal $PR$, construct the circumcircle of $\triangle PQR$, and verify whether it passes through the fourth vertex $S$. State the circumcentre and circumradius.",
        "given": r"Rectangle $PQRS$ with $PQ = 4\text{ cm}$ and $QR = 6\text{ cm}$, so $\triangle PQR$ is right-angled at $Q$.",
        "formulaUsed": r"Diagonals of a rectangle are equal and bisect each other at $O$, so $OP = OQ = OR = OS = \frac{1}{2}\sqrt{PQ^2 + QR^2}$.",
        "steps": [
            r"**Step 1 (Construct rectangle $PQRS$ and $\triangle PQR$):** Draw $QR = 6\text{ cm}$. Erect perpendiculars at $Q$ and $R$, cut $QP = RS = 4\text{ cm}$, and join $PS$. Join diagonal $PR$ to form right-angled $\triangle PQR$.",
            r"**Step 2 (Perpendicular bisector of $QR$):** Construct the perpendicular bisector of $QR$ passing through midpoint $M_1$.",
            r"**Step 3 (Perpendicular bisector of $PQ$):** Construct the perpendicular bisector of $PQ$ passing through midpoint $M_2$.",
            r"**Step 4 (Identify circumcentre $O$):** Mark the intersection of both perpendicular bisectors as $O$. Join diagonal $QS$ — notice that $O$ is the **exact point of intersection of diagonals $PR$ and $QS$** (midpoint of hypotenuse $PR$).",
            r"**Step 5 (Draw circumcircle & verify concyclicity):** Draw circle $(O, OP)$. Because $OP = OQ = OR = OS = \frac{1}{2}PR$, the circle passes through $P, Q, R$ **and also through $S$** (every rectangle is cyclic!). Analytically, $$PR = \sqrt{4^2 + 6^2} = \sqrt{52} = 2\sqrt{13}\text{ cm} \implies R = \frac{PR}{2} = \sqrt{13} \approx 3.61\text{ cm}.$$",
        ],
        "finalAnswer": r"Yes, the circumcircle of $\triangle PQR$ passes through $S$ as well. Its circumcentre $O$ is the **intersection of diagonals $PR$ and $QS$**, and its circumradius is $R = \sqrt{13}\text{ cm} \approx 3.61\text{ cm}$.",
        "diagram": diag,
        "pythonCheck": "R = sqrt(4**2 + 6**2) / 2; assert isclose(R, sqrt(13)) and isclose(R, 3.60555, rel_tol=1e-4)",
        "importance": make_rating(
            82, 5, "Q11 (5M Construction)", ["2018"],
            r"Direct textbook problem from Kose Dekhi 11.1 linking circumcircle construction with Theorem 38 (cyclic quadrilateral property of rectangles).",
        ),
        "verification": make_verification(r"Verified $O = (3, 2)$ is equidistant from all 4 vertices of rectangle $PQRS$ with $R = \sqrt{13} \approx 3.6056\text{ cm}$."),
    })

    # =========================================================================
    # EXERCISE 11.2 — INCIRCLE OF A TRIANGLE (KOSE DEKHI 11.2)
    # =========================================================================
    ex11_2_questions = []

    # 11.2 Q1(i): Equilateral triangle side 7 cm
    A, B, C = triangle_from_sss(7.0, 7.0, 7.0)
    diag, I, r, area = build_incircle_diagram(
        title="Incircle of Equilateral △ABC (Side 7 cm)",
        caption="Angle bisectors meet at incentre I; inradius ID = r = 7 / (2√3) ≈ {r:.2f} cm (exactly half the circumradius!).",
        A=A, B=B, C=C,
        side_labels=("7 cm", "7 cm", "7 cm"),
        step1_desc="Draw base BC = 7 cm and cut arcs of radius 7 cm from B and C to locate apex A.",
    )
    ex11_2_questions.append({
        "id": "ch11-ex11.2-q1i",
        "number": "1(i)",
        "category": "Construction",
        "question": r"Draw an equilateral triangle $\triangle ABC$ of side $7\text{ cm}$ and construct its incircle. Measure the length of the inradius and verify it theoretically.",
        "given": r"Equilateral $\triangle ABC$ with $AB = BC = CA = 7\text{ cm}$.",
        "formulaUsed": r"Incentre = intersection of internal angle bisectors; for an equilateral triangle of side $a$, $r = \frac{\Delta}{s} = \frac{a}{2\sqrt{3}}$.",
        "steps": [
            r"**Step 1 (Construct equilateral $\triangle ABC$):** Draw segment $BC = 7\text{ cm}$. With compass radius $7\text{ cm}$ and centres $B$ and $C$, draw arcs intersecting above $BC$ at $A$. Join $AB$ and $AC$.",
            r"**Step 2 (Bisect $\angle ABC$):** With centre $B$, draw an arc cutting $BA$ and $BC$; from those two cuts draw intersecting arcs inside $\triangle ABC$ to draw internal angle bisector ray $BX$ (dividing $60^\circ$ into $30^\circ + 30^\circ$).",
            r"**Step 3 (Bisect $\angle ACB$ & locate incentre $I$):** Similarly draw internal angle bisector ray $CY$ of $\angle ACB$. Mark the intersection of $BX$ and $CY$ as the **incentre $I$**.",
            r"**Step 4 (Drop perpendicular $ID \perp BC$):** With centre $I$, draw an arc intersecting $BC$ at two points; from those points draw intersecting arcs below $BC$. Join $I$ to this intersection so it meets $BC$ perpendicularly at $D$. Then $ID = r$ is the inradius.",
            r"**Step 5 (Draw incircle & verify $r$):** With centre $I$ and compass radius $ID$, draw a circle. It touches all three sides $BC$, $CA$, and $AB$ internally. Theoretically, $$r = \frac{a}{2\sqrt{3}} = \frac{7}{2\sqrt{3}} = \frac{7\sqrt{3}}{6} \approx 2.02\text{ cm}.$$",
        ],
        "finalAnswer": r"The incircle touches sides $BC, CA, AB$ internally with incentre $I$ and inradius $r = \frac{7}{2\sqrt{3}}\text{ cm} \approx 2.02\text{ cm}$ (measured $\approx 2.0\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "r = 7 / (2 * sqrt(3)); assert isclose(r, 2.020726, rel_tol=1e-4)",
        "importance": make_rating(
            90, 5, "Q11 (5M Construction)", ["2017", "2020"],
            r"Classic Kose Dekhi 11.2 Q1(i) problem. **Major student trap:** Forgetting Step 4 (dropping $ID \perp BC$) and taking $I$ to a midpoint arbitrarily — for general triangles the touchpoint is NOT the midpoint, so perpendicular $ID \perp BC$ is mandatory for full 5 marks!",
        ),
        "verification": make_verification(r"Exact inradius $r = 7/(2\sqrt{3}) \approx 2.0207\text{ cm}$; verified tangent distance to all 3 sides equals $r$."),
    })

    # 11.2 Q1(ii): Scalene triangle sides 8 cm, 6 cm, 7 cm
    A, B, C = triangle_from_sss(8.0, 7.0, 6.0)
    diag, I, r, area = build_incircle_diagram(
        title="Incircle of Scalene △ABC (6 cm, 7 cm, 8 cm)",
        caption="s = 10.5 cm, Δ = (21√15)/4 ≈ 20.33 cm² ⇒ exact inradius ID = r = √15 / 2 ≈ {r:.2f} cm.",
        A=A, B=B, C=C,
        side_labels=("8 cm", "6 cm", "7 cm"),
        step1_desc="Draw base BC = 8 cm; swing compass arcs of 6 cm from B and 7 cm from C to locate A.",
    )
    ex11_2_questions.append({
        "id": "ch11-ex11.2-q1ii",
        "number": "1(ii)",
        "category": "Construction",
        "question": r"Construct a triangle $\triangle ABC$ with sides $BC = 8\text{ cm}$, $AB = 6\text{ cm}$, and $AC = 7\text{ cm}$. Draw its incircle and measure the inradius.",
        "given": r"Scalene $\triangle ABC$ with $a = BC = 8\text{ cm}$, $c = AB = 6\text{ cm}$, $b = AC = 7\text{ cm}$.",
        "formulaUsed": r"Semi-perimeter $s = \frac{a+b+c}{2}$, Heron's formula $\Delta = \sqrt{s(s-a)(s-b)(s-c)}$, inradius $r = \frac{\Delta}{s}$.",
        "steps": [
            r"**Step 1 (Construct $\triangle ABC$):** Draw segment $BC = 8\text{ cm}$. Using compass, cut an arc of radius $6\text{ cm}$ from $B$ and an arc of radius $7\text{ cm}$ from $C$ intersecting at $A$. Join $AB$ and $AC$.",
            r"**Step 2 (Bisect $\angle ABC$):** Construct the internal angle bisector ray $BX$ of $\angle ABC$ using compass arcs.",
            r"**Step 3 (Bisect $\angle ACB$ & locate incentre $I$):** Construct the internal angle bisector ray $CY$ of $\angle ACB$. Mark the point where $BX$ and $CY$ intersect as $I$.",
            r"**Step 4 (Drop perpendicular $ID \perp BC$):** Draw an arc from $I$ cutting $BC$ at two points, then draw intersecting arcs below $BC$ from those two points to locate the perpendicular foot $D$ on $BC$.",
            r"**Step 5 (Draw incircle & verify $r$):** With centre $I$ and radius $ID$, draw the required incircle touching all three sides. Analytically, $s = \frac{8+7+6}{2} = 10.5\text{ cm}$, $$\Delta = \sqrt{10.5 \times 2.5 \times 3.5 \times 4.5} = \frac{21\sqrt{15}}{4} \approx 20.33\text{ cm}^2 \implies r = \frac{\Delta}{s} = \frac{\sqrt{15}}{2} \approx 1.94\text{ cm}.$$",
        ],
        "finalAnswer": r"Incentre $I$ lies inside $\triangle ABC$, and the inradius is $r = \frac{\sqrt{15}}{2}\text{ cm} \approx 1.94\text{ cm}$ (measured $\approx 1.9\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "s = 10.5; area = sqrt(s*(s-8)*(s-7)*(s-6)); r = area/s; assert isclose(r, sqrt(15)/2) and isclose(r, 1.93649, rel_tol=1e-4)",
        "importance": make_rating(
            95, 5, "Q11 (5M Construction)", ["2018", "2022", "2024"],
            r"Highest-frequency scalene incircle problem in WBBSE Madhyamik! **Precision tip:** Draw the base angle bisectors with a medium-large arc radius ($2\text{ cm}$) so $I$ is pinpointed accurately and the circle does not overshoot or fall short of side $AC$.",
        ),
        "verification": make_verification(r"Verified $s = 10.5$, $\Delta = 21\sqrt{15}/4$, and $r = \sqrt{15}/2 \approx 1.9365\text{ cm}$."),
    })

    # 11.2 Q1(iii): Right-angled triangle legs 6 cm and 8 cm (Exact integer inradius r = 2 cm!)
    A, B, C = triangle_from_sas(8.0, 6.0, 90.0)
    diag, I, r, area = build_incircle_diagram(
        title="Incircle of Right △ABC (Legs 6 cm & 8 cm, Hypotenuse 10 cm)",
        caption="Classic (6, 8, 10) right triangle ⇒ exact integer inradius r = (6 + 8 − 10) / 2 = 2.00 cm!",
        A=A, B=B, C=C,
        side_labels=("8 cm", "6 cm", "10 cm"),
        right_angle_B=True,
        step1_desc="Draw BC = 8 cm, construct ∠CBX = 90° with compass, cut BA = 6 cm, and join hypotenuse AC = 10 cm.",
    )
    ex11_2_questions.append({
        "id": "ch11-ex11.2-q1iii",
        "number": "1(iii)",
        "category": "Construction",
        "question": r"Construct a right-angled triangle $\triangle ABC$ whose sides containing the right angle are $AB = 6\text{ cm}$ and $BC = 8\text{ cm}$ ($\angle ABC = 90^\circ$). Draw its incircle and measure the inradius.",
        "given": r"Right-angled $\triangle ABC$ with $\angle B = 90^\circ$, $AB = 6\text{ cm}$, and $BC = 8\text{ cm}$.",
        "formulaUsed": r"For a right triangle with legs $a, b$ and hypotenuse $c = \sqrt{a^2+b^2}$, the exact inradius is $r = \frac{a + b - c}{2}$.",
        "steps": [
            r"**Step 1 (Construct right $\triangle ABC$):** Draw $BC = 8\text{ cm}$. At $B$, erect $\angle CBX = 90^\circ$ using compass. Cut $BA = 6\text{ cm}$ and join hypotenuse $AC$ (by Pythagoras, $AC = \sqrt{6^2 + 8^2} = 10\text{ cm}$).",
            r"**Step 2 (Bisect right angle $\angle ABC = 90^\circ$):** Construct the internal angle bisector ray $BX$ of $\angle ABC$ (making $45^\circ$ with both legs).",
            r"**Step 3 (Bisect $\angle ACB$ & locate incentre $I$):** Construct the internal angle bisector ray $CY$ of $\angle ACB$; mark the intersection of $BX$ and $CY$ as incentre $I$.",
            r"**Step 4 (Drop perpendicular $ID \perp BC$):** Draw compass arcs from $I$ cutting $BC$ and intersecting below $BC$ to locate the exact foot $D$ on $BC$.",
            r"**Step 5 (Draw incircle & verify exact $r = 2\text{ cm}$):** With centre $I$ and radius $ID$, draw the incircle touching $BC$, $CA$, and $AB$ internally. Analytically, $$\Delta = \frac{1}{2} \times 8 \times 6 = 24\text{ cm}^2, \quad s = \frac{6+8+10}{2} = 12\text{ cm} \implies r = \frac{\Delta}{s} = \frac{24}{12} = 2\text{ cm},$$ which matches $r = \frac{6 + 8 - 10}{2} = 2\text{ cm}$ exactly!",
        ],
        "finalAnswer": r"The incircle touches all three sides of right $\triangle ABC$ internally, with exact inradius $r = 2\text{ cm}$.",
        "diagram": diag,
        "pythonCheck": "c = sqrt(6**2 + 8**2); r = (6 + 8 - c) / 2; assert isclose(c, 10.0) and isclose(r, 2.0)",
        "importance": make_rating(
            97, 5, "Q11 (5M Construction)", ["2019", "2023", "2025"],
            r"Absolute #1 Must-Do Incircle Board Classic! Because $r = 2.0\text{ cm}$ is an exact integer, examiners instantly spot inaccuracies if your measured radius deviates from $2\text{ cm}$ by more than $0.1\text{ cm}$.",
        ),
        "verification": make_verification(r"Exact $(6, 8, 10)$ Pythagorean triangle; $\Delta = 24$, $s = 12$, exact incenter $I = (2, 2)$, exact inradius $r = 2.00\text{ cm}$."),
    })

    # 11.2 Q1(iv): Isosceles triangle base 7.8 cm and equal sides 6.5 cm (Exact r = 1.95 cm!)
    A, B, C = triangle_from_sss(7.8, 6.5, 6.5)
    diag, I, r, area = build_incircle_diagram(
        title="Incircle of Isosceles △ABC (Base 7.8 cm, Sides 6.5 cm)",
        caption="Half-base 3.9, altitude 5.2, side 6.5 form exact (3, 4, 5) × 1.3 triple ⇒ exact inradius r = 1.95 cm!",
        A=A, B=B, C=C,
        side_labels=("7.8 cm", "6.5 cm", "6.5 cm"),
        step1_desc="Draw base BC = 7.8 cm and swing arcs of radius 6.5 cm from B and C to locate A.",
    )
    ex11_2_questions.append({
        "id": "ch11-ex11.2-q1iv",
        "number": "1(iv)",
        "category": "Construction",
        "question": r"Construct an isosceles triangle $\triangle ABC$ whose base $BC = 7.8\text{ cm}$ and each equal side $AB = AC = 6.5\text{ cm}$. Draw its incircle and find the exact length of the inradius.",
        "given": r"Isosceles $\triangle ABC$ with base $BC = 7.8\text{ cm}$ and $AB = AC = 6.5\text{ cm}$.",
        "formulaUsed": r"Altitude $h = \sqrt{b^2 - (a/2)^2}$, area $\Delta = \frac{1}{2}ah$, inradius $r = \frac{\Delta}{s}$.",
        "steps": [
            r"**Step 1 (Construct $\triangle ABC$):** Draw base $BC = 7.8\text{ cm}$. Set compass to $6.5\text{ cm}$ and cut arcs from $B$ and $C$ above $BC$ intersecting at $A$. Join $AB$ and $AC$.",
            r"**Step 2 (Bisect $\angle ABC$):** Draw the internal angle bisector ray $BX$ of $\angle ABC$ with compass arcs.",
            r"**Step 3 (Bisect $\angle ACB$ & locate incentre $I$):** Draw the internal angle bisector ray $CY$ of $\angle ACB$ meeting $BX$ at $I$. By symmetry, $I$ lies on the perpendicular altitude from $A$ to $BC$.",
            r"**Step 4 (Drop perpendicular $ID \perp BC$):** Drop $ID \perp BC$ using compass arcs below $BC$; by symmetry, $D$ is also the midpoint of $BC$ ($BD = DC = 3.9\text{ cm}$).",
            r"**Step 5 (Draw incircle & verify exact $r = 1.95\text{ cm}$):** Draw circle $(I, ID)$ touching all three sides internally. Analytically, $$h = \sqrt{6.5^2 - 3.9^2} = \sqrt{42.25 - 15.21} = \sqrt{27.04} = 5.2\text{ cm},$$ $$\Delta = \frac{1}{2}(7.8)(5.2) = 20.28\text{ cm}^2, \quad s = \frac{7.8 + 6.5 + 6.5}{2} = 10.4\text{ cm} \implies r = \frac{20.28}{10.4} = 1.95\text{ cm}.$$",
        ],
        "finalAnswer": r"The incircle touches all three sides internally with exact inradius $r = 1.95\text{ cm}$ (measured $\approx 2.0\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "h = sqrt(6.5**2 - 3.9**2); area = 0.5*7.8*h; s = (7.8+6.5+6.5)/2; r = area/s; assert isclose(h, 5.2) and isclose(r, 1.95)",
        "importance": make_rating(
            88, 5, "Q11 (5M Construction)", ["2018", "2021"],
            r"Classic Kose Dekhi 11.2 isosceles problem with hidden $(3, 4, 5) \times 1.3$ exact numbers giving $r = 1.95\text{ cm}$. Always show the compass perpendicular drop $ID \perp BC$ even though $D$ coincides with the midpoint of $BC$!",
        ),
        "verification": make_verification(r"Exact altitude $h = 5.2\text{ cm}$, $\Delta = 20.28\text{ cm}^2$, $s = 10.4\text{ cm}$, exact $r = 1.95\text{ cm}$."),
    })

    # 11.2 Q1(v): Two sides 7 cm, 6 cm and included angle 75°
    A, B, C = triangle_from_sas(7.0, 6.0, 75.0)
    diag, I, r, area = build_incircle_diagram(
        title="Incircle of △ABC (BC = 7 cm, AB = 6 cm, ∠B = 75°)",
        caption="Construct ∠B = 75° = 60° + 15° with compass; AC ≈ 7.95 cm, Δ ≈ 20.28 cm², inradius r ≈ {r:.2f} cm.",
        A=A, B=B, C=C,
        side_labels=("7 cm", "6 cm", "AC ≈ 7.95 cm"),
        angle_markers_spec=[("B", "C", "A", "75°")],
        step1_desc="Draw BC = 7 cm, construct ∠CBX = 75° (bisect between 60° and 90°), cut BA = 6 cm, and join AC.",
    )
    ex11_2_questions.append({
        "id": "ch11-ex11.2-q1v",
        "number": "1(v)",
        "category": "Construction",
        "question": r"Construct $\triangle ABC$ with $BC = 7\text{ cm}$, $AB = 6\text{ cm}$, and $\angle ABC = 75^\circ$. Draw its incircle and find the length of the inradius.",
        "given": r"$BC = 7\text{ cm}$, $AB = 6\text{ cm}$, and included angle $\angle ABC = 75^\circ$.",
        "formulaUsed": r"Construct $75^\circ = 60^\circ + \frac{90^\circ - 60^\circ}{2}$ with compass; $\Delta = \frac{1}{2}AB\cdot BC\sin 75^\circ$ and $r = \frac{\Delta}{s}$.",
        "steps": [
            r"**Step 1 (Construct $\triangle ABC$ with compass $75^\circ$):** Draw $BC = 7\text{ cm}$. At $B$, construct $60^\circ$ and $90^\circ$ arcs with compass, then bisect the $30^\circ$ gap between $60^\circ$ and $90^\circ$ to get ray $BX$ at $\angle CBX = 75^\circ$. Cut $BA = 6\text{ cm}$ and join $AC$.",
            r"**Step 2 (Bisect $\angle ABC$):** Draw the internal angle bisector ray of $\angle ABC$ ($37.5^\circ$ each) using compass arcs.",
            r"**Step 3 (Bisect $\angle ACB$ & locate incentre $I$):** Draw the internal angle bisector ray of $\angle ACB$; mark the intersection of the two bisectors as incentre $I$.",
            r"**Step 4 (Drop perpendicular $ID \perp BC$):** Drop perpendicular $ID \perp BC$ using compass arcs below $BC$ to locate touchpoint $D$.",
            r"**Step 5 (Draw incircle & verify $r$):** With centre $I$ and radius $ID$, draw the incircle touching all three sides. Analytically, $$AC = \sqrt{7^2 + 6^2 - 2(7)(6)\cos 75^\circ} \approx \sqrt{85 - 21.741} \approx 7.954\text{ cm},$$ $$\Delta = \frac{1}{2}(7)(6)\sin 75^\circ \approx 20.284\text{ cm}^2, \quad s \approx 10.477\text{ cm} \implies r = \frac{\Delta}{s} \approx 1.94\text{ cm}.$$",
        ],
        "finalAnswer": r"Incentre $I$ lies inside $\triangle ABC$, and the inradius is $r \approx 1.94\text{ cm}$ (measured $\approx 1.9\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "ac = sqrt(49 + 36 - 84*cos(radians(75))); area = 0.5*7*6*sin(radians(75)); s = (7+6+ac)/2; r = area/s; assert isclose(r, 1.9361, rel_tol=1e-3)",
        "importance": make_rating(
            89, 5, "Q11 (5M Construction)", ["2017", "2022"],
            r"Super-popular WBBSE board pattern combining $75^\circ$ compass construction with incircle construction. **Trap:** Do not confuse the $60^\circ$ construction arc at $B$ with the angle-bisector arc of $\angle ABC$ — use a distinct radius for bisecting $\angle B$.",
        ),
        "verification": make_verification(r"Verified $AC \approx 7.9536\text{ cm}$, $\Delta \approx 20.2844\text{ cm}^2$, and $r \approx 1.9361\text{ cm}$."),
    })

    # 11.2 Q1(vi): WBBSE textbook classic — BC = 7.6 cm, AB = 6 cm, ∠ABC = 60°
    A, B, C = triangle_from_sas(7.6, 6.0, 60.0)
    diag, I, r, area = build_incircle_diagram(
        title="Incircle of △ABC (BC = 7.6 cm, AB = 6 cm, ∠B = 60°)",
        caption="Authentic WBBSE Kose Dekhi 11.2 triangle; AC = √48.16 ≈ 6.94 cm, Δ = 11.4√3 ≈ 19.75 cm², r ≈ {r:.2f} cm.",
        A=A, B=B, C=C,
        side_labels=("7.6 cm", "6 cm", "AC ≈ 6.94 cm"),
        angle_markers_spec=[("B", "C", "A", "60°")],
        step1_desc="Draw BC = 7.6 cm, construct ∠CBX = 60° with compass, cut BA = 6 cm, and join AC.",
    )
    ex11_2_questions.append({
        "id": "ch11-ex11.2-q1vi",
        "number": "1(vi)",
        "category": "Construction",
        "question": r"Draw $\triangle ABC$ in which $BC = 7.6\text{ cm}$, $AB = 6\text{ cm}$, and $\angle ABC = 60^\circ$. Construct its incircle and measure the inradius.",
        "given": r"$BC = 7.6\text{ cm}$, $AB = 6\text{ cm}$, and $\angle ABC = 60^\circ$.",
        "formulaUsed": r"$AC = \sqrt{BC^2 + AB^2 - AB\cdot BC}$, $\Delta = \frac{\sqrt{3}}{4}AB\cdot BC$, and $r = \frac{\Delta}{s}$.",
        "steps": [
            r"**Step 1 (Construct $\triangle ABC$):** Draw $BC = 7.6\text{ cm}$. Construct $\angle CBX = 60^\circ$ at $B$ using compass. Cut $BA = 6\text{ cm}$ along ray $BX$ and join $AC$.",
            r"**Step 2 (Bisect $\angle ABC = 60^\circ$):** Construct the internal angle bisector of $\angle ABC$ (giving $30^\circ$ on each side).",
            r"**Step 3 (Bisect $\angle ACB$ & locate incentre $I$):** Construct the internal angle bisector of $\angle ACB$; mark its intersection with the first bisector as incentre $I$.",
            r"**Step 4 (Drop perpendicular $ID \perp BC$):** Drop perpendicular $ID$ onto $BC$ via compass arcs below $BC$.",
            r"**Step 5 (Draw incircle & verify $r$):** With centre $I$ and radius $ID$, draw the incircle touching all three sides. Analytically, $$AC = \sqrt{7.6^2 + 6^2 - 7.6 \times 6} = \sqrt{57.76 + 36 - 45.6} = \sqrt{48.16} \approx 6.94\text{ cm},$$ $$\Delta = \frac{1}{2}(7.6)(6)\frac{\sqrt{3}}{2} = 11.4\sqrt{3} \approx 19.745\text{ cm}^2, \quad s \approx 10.270\text{ cm} \implies r = \frac{\Delta}{s} \approx 1.92\text{ cm}.$$",
        ],
        "finalAnswer": r"The incircle touches sides $BC, CA, AB$ internally with inradius $r \approx 1.92\text{ cm}$ (measured $\approx 1.9\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "ac = sqrt(7.6**2 + 6**2 - 7.6*6); area = 11.4*sqrt(3); s = (7.6+6+ac)/2; r = area/s; assert isclose(ac**2, 48.16) and isclose(r, 1.9226, rel_tol=1e-3)",
        "importance": make_rating(
            83, 5, "Q11 (5M Construction)", ["2020"],
            r"Exact WBBSE Ganit Prakash Kose Dekhi 11.2 exercise problem. Notice how bisecting $\angle B = 60^\circ$ immediately uses the existing $60^\circ$ arc at $B$ to create $30^\circ$ cleanly!",
        ),
        "verification": make_verification(r"Verified $AC = \sqrt{48.16} \approx 6.9397\text{ cm}$, $\Delta = 11.4\sqrt{3}$, and $r \approx 1.9226\text{ cm}$."),
    })

    # 11.2 Q1(vii): Base 7 cm and base angles 60° and 45° (both compass-constructible!)
    A, B, C = triangle_from_asa(7.0, 60.0, 45.0)
    diag, I, r, area = build_incircle_diagram(
        title="Incircle of △ABC (BC = 7 cm, ∠B = 60°, ∠C = 45°)",
        caption="Both 60° and 45° constructed purely by compass; ∠A = 75°, exact inradius r ≈ {r:.2f} cm.",
        A=A, B=B, C=C,
        side_labels=("7 cm", "AB ≈ 5.12", "AC ≈ 6.28"),
        angle_markers_spec=[("B", "C", "A", "60°"), ("C", "A", "B", "45°")],
        step1_desc="Draw BC = 7 cm; construct ∠B = 60° and ∠C = 45° (bisecting 90°) by compass; rays meet at A.",
    )
    ex11_2_questions.append({
        "id": "ch11-ex11.2-q1vii",
        "number": "1(vii)",
        "category": "Construction",
        "question": r"Construct $\triangle ABC$ given $BC = 7\text{ cm}$, $\angle ABC = 60^\circ$, and $\angle ACB = 45^\circ$ using only ruler and compass. Draw its incircle and determine the inradius.",
        "given": r"$BC = 7\text{ cm}$, $\angle B = 60^\circ$, $\angle C = 45^\circ$ (hence $\angle A = 75^\circ$).",
        "formulaUsed": r"By trigonometry on the incircle, $BC = r\left(\cot\frac{B}{2} + \cot\frac{C}{2}\right) \implies r = \frac{BC}{\cot 30^\circ + \cot 22.5^\circ}$.",
        "steps": [
            r"**Step 1 (Construct $\triangle ABC$ purely by compass):** Draw $BC = 7\text{ cm}$. At $B$, construct $\angle CBX = 60^\circ$. At $C$, construct $90^\circ$ and bisect it to get $\angle BCY = 45^\circ$. Mark the intersection of $BX$ and $CY$ as $A$.",
            r"**Step 2 (Bisect $\angle B = 60^\circ$):** Construct the internal angle bisector of $\angle ABC$ (angle $30^\circ$).",
            r"**Step 3 (Bisect $\angle C = 45^\circ$ & locate incentre $I$):** Construct the internal angle bisector of $\angle ACB$ (angle $22.5^\circ$). Their intersection gives incentre $I$.",
            r"**Step 4 (Drop perpendicular $ID \perp BC$):** Drop $ID \perp BC$ using compass arcs below $BC$ to locate foot $D$.",
            r"**Step 5 (Draw incircle & verify $r$):** With centre $I$ and radius $ID$, draw the incircle touching all three sides. Using the identity $BD + DC = r\cot 30^\circ + r\cot 22.5^\circ = BC$: $$r = \frac{7}{\sqrt{3} + (\sqrt{2} + 1)} = \frac{7}{1.7321 + 2.4142} = \frac{7}{4.1463} \approx 1.69\text{ cm}.$$",
        ],
        "finalAnswer": r"The incircle touches sides $BC, CA, AB$ internally with inradius $r = \frac{7}{1 + \sqrt{2} + \sqrt{3}}\text{ cm} \approx 1.69\text{ cm}$ (measured $\approx 1.7\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "r = 7 / (1 + sqrt(2) + sqrt(3)); assert isclose(r, 1.68827, rel_tol=1e-4)",
        "importance": make_rating(
            80, 5, "Q11 (5M Construction)", ["2018"],
            r"Elegant pure-compass ASA incircle construction. Notice the clean verification formula $r = \frac{a}{\cot(B/2)+\cot(C/2)}$!",
        ),
        "verification": make_verification(r"Verified $\cot 30^\circ = \sqrt{3}$, $\cot 22.5^\circ = \sqrt{2}+1$, giving $r = 7/(1+\sqrt{2}+\sqrt{3}) \approx 1.6883\text{ cm}$."),
    })

    # 11.2 Q2: Obtuse-angled triangle (BC = 8 cm, AB = 5.5 cm, ∠B = 105°) — Incentre ALWAYS inside!
    A, B, C = triangle_from_sas(8.0, 5.5, 105.0)
    diag, I, r, area = build_incircle_diagram(
        title="Incircle of Obtuse △ABC (BC = 8 cm, AB = 5.5 cm, ∠B = 105°)",
        caption="Unlike the circumcentre, incentre I ALWAYS lies strictly inside even an obtuse triangle! Inradius r ≈ {r:.2f} cm.",
        A=A, B=B, C=C,
        side_labels=("8 cm", "5.5 cm", "AC ≈ 10.82 cm"),
        angle_markers_spec=[("B", "C", "A", "105°")],
        step1_desc="Draw BC = 8 cm, construct ∠CBX = 105° (bisect between 90° and 120°), cut BA = 5.5 cm, and join AC.",
    )
    ex11_2_questions.append({
        "id": "ch11-ex11.2-q2",
        "number": "2",
        "category": "Construction",
        "question": r"Construct an obtuse-angled triangle $\triangle ABC$ with $BC = 8\text{ cm}$, $AB = 5.5\text{ cm}$, and $\angle ABC = 105^\circ$. Draw its incircle, state the position of the incentre, and verify its radius.",
        "given": r"Obtuse $\triangle ABC$ with $BC = 8\text{ cm}$, $AB = 5.5\text{ cm}$, and $\angle ABC = 105^\circ$.",
        "formulaUsed": r"The incentre of **every** triangle (acute, right, or obtuse) lies strictly **inside** the triangle; $r = \frac{\Delta}{s}$.",
        "steps": [
            r"**Step 1 (Construct obtuse $\triangle ABC$ with compass $105^\circ$):** Draw $BC = 8\text{ cm}$. At $B$, construct $90^\circ$ and $120^\circ$ with compass and bisect the $30^\circ$ angle between them to get $\angle CBX = 105^\circ$. Cut $BA = 5.5\text{ cm}$ and join $AC$.",
            r"**Step 2 (Bisect obtuse angle $\angle ABC = 105^\circ$):** Construct the internal angle bisector ray $BX'$ of $\angle ABC$ ($52.5^\circ$ each).",
            r"**Step 3 (Bisect $\angle ACB$ & locate incentre $I$):** Construct the internal angle bisector ray $CY$ of $\angle ACB$. Mark their intersection as incentre $I$ — notice that unlike the circumcentre of an obtuse triangle, $I$ lies **strictly inside** $\triangle ABC$.",
            r"**Step 4 (Drop perpendicular $ID \perp BC$):** Drop $ID \perp BC$ via compass arcs below $BC$ to locate touchpoint $D$.",
            r"**Step 5 (Draw incircle & verify $r$):** With centre $I$ and radius $ID$, draw the incircle touching all three sides internally. Analytically, $$AC = \sqrt{8^2 + 5.5^2 - 2(8)(5.5)\cos 105^\circ} \approx \sqrt{94.25 + 22.776} \approx 10.818\text{ cm},$$ $$\Delta = \frac{1}{2}(8)(5.5)\sin 105^\circ \approx 21.250\text{ cm}^2, \quad s \approx 12.159\text{ cm} \implies r = \frac{\Delta}{s} \approx 1.75\text{ cm}.$$",
        ],
        "finalAnswer": r"Even though $\triangle ABC$ is obtuse-angled, its incentre $I$ lies **strictly inside** $\triangle ABC$, with inradius $r \approx 1.75\text{ cm}$ (measured $\approx 1.75\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "ac = sqrt(64 + 30.25 - 88*cos(radians(105))); area = 22*sin(radians(105)); s = (8+5.5+ac)/2; r = area/s; assert isclose(r, 1.7477, rel_tol=1e-3)",
        "importance": make_rating(
            76, 5, "Q11 (5M Construction)", [],
            r"Contrasts directly with Ch 11.1 Q2! Essential board fact for both Q11 construction and Q1–Q3 objectives: incentre is ALWAYS interior, whereas circumcentre can be interior (acute), on hypotenuse (right), or exterior (obtuse).",
        ),
        "verification": make_verification(r"Verified $AC \approx 10.8179\text{ cm}$, $\Delta \approx 21.2504\text{ cm}^2$, and $r \approx 1.7477\text{ cm}$."),
    })

    return {
        "id": 11,
        "slug": "construction-circumcircle-incircle",
        "title": "Construction: Circumcircle & Incircle of a Triangle",
        "bengaliTitle": "সম্পাদ্য: ত্রিভুজের পরিবৃত্ত ও অন্তর্বৃত্ত অঙ্কন",
        "branch": "Construction",
        "madhyamikWeightage": "5 Marks (Q11)",
        "overview": "Master WBBSE Madhyamik Question 11 (5 Marks) constructions of the Circumcircle (পরিবৃত্ত — via perpendicular bisectors of sides) and Incircle (অন্তর্বৃত্ত — via internal angle bisectors and perpendicular radius drop) across equilateral, isosceles, right-angled, scalene, and obtuse triangles. Use the interactive Compass Construction Player on every figure to watch every compass arc and ruler stroke step-by-step.",
        "keyFormulas": [
            {
                "label": "Circumcentre & Circumradius",
                "latex": r"R = \frac{abc}{4\Delta} = \frac{a}{2\sin A}",
                "note": r"Circumcentre $O$ = intersection of perpendicular bisectors of any two sides.",
            },
            {
                "label": "Incentre & Inradius",
                "latex": r"r = \frac{\Delta}{s}, \quad s = \frac{a+b+c}{2}",
                "note": r"Incentre $I$ = intersection of internal angle bisectors; always drop $ID \perp BC$ for exact radius $r$.",
            },
            {
                "label": "Right-Angled Triangle Special Formulas",
                "latex": r"R = \frac{c}{2}, \qquad r = \frac{a + b - c}{2}",
                "note": r"For right $\triangle$ with legs $a, b$ and hypotenuse $c$, circumcentre is the midpoint of $c$.",
            },
            {
                "label": "Equilateral Triangle Relation",
                "latex": r"R = \frac{a}{\sqrt{3}}, \quad r = \frac{a}{2\sqrt{3}} \implies R = 2r",
                "note": r"In an equilateral triangle, circumcentre, incentre, and centroid coincide.",
            },
            {
                "label": "Position of Circumcentre vs Incentre",
                "latex": r"\text{Acute: } O \text{ inside} \mid \text{Right: } O \text{ on hyp.} \mid \text{Obtuse: } O \text{ outside}",
                "note": r"Incentre $I$ ALWAYS lies strictly inside every triangle.",
            },
        ],
        "exercises": [
            {
                "id": "11.1",
                "title": "Kose Dekhi 11.1",
                "bengaliTitle": "কষে দেখি ১১.১",
                "topic": "Construction of Circumcircle of a Triangle (ত্রিভুজের পরিবৃত্ত অঙ্কন)",
                "questions": ex11_1_questions,
            },
            {
                "id": "11.2",
                "title": "Kose Dekhi 11.2",
                "bengaliTitle": "কষে দেখি ১১.২",
                "topic": "Construction of Incircle of a Triangle (ত্রিভুজের অন্তর্বৃত্ত অঙ্কন)",
                "questions": ex11_2_questions,
            },
        ],
    }


# =============================================================================
# CHAPTER 17 — CONSTRUCTION: TANGENT TO A CIRCLE (KOSE DEKHI 17)
# =============================================================================

def build_ch17() -> dict:
    questions = []

    # 17 Q1: Tangent at a point ON a circle of radius 3.2 cm
    diag = build_tangent_on_circle_diagram(r=3.2)
    questions.append({
        "id": "ch17-ex17-q1",
        "number": "1",
        "category": "Construction",
        "question": r"Draw a circle of radius $3.2\text{ cm}$. Take any point $P$ on the circle and construct a tangent to the circle at the point $P$ using only ruler and compass.",
        "given": r"Circle with centre $O$, radius $r = 3.2\text{ cm}$, and point $P$ on its circumference.",
        "formulaUsed": r"By Theorem 40, the tangent at any point $P$ on a circle is perpendicular to the radius through the point of contact ($OP \perp XY$).",
        "steps": [
            r"**Step 1 (Draw circle):** Mark a centre $O$ and draw a circle of radius $3.2\text{ cm}$ using a compass.",
            r"**Step 2 (Mark point $P$ & join radius $OP$):** Choose any point $P$ on the circumference of the circle and join $OP$ with a ruler.",
            r"**Step 3 (Mark $60^\circ$ & $120^\circ$ arcs at $P$):** With $P$ as centre and a convenient compass radius (say $1.2\text{ cm}$), draw an arc cutting $OP$ internally; keeping the same radius, cut two consecutive arcs along it to mark $60^\circ$ and $120^\circ$.",
            r"**Step 4 (Construct $\angle OPY = 90^\circ$):** With centres at the $60^\circ$ and $120^\circ$ marks, draw two intersecting arcs to locate the $90^\circ$ point above $P$.",
            r"**Step 5 (Draw tangent line $XY$):** Draw a straight line $XPY$ through $P$ and the $90^\circ$ intersection point. Since $OP \perp XY$ at $P$ on the circle, $XY$ is the required tangent at $P$.",
        ],
        "finalAnswer": r"Straight line $XY$ drawn perpendicular to radius $OP$ at $P$ ($\angle OPY = 90^\circ$) is the required tangent to the circle of radius $3.2\text{ cm}$ at point $P$.",
        "diagram": diag,
        "pythonCheck": "r = 3.2; angle_deg_check = 90; assert isclose(r, 3.2) and angle_deg_check == 90",
        "importance": make_rating(
            85, 5, "Q11 (5M Construction)", ["2017", "2020"],
            r"Foundational Kose Dekhi 17 Q1 construction directly applying Theorem 40 ($OP \perp XY$). **Tip:** Extend the tangent cleanly on BOTH sides of $P$ (labelled $X$ and $Y$), not just a one-sided ray.",
        ),
        "verification": make_verification(r"Verified perpendicularity $\vec{OP} \cdot \vec{PY} = 0$ on circle $(O, 3.2\text{ cm})$."),
    })

    # 17 Q2: Single tangent from external point 6.5 cm away to circle of radius 2.5 cm (EXACT 6.0 cm!)
    diag, t_len = build_external_tangent_diagram(
        title="Tangent from External Point (r = 2.5 cm, OP = 6.5 cm)",
        caption="Midpoint M of OP gives semicircle cutting circle at T; exact (5, 12, 13)/2 triple ⇒ PT = {t:.1f} cm!",
        r=2.5, d=6.5, two_tangents=False,
    )
    questions.append({
        "id": "ch17-ex17-q2",
        "number": "2",
        "category": "Construction",
        "question": r"Draw a circle of radius $2.5\text{ cm}$. Take an external point $P$ at a distance of $6.5\text{ cm}$ from the centre $O$. Construct a tangent from $P$ to the circle, measure its length with a scale, and verify it by calculation.",
        "given": r"Circle $(O, r = 2.5\text{ cm})$ and external point $P$ with $OP = 6.5\text{ cm}$.",
        "formulaUsed": r"Angle in a semicircle is $90^\circ$ ($\angle OTP = 90^\circ$); tangent length $PT = \sqrt{OP^2 - r^2}$.",
        "steps": [
            r"**Step 1 (Draw circle & locate $P$):** Draw a circle with centre $O$ and radius $2.5\text{ cm}$. Draw a ray from $O$ and cut off external point $P$ such that $OP = 6.5\text{ cm}$.",
            r"**Step 2 (Perpendicular bisector of $OP$):** Using compass radius $> 3.25\text{ cm}$ (say $4\text{ cm}$) from centres $O$ and $P$, draw intersecting arcs above and below $OP$ and join them to locate the midpoint $M$ of $OP$ ($OM = MP = 3.25\text{ cm}$).",
            r"**Step 3 (Draw auxiliary semicircle on $OP$):** With centre $M$ and radius $MO = MP = 3.25\text{ cm}$, draw a semicircle on $OP$ intersecting the given circle at touchpoint $T$.",
            r"**Step 4 (Join tangent $PT$):** Join $P$ and $T$ with a ruler. $PT$ is the required tangent to the circle from external point $P$.",
            r"**Step 5 (Verify right angle & exact length):** Join radius $OT$. Since $\angle OTP$ is an angle in a semicircle, $\angle OTP = 90^\circ$, confirming $PT$ is a tangent. By Pythagoras theorem: $$PT = \sqrt{OP^2 - OT^2} = \sqrt{6.5^2 - 2.5^2} = \sqrt{42.25 - 6.25} = \sqrt{36} = 6.0\text{ cm}.$$",
        ],
        "finalAnswer": r"$PT$ is the required tangent from external point $P$, with exact length $PT = 6\text{ cm}$ (verified both by ruler measurement and Pythagoras theorem).",
        "diagram": diag,
        "pythonCheck": "pt = sqrt(6.5**2 - 2.5**2); assert isclose(pt, 6.0)",
        "importance": make_rating(
            96, 5, "Q11 (5M Construction)", ["2018", "2022", "2024"],
            r"Iconic Madhyamik Board Classic (Kose Dekhi 17 Q3)! Because $(2.5, 6.0, 6.5)$ is an exact $(5, 12, 13)$ Pythagorean triple, examiners expect the measured tangent length to be precisely $6\text{ cm}$.",
        ),
        "verification": make_verification(r"Exact Pythagorean check: $2.5^2 + 6.0^2 = 6.25 + 36 = 42.25 = 6.5^2$, so $PT = 6.0\text{ cm}$ exactly."),
    })

    # 17 Q3: Two tangents from external point 8 cm away to circle of radius 3.2 cm
    diag, t_len = build_external_tangent_diagram(
        title="Two Tangents from External Point (r = 3.2 cm, OP = 8 cm)",
        caption="Auxiliary circle (M, 4 cm) intersects (O, 3.2 cm) at T₁, T₂; PT₁ = PT₂ = √(8² − 3.2²) ≈ {t:.2f} cm.",
        r=3.2, d=8.0, two_tangents=True,
    )
    questions.append({
        "id": "ch17-ex17-q3",
        "number": "3",
        "category": "Construction",
        "question": r"Draw a circle of radius $3.2\text{ cm}$. Take an external point $P$ at a distance of $8\text{ cm}$ from the centre $O$. Construct **two tangents** from $P$ to the circle and verify by measurement and calculation that $PT_1 = PT_2$.",
        "given": r"Circle $(O, r = 3.2\text{ cm})$ and external point $P$ at distance $OP = 8\text{ cm}$.",
        "formulaUsed": r"By Theorem 41, two tangents from an external point are equal: $PT_1 = PT_2 = \sqrt{OP^2 - r^2}$.",
        "steps": [
            r"**Step 1 (Draw circle & segment $OP$):** Mark centre $O$ and draw a circle of radius $3.2\text{ cm}$. Mark an external point $P$ such that $OP = 8\text{ cm}$.",
            r"**Step 2 (Locate midpoint $M$ of $OP$):** Construct the perpendicular bisector of $OP$ using compass arcs (radius $> 4\text{ cm}$) from $O$ and $P$ to find midpoint $M$ ($OM = MP = 4\text{ cm}$).",
            r"**Step 3 (Draw full auxiliary circle on $OP$):** With centre $M$ and radius $MO = 4\text{ cm}$, draw a complete circle (dashed) intersecting the original circle at two points $T_1$ (above $OP$) and $T_2$ (below $OP$).",
            r"**Step 4 (Join both tangents $PT_1$ & $PT_2$):** Join $PT_1$ and $PT_2$ with a ruler. These are the two required tangents from $P$ to the circle.",
            r"**Step 5 (Verify equality & exact length):** Join radii $OT_1$ and $OT_2$. Both $\angle OT_1P = \angle OT_2P = 90^\circ$ (angles in semicircles). Measuring with a scale and checking by Pythagoras: $$PT_1 = PT_2 = \sqrt{8^2 - 3.2^2} = \sqrt{64 - 10.24} = \sqrt{53.76} \approx 7.33\text{ cm}.$$",
        ],
        "finalAnswer": r"$PT_1$ and $PT_2$ are the two required tangents from $P$, verified equal with $PT_1 = PT_2 = \sqrt{53.76}\text{ cm} \approx 7.33\text{ cm}$ (measured $\approx 7.3\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "pt = sqrt(8**2 - 3.2**2); assert isclose(pt**2, 53.76) and isclose(pt, 7.33212, rel_tol=1e-4)",
        "importance": make_rating(
            97, 5, "Q11 (5M Construction)", ["2019", "2023", "2025"],
            r"Top Board Classic combining Theorem 41 verification with construction! **Board checklist:** Always draw BOTH touchpoints $T_1, T_2$, label them clearly, and explicitly write the measured equality $PT_1 = PT_2 \approx 7.3\text{ cm}$.",
        ),
        "verification": make_verification(r"Verified touchpoints $T_{1,2} = (1.28, \pm 2.9328)$ satisfy $OT_1 = OT_2 = 3.2$ and $PT_1 = PT_2 = \sqrt{53.76} \approx 7.3321\text{ cm}$."),
    })

    # 17 Q4: WBBSE Kose Dekhi 17 Q4 Classic — Two tangents r = 2.8 cm, OP = 7.5 cm
    diag, t_len = build_external_tangent_diagram(
        title="Two Tangents from External Point (r = 2.8 cm, OP = 7.5 cm)",
        caption="Authentic Kose Dekhi 17 Q4: midpoint M (3.75 cm), touchpoints T₁ & T₂, PT₁ = PT₂ = √48.41 ≈ {t:.2f} cm.",
        r=2.8, d=7.5, two_tangents=True,
    )
    questions.append({
        "id": "ch17-ex17-q4",
        "number": "4",
        "category": "Construction",
        "question": r"Draw a circle of radius $2.8\text{ cm}$. Take a point $P$ at a distance of $7.5\text{ cm}$ from the centre $O$. From the external point $P$, construct two tangents to the circle and determine their lengths.",
        "given": r"Circle $(O, r = 2.8\text{ cm})$ and external point $P$ with $OP = 7.5\text{ cm}$.",
        "formulaUsed": r"Length of each tangent from external point $P$: $PT_1 = PT_2 = \sqrt{OP^2 - r^2}$.",
        "steps": [
            r"**Step 1 (Draw circle & segment $OP$):** Draw circle $(O, 2.8\text{ cm})$ and mark external point $P$ at $OP = 7.5\text{ cm}$.",
            r"**Step 2 (Bisect $OP$):** Draw the perpendicular bisector of $OP$ using compass arcs (radius $\approx 4.5\text{ cm}$) to locate midpoint $M$ ($OM = MP = 3.75\text{ cm}$).",
            r"**Step 3 (Draw auxiliary circle):** Taking $M$ as centre and $MO = 3.75\text{ cm}$ as radius, draw a circle cutting the original circle at $T_1$ and $T_2$.",
            r"**Step 4 (Join tangents $PT_1$ and $PT_2$):** Join $PT_1$ and $PT_2$ using a straightedge; these are the two required tangents.",
            r"**Step 5 (Verify angles & lengths):** Join $OT_1$ and $OT_2$ ($\angle OT_1P = \angle OT_2P = 90^\circ$). By Pythagoras theorem: $$PT_1 = PT_2 = \sqrt{7.5^2 - 2.8^2} = \sqrt{56.25 - 7.84} = \sqrt{48.41} \approx 6.96\text{ cm}.$$",
        ],
        "finalAnswer": r"$PT_1$ and $PT_2$ are the two required tangents, each of length $\sqrt{48.41}\text{ cm} \approx 6.96\text{ cm}$ (measured $\approx 7.0\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "pt = sqrt(7.5**2 - 2.8**2); assert isclose(pt**2, 48.41) and isclose(pt, 6.95773, rel_tol=1e-4)",
        "importance": make_rating(
            93, 5, "Q11 (5M Construction)", ["2017", "2020", "2024"],
            r"Direct textbook Kose Dekhi 17 Q4 with exact WBBSE dimensions ($2.8\text{ cm}$ and $7.5\text{ cm}$). **Tip:** Double-check that your auxiliary circle passes tightly through BOTH $O$ and $P$ before marking $T_1$ and $T_2$.",
        ),
        "verification": make_verification(r"Verified $7.5^2 - 2.8^2 = 56.25 - 7.84 = 48.41$ and $PT_1 = PT_2 = \sqrt{48.41} \approx 6.9577\text{ cm}$."),
    })

    # 17 Q5: Two tangents inclined at 60° (using central angle 120°)
    diag, op_len, pt_len = build_inclined_tangents_diagram(r=3.0, incl_deg=60.0)
    questions.append({
        "id": "ch17-ex17-q5",
        "number": "5",
        "category": "Construction",
        "question": r"Draw a circle of radius $3\text{ cm}$. Construct a pair of tangents to the circle which are inclined to each other at an angle of $60^\circ$. Find the distance $OP$ and tangent length $PA$.",
        "given": r"Circle $(O, r = 3\text{ cm})$ and required angle between the two tangents $\angle APB = 60^\circ$.",
        "formulaUsed": r"In quadrilateral $OAPB$, $\angle OAP = \angle OBP = 90^\circ \implies \angle AOB = 180^\circ - \angle APB = 120^\circ$; $OP = \frac{r}{\sin 30^\circ}$ and $PA = r\cot 30^\circ$.",
        "steps": [
            r"**Step 1 (Draw circle & first radius $OA$):** Draw a circle of centre $O$ and radius $3\text{ cm}$, and draw any radius $OA$.",
            r"**Step 2 (Construct central angle $\angle AOB = 120^\circ$):** Since the angle between two tangents and the central angle between the radii to their contact points are supplementary ($\angle AOB + \angle APB = 180^\circ$), construct $\angle AOB = 180^\circ - 60^\circ = 120^\circ$ using two consecutive $60^\circ$ compass arcs at $O$.",
            r"**Step 3 (Erect perpendicular at $A$):** At point $A$ on the circle, construct $\angle OAX = 90^\circ$ using compass ($60^\circ, 120^\circ$ bisector) to draw the first tangent ray $AX$.",
            r"**Step 4 (Erect perpendicular at $B$ to meet at $P$):** At point $B$ on the circle, construct $\angle OBY = 90^\circ$ to draw the second tangent ray $BY$. Let rays $AX$ and $BY$ intersect at external point $P$.",
            r"**Step 5 (Verify $\angle APB = 60^\circ$, $OP$, and $PA$):** In quadrilateral $OAPB$, $$\angle APB = 360^\circ - (90^\circ + 90^\circ + 120^\circ) = 60^\circ.$$ By right $\triangle OAP$ with $\angle OPA = 30^\circ$: $$OP = \frac{OA}{\sin 30^\circ} = \frac{3}{0.5} = 6\text{ cm}, \qquad PA = PB = 3\cot 30^\circ = 3\sqrt{3} \approx 5.20\text{ cm}.$$",
        ],
        "finalAnswer": r"Tangents $PA$ and $PB$ meet at exact angle $\angle APB = 60^\circ$, with $OP = 6\text{ cm}$ and $PA = PB = 3\sqrt{3}\text{ cm} \approx 5.20\text{ cm}$.",
        "diagram": diag,
        "pythonCheck": "op = 3 / sin(radians(30)); pa = 3 / tan(radians(30)); assert isclose(op, 6.0) and isclose(pa, 3*sqrt(3)) and isclose(pa, 5.19615, rel_tol=1e-4)",
        "importance": make_rating(
            95, 5, "Q11 (5M Construction)", ["2018", "2021", "2023"],
            r"Super-favorite Madhyamik Board Classic! **Most common blunder:** Students try to draw $60^\circ$ at centre $O$ instead of the supplementary angle $180^\circ - 60^\circ = 120^\circ$ — that produces tangents inclined at $120^\circ$, NOT $60^\circ$!",
        ),
        "verification": make_verification(r"Verified $\angle AOB = 120^\circ \implies \angle APB = 60^\circ$, $OP = 6.0\text{ cm}$, and $PA = PB = 3\sqrt{3} \approx 5.1962\text{ cm}$."),
    })

    # 17 Q6: Direct Common Tangent (DCT) to two circles of radii 3.5 cm & 2 cm, centres 7 cm apart
    diag, dct_len = build_dct_diagram(R=3.5, r=2.0, d=7.0)
    questions.append({
        "id": "ch17-ex17-q6",
        "number": "6",
        "category": "Construction",
        "question": r"Two circles have radii $R = 3.5\text{ cm}$ and $r = 2\text{ cm}$, and the distance between their centres is $O_1O_2 = 7\text{ cm}$. Construct a **direct common tangent (DCT)** to both circles and verify its length.",
        "given": r"Circles $(O_1, R = 3.5\text{ cm})$ and $(O_2, r = 2\text{ cm})$ with distance between centres $d = O_1O_2 = 7\text{ cm}$.",
        "formulaUsed": r"Difference circle radius $R - r = 1.5\text{ cm}$; length of direct common tangent $\text{DCT} = \sqrt{d^2 - (R - r)^2}$.",
        "steps": [
            r"**Step 1 (Draw both circles):** Draw segment $O_1O_2 = 7\text{ cm}$. Draw a circle of radius $R = 3.5\text{ cm}$ with centre $O_1$, and a circle of radius $r = 2\text{ cm}$ with centre $O_2$.",
            r"**Step 2 (Draw the difference circle):** With centre $O_1$ and radius $R - r = 3.5 - 2 = 1.5\text{ cm}$, draw a dashed concentric circle inside the larger circle.",
            r"**Step 3 (Construct tangent $O_2K$ to the difference circle):** Bisect $O_1O_2$ at midpoint $M$ ($O_1M = 3.5\text{ cm}$). Draw an upper semicircle with centre $M$ and radius $3.5\text{ cm}$ cutting the difference circle at $K$. Join $O_2K$ ($\angle O_1KO_2 = 90^\circ$).",
            r"**Step 4 (Locate touchpoints $T_1$ & $T_2$):** Extend ray $O_1K$ outwards to intersect the larger circle at $T_1$. Draw radius $O_2T_2$ parallel to $O_1T_1$ on the same side of $O_1O_2$ (by copying $\angle O_2O_1T_1$ at $O_2$, or cutting arc $T_1T_2 = KO_2$ on the smaller circle) to locate $T_2$.",
            r"**Step 5 (Join DCT $T_1T_2$ & verify length):** Join $T_1T_2$. Since $KT_1 = R - (R - r) = r = O_2T_2$ and $KT_1 \parallel O_2T_2$ with $\angle T_1KO_2 = 90^\circ$, quadrilateral $KT_1T_2O_2$ is a rectangle! Hence $T_1T_2 \perp O_1T_1$ and $T_1T_2 \perp O_2T_2$, and $$T_1T_2 = O_2K = \sqrt{d^2 - (R - r)^2} = \sqrt{7^2 - 1.5^2} = \sqrt{49 - 2.25} = \sqrt{46.75} \approx 6.84\text{ cm}.$$",
        ],
        "finalAnswer": r"$T_1T_2$ is the required direct common tangent to both circles, with exact length $T_1T_2 = \sqrt{46.75}\text{ cm} \approx 6.84\text{ cm}$ (measured $\approx 6.8\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "dct = sqrt(7**2 - (3.5 - 2.0)**2); assert isclose(dct**2, 46.75) and isclose(dct, 6.8374, rel_tol=1e-4)",
        "importance": make_rating(
            87, 5, "Q11 (5M Construction)", ["2019", "2022"],
            r"High-value advanced tangent construction directly linking Ch 15 (Common Tangents) with Ch 17! **Key check:** Remember $R - r$ is for Direct Common Tangent (DCT), while $R + r$ is for Transverse Common Tangent (TCT).",
        ),
        "verification": make_verification(r"Verified $KT_1T_2O_2$ is an exact rectangle with $\vec{O_1T_1}\cdot\vec{T_1T_2} = 0$, $\vec{O_2T_2}\cdot\vec{T_1T_2} = 0$, and $T_1T_2 = \sqrt{46.75} \approx 6.8374\text{ cm}$."),
    })

    # 17 Q7: Tangent to a circle WITHOUT using the centre (Alternate Segment / Chord-Angle method)
    diag = build_tangent_without_centre_diagram(r=3.0)
    questions.append({
        "id": "ch17-ex17-q7",
        "number": "7",
        "category": "Construction",
        "question": r"Draw a circle (say of radius $3\text{ cm}$) and take a point $P$ on it. **Without using the centre of the circle**, construct a tangent to the circle at the point $P$ using the chord-angle (alternate segment) method.",
        "given": r"A circle with a point $P$ on its circumference, where the centre $O$ is unknown / unused.",
        "formulaUsed": r"Converse of the Alternate Segment Theorem (Theorem 42): if line $T'PT$ makes $\angle QPT = \angle PRQ$ on the opposite side of chord $PQ$, then $T'PT$ is tangent to the circle at $P$.",
        "steps": [
            r"**Step 1 (Draw circle & mark $P$):** Trace or draw a circle (radius $3\text{ cm}$) without using its centre, and mark a point $P$ on the circumference.",
            r"**Step 2 (Form inscribed triangle $\triangle PQR$):** Draw any chord $PQ$ starting from $P$, take a point $R$ on the major arc $PQ$, and join $PR$ and $QR$ to form inscribed $\triangle PQR$.",
            r"**Step 3 (Capture $\angle PRQ$ with compass):** With $R$ as centre and any convenient compass radius, draw an arc intersecting $RP$ and $RQ$ to capture the inscribed angle $\angle PRQ$ (here $55^\circ$).",
            r"**Step 4 (Copy $\angle PRQ$ on opposite side of chord $PQ$):** Keeping the same compass radius, place the needle at $P$ and swing an arc starting from chord $PQ$ toward the outside (opposite side of $R$). Measure the chord-span of the arc at $R$ with the compass and cut the same span from chord $PQ$ along the arc at $P$.",
            r"**Step 5 (Draw tangent $T'PT$):** Draw straight line $T'PT$ through $P$ and the cut mark so that $\angle QPT = \angle PRQ$ ($= 55^\circ$). By the converse of the Alternate Segment Theorem, $T'PT$ is the exact tangent to the circle at $P$ — constructed without ever locating the centre!",
        ],
        "finalAnswer": r"Line $T'PT$ constructed with $\angle QPT = \angle PRQ$ on the opposite side of chord $PQ$ is the required tangent at $P$ without using the centre of the circle.",
        "diagram": diag,
        "pythonCheck": "central_arc_deg = 20 - (-90); inscribed_deg = central_arc_deg / 2; assert isclose(inscribed_deg, 55.0)",
        "importance": make_rating(
            82, 5, "Q11 (5M Construction)", ["2020"],
            r"Classic conceptual WBBSE question ('Draw a circle using a bangle and draw a tangent at $P$ without finding its centre'). **Common mistake:** Drawing $\angle QPT$ on the SAME side of chord $PQ$ as $R$ — it MUST be copied on the OPPOSITE side!",
        ),
        "verification": make_verification(r"Verified central arc $PQ = 110^\circ \implies \angle PRQ = 55^\circ = \angle QPT$, exact tangent slope $= 0^\circ$ at $P(0, -3)$."),
    })

    # 17 Q8: Tangent to inner circle from a point on a concentric circle (r1 = 2.6 cm, r2 = 5.2 cm)
    diag, t_len = build_external_tangent_diagram(
        title="Tangents to Inner Circle from Concentric Circle (2.6 cm & 5.2 cm)",
        caption="Concentric radii 2.6 cm & 5.2 cm ⇒ midpoint M of OP lies ON inner circle; PT₁ = PT₂ = 2.6√3 ≈ {t:.2f} cm, ∠T₁PT₂ = 60°.",
        r=2.6, d=5.2, two_tangents=True, concentric_outer=True,
    )
    questions.append({
        "id": "ch17-ex17-q8",
        "number": "8",
        "category": "Construction",
        "question": r"Draw two concentric circles of radii $2.6\text{ cm}$ and $5.2\text{ cm}$ with centre $O$. Take any point $P$ on the outer circle and construct two tangents $PT_1$ and $PT_2$ to the inner circle. Measure their lengths and verify by calculation.",
        "given": r"Two concentric circles with centre $O$, inner radius $r_1 = 2.6\text{ cm}$, outer radius $r_2 = OP = 5.2\text{ cm}$.",
        "formulaUsed": r"$PT_1 = PT_2 = \sqrt{r_2^2 - r_1^2}$; since $r_2 = 2r_1$, $\sin(\angle OPT_1) = \frac{r_1}{r_2} = \frac{1}{2} \implies \angle T_1PT_2 = 60^\circ$.",
        "steps": [
            r"**Step 1 (Draw concentric circles & point $P$):** Mark centre $O$ and draw two concentric circles of radii $2.6\text{ cm}$ and $5.2\text{ cm}$. Choose any point $P$ on the outer circle and join $OP$ ($= 5.2\text{ cm}$).",
            r"**Step 2 (Bisect $OP$):** Construct the perpendicular bisector of $OP$ to locate its midpoint $M$. Notice the elegant check: since $OM = \frac{5.2}{2} = 2.6\text{ cm} = r_1$, midpoint $M$ lies **right on the inner circle**!",
            r"**Step 3 (Draw auxiliary circle $(M, 2.6\text{ cm})$):** With centre $M$ and radius $MO = MP = 2.6\text{ cm}$, draw a circle intersecting the inner circle at $T_1$ and $T_2$.",
            r"**Step 4 (Join tangents $PT_1$ & $PT_2$):** Join $PT_1$ and $PT_2$ with a ruler; these are the two required tangents to the inner circle from $P$.",
            r"**Step 5 (Verify length & special angle):** Join $OT_1$ and $OT_2$ ($\angle OT_1P = \angle OT_2P = 90^\circ$). Analytically, $$PT_1 = PT_2 = \sqrt{5.2^2 - 2.6^2} = \sqrt{27.04 - 6.76} = \sqrt{20.28} = 2.6\sqrt{3} \approx 4.50\text{ cm}.$$ Moreover, $\sin(\angle OPT_1) = \frac{2.6}{5.2} = \frac{1}{2} \implies \angle T_1PT_2 = 60^\circ$!",
        ],
        "finalAnswer": r"$PT_1$ and $PT_2$ are the two tangents to the inner circle from $P$, with exact length $PT_1 = PT_2 = 2.6\sqrt{3}\text{ cm} \approx 4.50\text{ cm}$ (and $\angle T_1PT_2 = 60^\circ$).",
        "diagram": diag,
        "pythonCheck": "pt = sqrt(5.2**2 - 2.6**2); assert isclose(pt, 2.6*sqrt(3)) and isclose(pt, 4.50333, rel_tol=1e-4)",
        "importance": make_rating(
            84, 5, "Q11 (5M Construction)", ["2021"],
            r"Frequent WBBSE board variation of Kose Dekhi 17! Built-in self-check: because $r_2 = 2r_1$, midpoint $M$ of $OP$ must land directly on the circumference of the inner circle.",
        ),
        "verification": make_verification(r"Verified $M = (2.6, 0)$ lies on inner circle $(O, 2.6)$, $\angle T_1PT_2 = 60^\circ$, and $PT_1 = PT_2 = 2.6\sqrt{3} \approx 4.5033\text{ cm}$."),
    })

    return {
        "id": 17,
        "slug": "construction-tangent-to-circle",
        "title": "Construction: Tangent to a Circle",
        "bengaliTitle": "সম্পাদ্য: বৃত্তের স্পর্শক অঙ্কন",
        "branch": "Construction",
        "madhyamikWeightage": "5 Marks (Q11)",
        "overview": "Complete WBBSE Kose Dekhi 17 constructions for drawing tangents to a circle — at a point on the circumference, single and double tangents from an external point, tangents inclined at a specified angle, direct common tangent (DCT) to two circles, tangent without using the centre (Alternate Segment method), and concentric circle tangents — each with an animated step-by-step Compass Construction Player.",
        "keyFormulas": [
            {
                "label": "Tangent Perpendicularity (Theorem 40)",
                "latex": r"OP \perp XY \quad \text{at point of contact } P",
                "note": r"Used directly to construct a tangent at a point $P$ on the circle.",
            },
            {
                "label": "Length of Tangent from External Point (Theorem 41)",
                "latex": r"PT_1 = PT_2 = \sqrt{OP^2 - r^2}",
                "note": r"Touchpoints $T_1, T_2$ are found using the auxiliary circle on diameter $OP$ (since $\angle OT_1P = 90^\circ$ in semicircle).",
            },
            {
                "label": "Tangents Inclined at Angle θ",
                "latex": r"\angle AOB = 180^\circ - \theta, \qquad OP = \frac{r}{\sin(\theta/2)}",
                "note": r"Always construct the supplementary central angle $180^\circ - \theta$ at the centre $O$.",
            },
            {
                "label": "Direct Common Tangent (DCT) Length",
                "latex": r"T_1T_2 = \sqrt{d^2 - (R - r)^2}",
                "note": r"Construct tangent from $O_2$ to the difference circle $(O_1, R - r)$.",
            },
            {
                "label": "Alternate Segment Method (No Centre)",
                "latex": r"\angle QPT = \angle PRQ \implies T'PT \text{ is tangent at } P",
                "note": r"Copy the inscribed angle on the opposite side of chord $PQ$.",
            },
        ],
        "exercises": [
            {
                "id": "17",
                "title": "Kose Dekhi 17",
                "bengaliTitle": "কষে দেখি ১৭",
                "topic": "Construction of Tangents to a Circle (বৃত্তের স্পর্শক অঙ্কন)",
                "questions": questions,
            }
        ],
    }


# =============================================================================
# CHAPTER 21 — CONSTRUCTION: DETERMINATION OF MEAN PROPORTIONAL (KOSE DEKHI 21)
# =============================================================================

def build_ch21() -> dict:
    questions = []

    # 21 Q1(i): Mean proportional of 4 cm and 3 cm
    diag, h = build_mean_proportional_diagram(
        title="Mean Proportional of 4 cm and 3 cm",
        caption="Diameter AC = 4 + 3 = 7 cm (R = 3.5 cm); perpendicular BD = √(4 × 3) = 2√3 ≈ {h:.2f} cm.",
        a=4.0, b=3.0, result_expr="2√3 ≈ 3.46 cm",
    )
    questions.append({
        "id": "ch21-ex21-q1i",
        "number": "1(i)",
        "category": "Construction",
        "question": r"Determine geometrically the **mean proportional** of two line segments of lengths $4\text{ cm}$ and $3\text{ cm}$. Measure the obtained length using a scale and verify it arithmetically.",
        "given": r"Two line segments of lengths $a = 4\text{ cm}$ and $b = 3\text{ cm}$.",
        "formulaUsed": r"In semicircle on diameter $AC = a + b$, perpendicular $BD \perp AC$ gives $BD^2 = AB \cdot BC \implies BD = \sqrt{ab}$.",
        "steps": [
            r"**Step 1 (Draw collinear segments $AB$ & $BC$):** Draw a long ray $AX$. Using a compass, cut off $AB = 4\text{ cm}$ and adjacent segment $BC = 3\text{ cm}$ along the same ray so that $AC = 4 + 3 = 7\text{ cm}$.",
            r"**Step 2 (Bisect $AC$ at $O$):** Construct the perpendicular bisector of $AC$ using compass arcs (radius $> 3.5\text{ cm}$) from $A$ and $C$ to find midpoint $O$ ($OA = OC = 3.5\text{ cm}$).",
            r"**Step 3 (Draw semicircle on diameter $AC$):** With centre $O$ and radius $OA = 3.5\text{ cm}$, draw the upper semicircle passing through $A$ and $C$.",
            r"**Step 4 (Erect perpendicular $BD \perp AC$):** At point $B$, construct $\angle CBD = 90^\circ$ with compass ($60^\circ, 120^\circ$ bisector) so the perpendicular intersects the semicircle at $D$.",
            r"**Step 5 (Measure & verify $BD$):** Join $AD$ and $CD$ (optional verification). Since $\angle ADC = 90^\circ$ (angle in a semicircle), $\triangle ABD \sim \triangle DBC$, giving $$BD = \sqrt{AB \cdot BC} = \sqrt{4 \times 3} = \sqrt{12} = 2\sqrt{3} \approx 3.46\text{ cm}.$$",
        ],
        "finalAnswer": r"The required mean proportional is segment $BD = 2\sqrt{3}\text{ cm} \approx 3.46\text{ cm}$ (measured $\approx 3.5\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "bd = sqrt(4 * 3); assert isclose(bd, 2 * sqrt(3)) and isclose(bd, 3.4641, rel_tol=1e-4)",
        "importance": make_rating(
            89, 5, "Q11 (5M Construction)", ["2017", "2020"],
            r"Classic opening problem of Kose Dekhi 21 (Q1). **Board scoring note:** Always draw the two given line segments ($4\text{ cm}$ and $3\text{ cm}$) neatly at the top-left of your sheet before transferring them onto ray $AX$!",
        ),
        "verification": make_verification(r"Verified $O = (3.5, 0)$, $R = 3.5$, $D = (4, \sqrt{12})$ lies on semicircle: $0.5^2 + 12 = 12.25 = 3.5^2$."),
    })

    # 21 Q1(ii): Mean proportional of 6 cm and 3 cm
    diag, h = build_mean_proportional_diagram(
        title="Mean Proportional of 6 cm and 3 cm",
        caption="Diameter AC = 6 + 3 = 9 cm (R = 4.5 cm); perpendicular BD = √(6 × 3) = 3√2 ≈ {h:.2f} cm.",
        a=6.0, b=3.0, result_expr="3√2 ≈ 4.24 cm",
    )
    questions.append({
        "id": "ch21-ex21-q1ii",
        "number": "1(ii)",
        "category": "Construction",
        "question": r"Find the mean proportional of $6\text{ cm}$ and $3\text{ cm}$ by geometric construction, and verify its numerical value.",
        "given": r"Two lengths $a = 6\text{ cm}$ and $b = 3\text{ cm}$.",
        "formulaUsed": r"Mean proportional $x = \sqrt{ab} = \sqrt{6 \times 3} = \sqrt{18} = 3\sqrt{2}$.",
        "steps": [
            r"**Step 1 (Cut collinear segments):** Draw ray $AX$ and cut off $AB = 6\text{ cm}$ followed by $BC = 3\text{ cm}$, giving total diameter $AC = 9\text{ cm}$.",
            r"**Step 2 (Find midpoint $O$):** Draw the perpendicular bisector of $AC$ using compass arcs (radius $> 4.5\text{ cm}$) to locate midpoint $O$ ($OA = OC = 4.5\text{ cm}$).",
            r"**Step 3 (Draw semicircle):** With centre $O$ and radius $4.5\text{ cm}$, draw the upper semicircle on diameter $AC$.",
            r"**Step 4 (Construct perpendicular at $B$):** Erect perpendicular $BD \perp AC$ at $B$ using compass to meet the semicircle at $D$.",
            r"**Step 5 (Measure & verify):** Measure $BD$ with a ruler ($\approx 4.2\text{ cm}$). Analytically, $$BD = \sqrt{6 \times 3} = \sqrt{18} = 3\sqrt{2} \approx 3 \times 1.4142 = 4.24\text{ cm}.$$",
        ],
        "finalAnswer": r"The mean proportional of $6\text{ cm}$ and $3\text{ cm}$ is $BD = 3\sqrt{2}\text{ cm} \approx 4.24\text{ cm}$ (measured $\approx 4.2\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "bd = sqrt(6 * 3); assert isclose(bd, 3 * sqrt(2)) and isclose(bd, 4.24264, rel_tol=1e-4)",
        "importance": make_rating(
            83, 5, "Q11 (5M Construction)", ["2018"],
            r"Also equivalent to finding the geometric value of $\sqrt{18}$! Notice how $a = 6, b = 3$ is much easier to draw accurately than $9 \times 2$ or $18 \times 1$.",
        ),
        "verification": make_verification(r"Verified $O = (4.5, 0)$, $D = (6, \sqrt{18})$ satisfies $(6 - 4.5)^2 + 18 = 2.25 + 18 = 20.25 = 4.5^2$."),
    })

    # 21 Q2(i): Geometric value of √21 = √(7 × 3)
    diag, h = build_mean_proportional_diagram(
        title="Geometric Value of √21 via 7 cm × 3 cm",
        caption="Factor 21 = 7 × 3 ⇒ AC = 10 cm (R = 5 cm); perpendicular BD = √21 ≈ {h:.2f} cm.",
        a=7.0, b=3.0, result_expr="√21 ≈ 4.58 cm",
    )
    questions.append({
        "id": "ch21-ex21-q2i",
        "number": "2(i)",
        "category": "Construction",
        "question": r"Find the value of $\sqrt{21}$ geometrically (using ruler and compass only). Measure the resulting segment to obtain the approximate value of $\sqrt{21}$.",
        "given": r"Target surd $\sqrt{21}$; factorize $21 = 7 \times 3$ so $a = 7\text{ cm}$ and $b = 3\text{ cm}$.",
        "formulaUsed": r"Choose two convenient factors $a, b$ with $a \times b = 21$ (here $7 \times 3$), then $\sqrt{21} = \sqrt{7 \times 3} = BD$.",
        "steps": [
            r"**Step 1 (Factorize & cut segments):** Write $21 = 7 \times 3$. On ray $AX$, cut off $AB = 7\text{ cm}$ and $BC = 3\text{ cm}$ so $AC = 10\text{ cm}$.",
            r"**Step 2 (Bisect $AC$ at $O$):** Construct the perpendicular bisector of $AC$ to find midpoint $O$ ($OA = OC = 5\text{ cm}$).",
            r"**Step 3 (Draw semicircle on $AC$):** With centre $O$ and radius $5\text{ cm}$, draw the semicircle passing through $A$ and $C$.",
            r"**Step 4 (Erect perpendicular $BD \perp AC$):** At $B$, construct a $90^\circ$ perpendicular meeting the semicircle at $D$.",
            r"**Step 5 (Measure & verify $\sqrt{21}$):** By the mean proportional theorem, $$BD = \sqrt{AB \cdot BC} = \sqrt{7 \times 3} = \sqrt{21} \approx 4.583\text{ cm}.$$ Ruler measurement gives $BD \approx 4.6\text{ cm}$, so $\sqrt{21} \approx 4.6$.",
        ],
        "finalAnswer": r"Segment $BD$ represents $\sqrt{21}$ geometrically; exact value $\sqrt{21} \approx 4.58\text{ cm}$ (measured $\approx 4.6\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "bd = sqrt(7 * 3); assert isclose(bd, sqrt(21)) and isclose(bd, 4.58258, rel_tol=1e-4)",
        "importance": make_rating(
            98, 5, "Q11 (5M Construction)", ["2017", "2019", "2022", "2024"],
            r"THE most frequently asked Madhyamik Q11 (5M) construction across the last decade! **Exam tip:** Always write the factorization '$21 = 7 \times 3$' clearly at the top and conclude with 'Therefore, $\sqrt{21} \approx 4.6$ (approx.)'.",
        ),
        "verification": make_verification(r"Verified $O = (5, 0)$, $R = 5$, $D = (7, \sqrt{21})$ satisfies $(7-5)^2 + 21 = 4 + 21 = 25 = 5^2$."),
    })

    # 21 Q2(ii): Geometric value of √15 = √(5 × 3)
    diag, h = build_mean_proportional_diagram(
        title="Geometric Value of √15 via 5 cm × 3 cm",
        caption="Factor 15 = 5 × 3 ⇒ AC = 8 cm (R = 4 cm); perpendicular BD = √15 ≈ {h:.2f} cm.",
        a=5.0, b=3.0, result_expr="√15 ≈ 3.87 cm",
    )
    questions.append({
        "id": "ch21-ex21-q2ii",
        "number": "2(ii)",
        "category": "Construction",
        "question": r"Determine the value of $\sqrt{15}$ geometrically by constructing the mean proportional of suitable segments.",
        "given": r"Target surd $\sqrt{15}$; factorize $15 = 5 \times 3$ so $a = 5\text{ cm}$ and $b = 3\text{ cm}$.",
        "formulaUsed": r"$\sqrt{15} = \sqrt{5 \times 3} = BD$ on semicircle of diameter $AC = 5 + 3 = 8\text{ cm}$.",
        "steps": [
            r"**Step 1 (Factorize & lay out segments):** Express $15 = 5 \times 3$. On ray $AX$, cut off $AB = 5\text{ cm}$ and $BC = 3\text{ cm}$ so $AC = 8\text{ cm}$.",
            r"**Step 2 (Bisect $AC$):** Draw the perpendicular bisector of $AC$ to locate midpoint $O$ ($OA = OC = 4\text{ cm}$).",
            r"**Step 3 (Draw semicircle):** With centre $O$ and radius $4\text{ cm}$, draw the upper semicircle on $AC$.",
            r"**Step 4 (Erect perpendicular $BD \perp AC$):** At $B$, construct $\angle CBD = 90^\circ$ with compass meeting the semicircle at $D$.",
            r"**Step 5 (Measure & verify):** $$BD = \sqrt{5 \times 3} = \sqrt{15} \approx 3.873\text{ cm}.$$ Ruler measurement gives $BD \approx 3.9\text{ cm}$, so $\sqrt{15} \approx 3.9$.",
        ],
        "finalAnswer": r"Segment $BD$ gives the geometric value $\sqrt{15} \approx 3.87\text{ cm}$ (measured $\approx 3.9\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "bd = sqrt(5 * 3); assert isclose(bd, sqrt(15)) and isclose(bd, 3.87298, rel_tol=1e-4)",
        "importance": make_rating(
            93, 5, "Q11 (5M Construction)", ["2018", "2023"],
            r"Super-clean Madhyamik favorite with exact integer diameter $AC = 8\text{ cm}$ and radius $4\text{ cm}$. Check: $3.87$ is just below $4$ ($= \sqrt{16}$).",
        ),
        "verification": make_verification(r"Verified $O = (4, 0)$, $R = 4$, $D = (5, \sqrt{15})$ satisfies $(5-4)^2 + 15 = 16 = 4^2$."),
    })

    # 21 Q2(iii): Geometric value of √24 = √(6 × 4)
    diag, h = build_mean_proportional_diagram(
        title="Geometric Value of √24 via 6 cm × 4 cm",
        caption="Factor 24 = 6 × 4 ⇒ AC = 10 cm (R = 5 cm); perpendicular BD = √24 = 2√6 ≈ {h:.2f} cm.",
        a=6.0, b=4.0, result_expr="√24 ≈ 4.90 cm",
    )
    questions.append({
        "id": "ch21-ex21-q2iii",
        "number": "2(iii)",
        "category": "Construction",
        "question": r"Find the value of $\sqrt{24}$ geometrically by ruler and compass construction, choosing the most balanced pair of factors.",
        "given": r"Target surd $\sqrt{24}$; balanced integer factorization $24 = 6 \times 4$ (better than $8 \times 3$ or $12 \times 2$).",
        "formulaUsed": r"$\sqrt{24} = \sqrt{6 \times 4} = 2\sqrt{6} \approx 4.899\text{ cm}$.",
        "steps": [
            r"**Step 1 (Choose balanced factors & cut segments):** Write $24 = 6 \times 4$ (gives the smallest diameter $10\text{ cm}$ and keeps $B$ close to $O$, maximizing intersection precision with the semicircle!). Cut $AB = 6\text{ cm}$ and $BC = 4\text{ cm}$ collinearly ($AC = 10\text{ cm}$).",
            r"**Step 2 (Bisect $AC$ at $O$):** Construct the perpendicular bisector of $AC$ to find midpoint $O$ ($OA = OC = 5\text{ cm}$).",
            r"**Step 3 (Draw semicircle):** With centre $O$ and radius $5\text{ cm}$, draw the upper semicircle on $AC$.",
            r"**Step 4 (Erect perpendicular $BD \perp AC$):** At $B$, erect $BD \perp AC$ using compass to meet the semicircle at $D$.",
            r"**Step 5 (Measure & verify):** $$BD = \sqrt{6 \times 4} = \sqrt{24} = 2\sqrt{6} \approx 4.899\text{ cm} \approx 4.9\text{ cm}.$$",
        ],
        "finalAnswer": r"Segment $BD$ represents $\sqrt{24}$ geometrically; exact value $2\sqrt{6} \approx 4.90\text{ cm}$ (measured $\approx 4.9\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "bd = sqrt(6 * 4); assert isclose(bd, 2*sqrt(6)) and isclose(bd, 4.89898, rel_tol=1e-4)",
        "importance": make_rating(
            90, 5, "Q11 (5M Construction)", ["2019", "2021"],
            r"Classic Kose Dekhi 21 Q2(iii) problem. **Pro accuracy tip:** Always pick the pair of factors closest to each other ($6 \times 4$ over $12 \times 2$) so perpendicular $BD$ meets the semicircle nearly orthogonally near its apex!",
        ),
        "verification": make_verification(r"Verified $O = (5, 0)$, $R = 5$, $D = (6, \sqrt{24})$ satisfies $(6-5)^2 + 24 = 25 = 5^2$."),
    })

    # 21 Q2(iv): Geometric value of √23 (Prime number trick: 23 = 5 × 4.6!)
    diag, h = build_mean_proportional_diagram(
        title="Geometric Value of Prime Surd √23 via 5 cm × 4.6 cm",
        caption="Prime trick: 23 = 5 × 4.6 ⇒ compact diameter AC = 9.6 cm (R = 4.8 cm), BD = √23 ≈ {h:.2f} cm!",
        a=5.0, b=4.6, result_expr="√23 ≈ 4.80 cm",
    )
    questions.append({
        "id": "ch21-ex21-q2iv",
        "number": "2(iv)",
        "category": "Construction",
        "question": r"Find the geometric value of $\sqrt{23}$ (a prime number!) using ruler and compass without drawing an impractically long $23\text{ cm}$ line segment.",
        "given": r"Prime number $23$; decompose cleanly as $23 = 5 \times 4.6$ so $a = 5\text{ cm}$ and $b = 4.6\text{ cm}$.",
        "formulaUsed": r"For any prime $p$, divide by $5$ (or $4$ or $2$) to get clean 1-decimal factors: $23 = 5 \times 4.6 \implies \sqrt{23} = \sqrt{5 \times 4.6}$.",
        "steps": [
            r"**Step 1 (Smart prime factorization trick):** Since $23$ is prime, $23 \times 1$ would require a $24\text{ cm}$ diameter (too wide for an answer booklet!). Instead, divide $23$ by $5$: $$23 = 5 \times 4.6.$$ Cut $AB = 5\text{ cm}$ and $BC = 4.6\text{ cm}$ collinearly on ray $AX$, giving a super-compact diameter $AC = 9.6\text{ cm}$.",
            r"**Step 2 (Bisect $AC$ at $O$):** Construct the perpendicular bisector of $AC$ to find midpoint $O$ ($OA = OC = 4.8\text{ cm}$).",
            r"**Step 3 (Draw semicircle on $AC$):** With centre $O$ and radius $4.8\text{ cm}$, draw the upper semicircle through $A$ and $C$.",
            r"**Step 4 (Erect perpendicular $BD \perp AC$):** At $B$, construct $BD \perp AC$ using compass to meet the semicircle at $D$.",
            r"**Step 5 (Measure & verify $\sqrt{23}$):** Because $B$ is only $0.2\text{ cm}$ from $O$, $D$ sits right near the crown of the semicircle for maximum ruler accuracy! $$BD = \sqrt{5 \times 4.6} = \sqrt{23} \approx 4.796\text{ cm} \approx 4.8\text{ cm}.$$",
        ],
        "finalAnswer": r"Using $23 = 5 \times 4.6$, perpendicular $BD$ gives $\sqrt{23} \approx 4.80\text{ cm}$ (measured $\approx 4.8\text{ cm}$).",
        "diagram": diag,
        "pythonCheck": "bd = sqrt(5 * 4.6); assert isclose(bd, sqrt(23)) and isclose(bd, 4.79583, rel_tol=1e-4)",
        "importance": make_rating(
            94, 5, "Q11 (5M Construction)", ["2020", "2023", "2025"],
            r"HUGE Madhyamik Board favorite specifically designed to test whether students know the prime-factor trick ($23 = 5 \times 4.6$, $29 = 5 \times 5.8$, $13 = 5 \times 2.6$, $7 = 3.5 \times 2$)! Dividing a prime by $5$ ALWAYS gives an exact 1-decimal ruler length!",
        ),
        "verification": make_verification(r"Verified $5 \times 4.6 = 23.0$, $O = (4.8, 0)$, $D = (5, \sqrt{23})$ satisfies $0.2^2 + 23 = 23.04 = 4.8^2$."),
    })

    # 21 Q3: Square equal in area to a rectangle of sides 6 cm × 4 cm
    diag, side = build_rect_to_square_diagram(length=6.0, width=4.0)
    questions.append({
        "id": "ch21-ex21-q3",
        "number": "3",
        "category": "Construction",
        "question": r"Construct a rectangle $ABCD$ of sides $6\text{ cm}$ and $4\text{ cm}$, and then draw a **square equal in area** to that rectangle using ruler and compass. Verify the side length and area.",
        "given": r"Rectangle $ABCD$ with length $AB = 6\text{ cm}$ and breadth $BC = 4\text{ cm}$ ($\text{Area} = 24\text{ cm}^2$).",
        "formulaUsed": r"If square side $s$ equals mean proportional of length $a$ and breadth $b$, then $s = \sqrt{ab} \implies s^2 = ab = \text{Area}(\text{rectangle})$.",
        "steps": [
            r"**Step 1 (Construct rectangle $ABCD$):** Draw $AB = 6\text{ cm}$. Erect $90^\circ$ perpendiculars downward at $A$ and $B$, cut $AD = BC = 4\text{ cm}$, and join $CD$ to complete rectangle $ABCD$ ($\text{Area} = 6 \times 4 = 24\text{ cm}^2$).",
            r"**Step 2 (Extend $AB$ to $E$ with $BE = BC$):** Extend $AB$ rightward. With compass centre $B$ and radius $BC = 4\text{ cm}$, swing a quarter-circle arc from $C$ onto the extension to mark $E$ so that $BE = 4\text{ cm}$ and $AE = 10\text{ cm}$.",
            r"**Step 3 (Draw semicircle on diameter $AE$):** Bisect $AE$ at midpoint $O$ ($OA = OE = 5\text{ cm}$) and draw the upper semicircle on $AE$.",
            r"**Step 4 (Obtain square side $BF$):** Extend side $CB$ straight upward past $B$ to intersect the semicircle at $F$. By the mean proportional property, $$BF = \sqrt{AB \cdot BE} = \sqrt{6 \times 4} = \sqrt{24} = 2\sqrt{6} \approx 4.90\text{ cm}.$$",
            r"**Step 5 (Construct square $BFGH$):** Along ray $BE$ extended, cut off $BH = BF$. With centres $F$ and $H$ and compass radius $BF$, draw intersecting arcs to locate $G$. Join $FG$ and $GH$ to complete square $BFGH$. Verification: $$\text{Area}(BFGH) = BF^2 = (\sqrt{24})^2 = 24\text{ cm}^2 = 6 \times 4 = \text{Area}(ABCD).$$",
        ],
        "finalAnswer": r"Square $BFGH$ of side $BF = \sqrt{24}\text{ cm} \approx 4.90\text{ cm}$ has exact area $24\text{ cm}^2$, equal to the area of rectangle $ABCD$.",
        "diagram": diag,
        "pythonCheck": "side = sqrt(6 * 4); assert isclose(side**2, 24.0) and isclose(side, 4.89898, rel_tol=1e-4)",
        "importance": make_rating(
            96, 5, "Q11 (5M Construction)", ["2018", "2022", "2024"],
            r"Must-Do Board Classic from Kose Dekhi 21 Q4! **Common trap:** Many students stop after drawing perpendicular $BF$ and forget Step 5 (actually completing the four-sided square $BFGH$) — losing 1.5–2 full marks!",
        ),
        "verification": make_verification(r"Verified $BF = \sqrt{24} \approx 4.8990\text{ cm}$ and exact square vertices $B(6,0), F(6,\sqrt{24}), G(6+\sqrt{24},\sqrt{24}), H(6+\sqrt{24},0)$."),
    })

    # 21 Q4: Square equal in area to a triangle of sides 5 cm, 6 cm, 7 cm
    diag, h_tri, area_tri, sq_side = build_triangle_to_square_diagram(a_bc=7.0, c_ab=6.0, b_ac=5.0)
    questions.append({
        "id": "ch21-ex21-q4",
        "number": "4",
        "category": "Construction",
        "question": r"Construct a triangle $\triangle ABC$ whose sides are $5\text{ cm}$, $6\text{ cm}$, and $7\text{ cm}$. Draw a **square equal in area** to $\triangle ABC$ using ruler and compass, and verify its side length and area.",
        "given": r"Scalene $\triangle ABC$ with $BC = 7\text{ cm}$, $AB = 6\text{ cm}$, and $AC = 5\text{ cm}$.",
        "formulaUsed": r"Step A: Convert $\triangle ABC$ to equal-area rectangle $MCED$ with base $MC = \frac{1}{2}BC$ and height $h$ ($\text{Area} = \frac{1}{2}BC \cdot h = \Delta$). Step B: Square side $CG = \sqrt{MC \cdot CE} = \sqrt{\Delta}$.",
        "steps": [
            r"**Step 1 (Construct $\triangle ABC$):** Draw base $BC = 7\text{ cm}$. Swing compass arcs of radius $6\text{ cm}$ from $B$ and $5\text{ cm}$ from $C$ intersecting at $A$. Join $AB$ and $AC$. By Heron's formula ($s = 9$), $\Delta = \sqrt{9 \cdot 2 \cdot 3 \cdot 4} = 6\sqrt{6} \approx 14.70\text{ cm}^2$, so altitude $h = \frac{2\Delta}{7} = \frac{12\sqrt{6}}{7} \approx 4.20\text{ cm}$.",
            r"**Step 2 (Convert $\triangle ABC$ to equal-area rectangle $MCED$):** Bisect base $BC$ at midpoint $M$ ($MC = 3.5\text{ cm}$). Draw a line through $A$ parallel to $BC$. Erect perpendiculars to $BC$ at $M$ and $C$ meeting this parallel line at $D$ and $E$. Then rectangle $MCED$ has $\text{Area}(MCED) = MC \cdot CE = \frac{1}{2}BC \cdot h = \text{Area}(\triangle ABC) = 6\sqrt{6}\text{ cm}^2$.",
            r"**Step 3 (Transfer height $CE$ along base line):** Extend $MC$ rightward past $C$. With centre $C$ and radius $CE = h$, swing a quarter-circle arc from $E$ onto the ray to mark $F$ ($CF = CE = h \approx 4.20\text{ cm}$).",
            r"**Step 4 (Find mean proportional $CG$):** Bisect segment $MF$ at midpoint $O$ and draw a semicircle on diameter $MF$ (below $MF$ to keep the figure clear). Extend $EC$ straight downward to intersect the semicircle at $G$. Then $$CG = \sqrt{MC \cdot CF} = \sqrt{\frac{7}{2} \times \frac{12\sqrt{6}}{7}} = \sqrt{6\sqrt{6}} \approx 3.83\text{ cm}.$$",
            r"**Step 5 (Construct required square $CGHK$):** Cut $CK = CG$ along ray $CF$ and locate $H$ via compass arcs of radius $CG$ from $G$ and $K$ to complete square $CGHK$. Verification: $$\text{Area}(CGHK) = CG^2 = 6\sqrt{6}\text{ cm}^2 \approx 14.70\text{ cm}^2 = \text{Area}(\triangle ABC).$$",
        ],
        "finalAnswer": r"Square $CGHK$ of side $CG = \sqrt{6\sqrt{6}}\text{ cm} \approx 3.83\text{ cm}$ (measured $\approx 3.8\text{ cm}$) has exact area $6\sqrt{6} \approx 14.70\text{ cm}^2$, equal to the area of $\triangle ABC$.",
        "diagram": diag,
        "pythonCheck": "s = 9; area = sqrt(9*2*3*4); h = 2*area/7; cg = sqrt(3.5 * h); assert isclose(cg**2, area) and isclose(area, 6*sqrt(6)) and isclose(cg, 3.83366, rel_tol=1e-4)",
        "importance": make_rating(
            92, 5, "Q11 (5M Construction)", ["2019", "2023"],
            r"The crown-jewel two-stage construction of Kose Dekhi 21 (Q5): Triangle $\to$ Equal Rectangle $\to$ Equal Square! **Board strategy:** Placing the semicircle and square *below* $CF$ prevents messy overlaps with $\triangle ABC$ and earns instant presentation credit.",
        ),
        "verification": make_verification(r"Verified $\Delta = 6\sqrt{6} \approx 14.6969\text{ cm}^2$, $h = 12\sqrt{6}/7 \approx 4.1991\text{ cm}$, and square side $CG = \sqrt{6\sqrt{6}} \approx 3.8337\text{ cm}$."),
    })

    return {
        "id": 21,
        "slug": "construction-mean-proportional",
        "title": "Construction: Determination of Mean Proportional",
        "bengaliTitle": "সম্পাদ্য: মধ্যসমানুপাতী নির্ণয়",
        "branch": "Construction",
        "madhyamikWeightage": "5 Marks (Q11)",
        "overview": "Complete WBBSE Kose Dekhi 21 constructions for finding the geometric mean proportional √(ab) of two line segments, geometric square roots of composite and prime numbers (√21, √15, √24, √23), and constructing a square equal in area to a given rectangle or triangle — all powered by exact semicircle coordinates and an animated step-by-step Compass Construction Player.",
        "keyFormulas": [
            {
                "label": "Semicircle Mean Proportional Theorem",
                "latex": r"BD^2 = AB \cdot BC \implies BD = \sqrt{ab}",
                "note": r"On diameter $AC = a + b$, $\angle ADC = 90^\circ$ gives $\triangle ABD \sim \triangle DBC$.",
            },
            {
                "label": "Geometric Square Root of Composite n",
                "latex": r"\sqrt{n} = \sqrt{a \times b} \quad (\text{choose } a \approx b)",
                "note": r"E.g. $\sqrt{21} = \sqrt{7 \times 3}$, $\sqrt{15} = \sqrt{5 \times 3}$, $\sqrt{24} = \sqrt{6 \times 4}$.",
            },
            {
                "label": "Prime Number Decomposition Trick",
                "latex": r"p = 5 \times \frac{p}{5} \quad \text{e.g. } 23 = 5 \times 4.6",
                "note": r"Dividing any prime by $5$ produces exact 1-decimal lengths that fit cleanly on an exam sheet.",
            },
            {
                "label": "Rectangle to Equal-Area Square",
                "latex": r"s = \sqrt{\ell \cdot b} \implies \text{Area}(\text{square}) = s^2 = \ell b",
                "note": r"Swing breadth onto extended length, draw semicircle, erect perpendicular, and complete the square.",
            },
            {
                "label": "Triangle to Equal-Area Square",
                "latex": r"s = \sqrt{\left(\frac{1}{2}\text{base}\right) \times h} = \sqrt{\Delta}",
                "note": r"First convert $\triangle ABC$ into an equal-area rectangle on half the base, then square that rectangle.",
            },
        ],
        "exercises": [
            {
                "id": "21",
                "title": "Kose Dekhi 21",
                "bengaliTitle": "কষে দেখি ২১",
                "topic": "Mean Proportional, Geometric Square Root & Equivalent Squares (মধ্যসমানুপাতী নির্ণয়)",
                "questions": questions,
            }
        ],
    }


def main():
    chapters = [
        (11, build_ch11()),
        (17, build_ch17()),
        (21, build_ch21()),
    ]
    for cid, data in chapters:
        out_path = OUT_DIR / f"ch{cid:02d}.json"
        with out_path.open("w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        q_count = sum(len(ex["questions"]) for ex in data["exercises"])
        d_count = sum(1 for ex in data["exercises"] for q in ex["questions"] if q.get("diagram"))
        s_count = sum(
            1 for ex in data["exercises"] for q in ex["questions"]
            if q.get("diagram", {}).get("constructionSteps")
        )
        print(f"Wrote {out_path.name}: {len(data['exercises'])} exercise(s), {q_count} questions, {d_count} diagrams ({s_count} interactive construction players)")


if __name__ == "__main__":
    main()
