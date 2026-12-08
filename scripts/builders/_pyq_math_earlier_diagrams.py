# -*- coding: utf-8 -*-
"""
Additional exact SVG diagram builders for WBBSE Madhyamik Mathematics PYQ papers (2017, 2018, 2019, 2020, 2022).
Complements scripts/builders/_pyq_math_common.py without modifying it.
"""
from __future__ import annotations

import math
from typing import Any

from _pyq_math_common import _circle_pt


def diag_converse_pythagoras() -> dict[str, Any]:
    """Theorem 50: Converse of Pythagoras Theorem (ΔABC and constructed right ΔDEF)."""
    return {
        "type": "geometry",
        "title": "Theorem 50: Converse of Pythagoras Theorem",
        "caption": "Given AB² + BC² = AC², construct right ΔDEF (∠E = 90°, DE = AB, EF = BC) ⇒ ΔABC ≅ ΔDEF (SSS) ⇒ ∠B = 90°",
        "viewBox": [0, 0, 440, 290],
        "polygons": [
            {"points": ["A", "B", "C"], "fill": "rgba(15,92,110,0.08)", "stroke": "primary"},
            {"points": ["D", "E", "F"], "fill": "rgba(196,69,54,0.07)", "stroke": "vermilion"},
        ],
        "points": [
            {"id": "B", "x": 58, "y": 225, "label": "B", "dx": -14, "dy": 8},
            {"id": "C", "x": 195, "y": 225, "label": "C", "dx": 14, "dy": 8},
            {"id": "A", "x": 58, "y": 82, "label": "A", "dx": -14, "dy": -10},
            {"id": "E", "x": 258, "y": 225, "label": "E", "dx": -14, "dy": 8},
            {"id": "F", "x": 395, "y": 225, "label": "F", "dx": 14, "dy": 8},
            {"id": "D", "x": 258, "y": 82, "label": "D", "dx": -14, "dy": -10},
        ],
        "segments": [
            {"from": "A", "to": "B", "thick": True, "color": "teal", "ticks": 1},
            {"from": "B", "to": "C", "thick": True, "color": "teal", "ticks": 2},
            {"from": "A", "to": "C", "thick": True, "color": "primary", "ticks": 3},
            {"from": "D", "to": "E", "thick": True, "color": "vermilion", "ticks": 1},
            {"from": "E", "to": "F", "thick": True, "color": "vermilion", "ticks": 2},
            {"from": "D", "to": "F", "thick": True, "color": "gold", "ticks": 3, "dashed": True},
        ],
        "rightAngles": [
            {"vertex": "E", "p1": "D", "p2": "F", "size": 13},
        ],
        "angleMarkers": [
            {"vertex": "B", "p1": "A", "p2": "C", "radius": 20, "label": "90°?", "color": "teal"},
        ],
        "annotations": [
            {"x": 126, "y": 265, "text": "Given: AB² + BC² = AC²", "color": "teal"},
            {"x": 326, "y": 265, "text": "Constructed: ∠E = 90°", "color": "vermilion"},
        ],
    }


def diag_circumcentre_od_perp_bc() -> dict[str, Any]:
    """2017 Q10.ii: Circumcentre O of ΔABC, OD ⊥ BC ⇒ ∠BOD = ∠BAC."""
    cx, cy, r = 220, 152, 102
    ax, ay = _circle_pt(cx, cy, r, 106)
    bx, by = _circle_pt(cx, cy, r, 215)
    cxp, cyp = _circle_pt(cx, cy, r, 325)
    dx, dy = round((bx + cxp) / 2, 1), round((by + cyp) / 2, 1)
    return {
        "type": "geometry",
        "title": "Circumcentre O with OD ⊥ BC ⇒ ∠BOD = ∠BAC",
        "caption": "ΔOBD ≅ ΔOCD (RHS) ⇒ ∠BOD = (1/2)∠BOC = ∠BAC",
        "viewBox": [0, 0, 440, 300],
        "circles": [{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        "polygons": [{"points": ["A", "B", "C"], "fill": "rgba(15,92,110,0.07)", "stroke": "primary"}],
        "points": [
            {"id": "O", "x": cx, "y": cy, "label": "O", "dx": 14, "dy": -6, "style": "center"},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": -6, "dy": -14},
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": -14, "dy": 8},
            {"id": "C", "x": cxp, "y": cyp, "label": "C", "dx": 14, "dy": 8},
            {"id": "D", "x": dx, "y": dy, "label": "D", "dx": 0, "dy": 17},
        ],
        "segments": [
            {"from": "A", "to": "B", "thick": True},
            {"from": "B", "to": "C", "thick": True},
            {"from": "A", "to": "C", "thick": True},
            {"from": "O", "to": "B", "color": "vermilion", "ticks": 1},
            {"from": "O", "to": "C", "color": "vermilion", "ticks": 1},
            {"from": "O", "to": "D", "color": "gold", "dashed": True, "thick": True},
        ],
        "rightAngles": [{"vertex": "D", "p1": "O", "p2": "C", "size": 11}],
        "angleMarkers": [
            {"vertex": "A", "p1": "B", "p2": "C", "radius": 22, "label": "θ", "color": "teal"},
            {"vertex": "O", "p1": "B", "p2": "D", "radius": 22, "label": "θ", "color": "vermilion"},
        ],
        "annotations": [
            {"x": 220, "y": 280, "text": "∠BOD = (1/2)∠BOC = ∠BAC", "color": "vermilion"},
        ],
    }


def diag_incircle_equilateral(side: float, title: str) -> dict[str, Any]:
    """Animated 5-step construction of the incircle of an equilateral triangle."""
    h = side * math.sqrt(3) / 2.0
    r_val = side / (2.0 * math.sqrt(3))
    scale = 240.0 / side
    bx, by = 100.0, 245.0
    cx, cy = round(bx + side * scale, 1), by
    ax, ay = round((bx + cx) / 2.0, 1), round(by - h * scale, 1)
    r_px = round(r_val * scale, 1)
    ix, iy = ax, round(by - r_px, 1)
    dx, dy = ax, by
    b_ext_x = round(bx + (ix - bx) * 1.45, 1)
    b_ext_y = round(by + (iy - by) * 1.45, 1)
    c_ext_x = round(cx + (ix - cx) * 1.45, 1)
    c_ext_y = round(cy + (iy - cy) * 1.45, 1)
    return {
        "type": "geometry",
        "title": title,
        "caption": f"Equilateral ΔABC with side {side:g} cm; inradius r = {side:g}/(2√3) ≈ {r_val:.2f} cm",
        "viewBox": [0, 0, 440, 300],
        "polygons": [{"points": ["A", "B", "C"], "fill": "rgba(15,92,110,0.06)", "step": 1}],
        "points": [
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": -14, "dy": 10, "step": 1},
            {"id": "C", "x": cx, "y": cy, "label": "C", "dx": 14, "dy": 10, "step": 1},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": 0, "dy": -14, "step": 1},
            {"id": "I", "x": ix, "y": iy, "label": "I", "dx": 13, "dy": -8, "style": "center", "step": 3},
            {"id": "D", "x": dx, "y": dy, "label": "D", "dx": 0, "dy": 16, "step": 4},
            {"id": "Bext", "x": b_ext_x, "y": b_ext_y, "style": "none", "step": 2},
            {"id": "Cext", "x": c_ext_x, "y": c_ext_y, "style": "none", "step": 3},
        ],
        "segments": [
            {"from": "B", "to": "C", "thick": True, "label": f"{side:g} cm", "labelOffset": [0, 18], "step": 1},
            {"from": "A", "to": "B", "thick": True, "label": f"{side:g} cm", "labelOffset": [-28, -4], "step": 1},
            {"from": "A", "to": "C", "thick": True, "label": f"{side:g} cm", "labelOffset": [28, -4], "step": 1},
            {"from": "B", "to": "Bext", "color": "gold", "dashed": True, "step": 2},
            {"from": "C", "to": "Cext", "color": "gold", "dashed": True, "step": 3},
            {"from": "I", "to": "D", "color": "vermilion", "thick": True, "label": "r", "labelOffset": [12, 0], "step": 4},
        ],
        "circles": [{"cx": ix, "cy": iy, "r": r_px, "color": "vermilion", "step": 5}],
        "rightAngles": [{"vertex": "D", "p1": "I", "p2": "C", "size": 10, "step": 4}],
        "constructionSteps": [
            {"step": 1, "title": "Construct Equilateral ΔABC", "description": rf"Draw $BC = {side:g}$ cm; with arcs of radius ${side:g}$ cm from $B$ and $C$, locate $A$ and join $AB, AC$."},
            {"step": 2, "title": "Bisect ∠ABC", "description": r"With compass, draw the internal bisector of $\angle ABC$ (making $30^\circ$ with $BC$)."},
            {"step": 3, "title": "Bisect ∠ACB to Locate Incentre I", "description": r"Draw the internal bisector of $\angle ACB$; the two bisectors intersect at the incentre $I$."},
            {"step": 4, "title": "Drop Perpendicular ID ⊥ BC", "description": rf"From $I$, drop $ID \perp BC$ to obtain the inradius $ID = r \approx {r_val:.2f}$ cm."},
            {"step": 5, "title": "Draw the Incircle", "description": r"With centre $I$ and radius $ID$, draw the circle touching all three sides $AB, BC, CA$ internally."},
        ],
    }


def diag_incircle_sas_triangle(bc: float, ab: float, angle_b: float, title: str) -> dict[str, Any]:
    """Animated 5-step construction of the incircle of ΔABC given BC, AB, and ∠ABC."""
    rad = math.radians(angle_b)
    A0 = (ab * math.cos(rad), ab * math.sin(rad))
    B0 = (0.0, 0.0)
    C0 = (bc, 0.0)
    a_len = bc
    c_len = ab
    b_len = math.hypot(A0[0] - C0[0], A0[1] - C0[1])
    perim = a_len + b_len + c_len
    s = perim / 2.0
    area = 0.5 * bc * ab * math.sin(rad)
    r_val = area / s
    ix0 = (a_len * A0[0] + b_len * B0[0] + c_len * C0[0]) / perim
    iy0 = (a_len * A0[1] + b_len * B0[1] + c_len * C0[1]) / perim

    scale = min(280.0 / bc, 185.0 / max(A0[1], 1.0))
    ox, oy = 78.0, 244.0

    def to_svg(pt: tuple[float, float]) -> tuple[float, float]:
        return round(ox + pt[0] * scale, 1), round(oy - pt[1] * scale, 1)

    A, B, C, I = to_svg(A0), to_svg(B0), to_svg(C0), to_svg((ix0, iy0))
    D = (I[0], B[1])
    r_px = round(r_val * scale, 1)
    Bext = (round(B[0] + (I[0] - B[0]) * 1.45, 1), round(B[1] + (I[1] - B[1]) * 1.45, 1))
    Cext = (round(C[0] + (I[0] - C[0]) * 1.4, 1), round(C[1] + (I[1] - C[1]) * 1.4, 1))
    return {
        "type": "geometry",
        "title": title,
        "caption": f"ΔABC with BC = {bc:g} cm, AB = {ab:g} cm, ∠B = {angle_b:g}°; inradius r ≈ {r_val:.2f} cm",
        "viewBox": [0, 0, 440, 300],
        "polygons": [{"points": ["A", "B", "C"], "fill": "rgba(15,92,110,0.06)", "step": 1}],
        "points": [
            {"id": "B", "x": B[0], "y": B[1], "label": "B", "dx": -14, "dy": 10, "step": 1},
            {"id": "C", "x": C[0], "y": C[1], "label": "C", "dx": 14, "dy": 10, "step": 1},
            {"id": "A", "x": A[0], "y": A[1], "label": "A", "dx": -4, "dy": -14, "step": 1},
            {"id": "I", "x": I[0], "y": I[1], "label": "I", "dx": 12, "dy": -10, "style": "center", "step": 3},
            {"id": "D", "x": D[0], "y": D[1], "label": "D", "dx": 0, "dy": 16, "step": 4},
            {"id": "Bext", "x": Bext[0], "y": Bext[1], "style": "none", "step": 2},
            {"id": "Cext", "x": Cext[0], "y": Cext[1], "style": "none", "step": 3},
        ],
        "segments": [
            {"from": "B", "to": "C", "thick": True, "label": f"{bc:g} cm", "labelOffset": [0, 18], "step": 1},
            {"from": "B", "to": "A", "thick": True, "label": f"{ab:g} cm", "labelOffset": [-26, -6], "step": 1},
            {"from": "A", "to": "C", "thick": True, "step": 1},
            {"from": "B", "to": "Bext", "color": "gold", "dashed": True, "step": 2},
            {"from": "C", "to": "Cext", "color": "gold", "dashed": True, "step": 3},
            {"from": "I", "to": "D", "color": "vermilion", "thick": True, "label": "r", "labelOffset": [12, 0], "step": 4},
        ],
        "circles": [{"cx": I[0], "cy": I[1], "r": r_px, "color": "vermilion", "step": 5}],
        "rightAngles": [{"vertex": "D", "p1": "I", "p2": "C", "size": 10, "step": 4}],
        "angleMarkers": [{"vertex": "B", "p1": "A", "p2": "C", "radius": 24, "label": f"{angle_b:g}°", "color": "teal", "step": 1}],
        "constructionSteps": [
            {"step": 1, "title": "Construct ΔABC", "description": rf"Draw base $BC = {bc:g}$ cm, construct $\angle ABC = {angle_b:g}^\circ$, cut $BA = {ab:g}$ cm, and join $AC$."},
            {"step": 2, "title": "Bisect ∠ABC", "description": r"With compass, draw the internal angle bisector of $\angle ABC$."},
            {"step": 3, "title": "Bisect ∠ACB to Locate Incentre I", "description": r"Draw the internal angle bisector of $\angle ACB$; its intersection with the first bisector is the incentre $I$."},
            {"step": 4, "title": "Drop Perpendicular ID ⊥ BC", "description": rf"From $I$, drop $ID \perp BC$ to measure the inradius $ID = r \approx {r_val:.2f}$ cm."},
            {"step": 5, "title": "Draw the Incircle", "description": r"With centre $I$ and radius $ID$, draw the required incircle touching $AB$, $BC$, and $CA$ internally."},
        ],
    }


def diag_circumcircle_sss(bc: float, ab: float, ac: float, title: str) -> dict[str, Any]:
    """Animated 5-step construction of circumcircle of ΔABC given all three sides BC, AB, AC."""
    # Law of cosines for angle B
    cos_b = (bc**2 + ab**2 - ac**2) / (2.0 * bc * ab)
    angle_b = math.degrees(math.acos(max(-1.0, min(1.0, cos_b))))
    from _pyq_math_common import diag_circumcircle_triangle
    spec = diag_circumcircle_triangle(bc, ab, angle_b, title)
    spec["caption"] = f"ΔABC with BC = {bc:g} cm, AB = {ab:g} cm, AC = {ac:g} cm"
    spec["constructionSteps"][0]["description"] = rf"Draw $BC = {bc:g}$ cm; with arcs of radii ${ab:g}$ cm from $B$ and ${ac:g}$ cm from $C$, locate $A$ and join $AB, AC$."
    return spec


def diag_direct_common_tangent(r1: float, r2: float, d: float, title: str) -> dict[str, Any]:
    """Animated 5-step construction of direct common tangent to circles of radii r1 > r2 at distance d."""
    scale = 265.0 / (d + r1 + r2)
    o1x, o1y = round(60.0 + r1 * scale, 1), 162.0
    o2x, o2y = round(o1x + d * scale, 1), 162.0
    r1_px = round(r1 * scale, 1)
    r2_px = round(r2 * scale, 1)
    rd_px = round((r1 - r2) * scale, 1)
    mx, my = round((o1x + o2x) / 2.0, 1), o1y
    mr = round((o2x - o1x) / 2.0, 1)
    ang = math.degrees(math.acos((r1 - r2) / d))
    px, py = _circle_pt(o1x, o1y, rd_px, ang)
    fx, fy = _circle_pt(o1x, o1y, r1_px, ang)
    gx, gy = _circle_pt(o2x, o2y, r2_px, ang)
    t_len = math.sqrt(d**2 - (r1 - r2) ** 2)
    return {
        "type": "geometry",
        "title": title,
        "caption": f"Circles (A, r₁={r1:g} cm) & (B, r₂={r2:g} cm), AB = {d:g} cm; DCT FG = √({d:g}² − {r1-r2:g}²) ≈ {t_len:.2f} cm",
        "viewBox": [0, 0, 440, 300],
        "circles": [
            {"cx": o1x, "cy": o1y, "r": r1_px, "color": "teal", "step": 1},
            {"cx": o2x, "cy": o2y, "r": r2_px, "color": "teal", "step": 1},
            {"cx": o1x, "cy": o1y, "r": rd_px, "color": "gold", "dashed": True, "step": 2},
            {"cx": mx, "cy": my, "r": mr, "color": "muted", "dashed": True, "step": 3},
        ],
        "points": [
            {"id": "A", "x": o1x, "y": o1y, "label": "A", "dx": -14, "dy": 4, "style": "center", "step": 1},
            {"id": "B", "x": o2x, "y": o2y, "label": "B", "dx": 14, "dy": 4, "style": "center", "step": 1},
            {"id": "M", "x": mx, "y": my, "label": "M", "dx": 0, "dy": 16, "style": "dot", "step": 3},
            {"id": "P", "x": px, "y": py, "label": "P", "dx": -10, "dy": -10, "step": 3},
            {"id": "F", "x": fx, "y": fy, "label": "F", "dx": -4, "dy": -14, "step": 4},
            {"id": "G", "x": gx, "y": gy, "label": "G", "dx": 8, "dy": -13, "step": 4},
        ],
        "segments": [
            {"from": "A", "to": "B", "thick": True, "label": f"{d:g} cm", "labelOffset": [0, 18], "step": 1},
            {"from": "B", "to": "P", "color": "gold", "dashed": True, "step": 3},
            {"from": "A", "to": "F", "color": "teal", "dashed": True, "step": 4},
            {"from": "B", "to": "G", "color": "teal", "dashed": True, "step": 4},
            {"from": "F", "to": "G", "color": "vermilion", "thick": True, "label": f"DCT ≈ {t_len:.2f} cm", "labelOffset": [12, -14], "step": 5},
        ],
        "rightAngles": [
            {"vertex": "P", "p1": "A", "p2": "B", "size": 10, "step": 3},
            {"vertex": "F", "p1": "A", "p2": "G", "size": 10, "step": 5},
        ],
        "constructionSteps": [
            {"step": 1, "title": "Draw Given Circles (A, r₁) and (B, r₂)", "description": rf"Draw segment $AB = {d:g}$ cm and circles of radii $r_1 = {r1:g}$ cm at $A$ and $r_2 = {r2:g}$ cm at $B$."},
            {"step": 2, "title": "Draw Concentric Circle of Radius r₁ − r₂", "description": rf"With centre $A$ and radius $r_1 - r_2 = {r1-r2:g}$ cm, draw an auxiliary inner circle."},
            {"step": 3, "title": "Draw Auxiliary Semicircle on Diameter AB", "description": r"Bisect $AB$ at $M$ and draw a circle with centre $M$ and radius $MA$, meeting the inner circle at $P$."},
            {"step": 4, "title": "Locate Points of Contact F and G", "description": r"Extend $AP$ to meet the larger circle at $F$, and draw $BG \parallel AF$ meeting the smaller circle at $G$."},
            {"step": 5, "title": "Join Direct Common Tangent FG", "description": rf"Join $FG$. Since $PGBF$ is a rectangle, $FG \perp AF$ and $FG \perp BG$; length $FG \approx {t_len:.2f}$ cm."},
        ],
    }


def diag_semicircle_right_angle() -> dict[str, Any]:
    """Theorem 37: Angle in a semicircle is a right angle."""
    cx, cy, r = 220, 178, 112
    ax, ay = cx - r, cy
    bx, by = cx + r, cy
    cxp, cyp = _circle_pt(cx, cy, r, 118)
    return {
        "type": "geometry",
        "title": "Theorem 37: Angle in a Semicircle Is a Right Angle",
        "caption": "Diameter AB subtends straight angle ∠AOB = 180° at centre O ⇒ ∠ACB = (1/2)∠AOB = 90°",
        "viewBox": [0, 0, 440, 290],
        "arcs": [{"cx": cx, "cy": cy, "r": r, "startAngle": 0, "endAngle": 180, "color": "teal"}],
        "circles": [{"cx": cx, "cy": cy, "r": r, "color": "muted", "dashed": True}],
        "polygons": [{"points": ["A", "B", "C"], "fill": "rgba(15,92,110,0.08)", "stroke": "primary"}],
        "points": [
            {"id": "O", "x": cx, "y": cy, "label": "O", "dx": 0, "dy": 18, "style": "center"},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": -14, "dy": 6},
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": 14, "dy": 6},
            {"id": "C", "x": cxp, "y": cyp, "label": "C", "dx": -8, "dy": -14},
        ],
        "segments": [
            {"from": "A", "to": "B", "thick": True, "color": "primary"},
            {"from": "A", "to": "C", "thick": True, "color": "teal"},
            {"from": "B", "to": "C", "thick": True, "color": "teal"},
            {"from": "O", "to": "C", "color": "gold", "dashed": True},
        ],
        "rightAngles": [{"vertex": "C", "p1": "A", "p2": "B", "size": 14}],
        "annotations": [
            {"x": 220, "y": 218, "text": "∠AOB = 180° ⇒ ∠ACB = 90°", "color": "vermilion"},
        ],
    }


def diag_circumscribed_quad() -> dict[str, Any]:
    """2019 Q10.i: Quadrilateral ABCD circumscribing a circle ⇒ AB + CD = BC + DA."""
    cx, cy, r = 220, 150, 74
    # 4 tangent angles around circle
    angles = [265, 355, 80, 185]
    pts_t = [_circle_pt(cx, cy, r, a) for a in angles]
    # Intersections of consecutive tangents: (n_i . X = r)
    def tangent_intersect(a1: float, a2: float) -> tuple[float, float]:
        r1, r2 = math.radians(a1), math.radians(a2)
        c1, s1 = math.cos(r1), math.sin(r1)
        c2, s2 = math.cos(r2), math.sin(r2)
        det = c1 * s2 - s1 * c2
        dx = r * (s2 - s1) / det
        dy = r * (c1 - c2) / det
        return round(cx + dx, 1), round(cy - dy, 1)

    A = tangent_intersect(185, 265)
    B = tangent_intersect(265, 355)
    C = tangent_intersect(355, 80)
    D = tangent_intersect(80, 185)
    P, Q, R, S = pts_t
    return {
        "type": "geometry",
        "title": "Circumscribed Quadrilateral: AB + CD = BC + DA",
        "caption": "Equal tangents from vertices: AP = AS, BP = BQ, CR = CQ, DR = DS",
        "viewBox": [0, 0, 440, 300],
        "circles": [{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        "polygons": [{"points": ["A", "B", "C", "D"], "fill": "rgba(15,92,110,0.06)", "stroke": "primary"}],
        "points": [
            {"id": "O", "x": cx, "y": cy, "label": "O", "dx": 0, "dy": 4, "style": "center"},
            {"id": "A", "x": A[0], "y": A[1], "label": "A", "dx": -14, "dy": 10},
            {"id": "B", "x": B[0], "y": B[1], "label": "B", "dx": 14, "dy": 10},
            {"id": "C", "x": C[0], "y": C[1], "label": "C", "dx": 14, "dy": -10},
            {"id": "D", "x": D[0], "y": D[1], "label": "D", "dx": -14, "dy": -10},
            {"id": "P", "x": P[0], "y": P[1], "label": "P", "dx": 0, "dy": 16, "style": "dot"},
            {"id": "Q", "x": Q[0], "y": Q[1], "label": "Q", "dx": 14, "dy": 0, "style": "dot"},
            {"id": "R", "x": R[0], "y": R[1], "label": "R", "dx": 0, "dy": -13, "style": "dot"},
            {"id": "S", "x": S[0], "y": S[1], "label": "S", "dx": -14, "dy": 0, "style": "dot"},
        ],
        "segments": [
            {"from": "A", "to": "B", "thick": True, "color": "vermilion"},
            {"from": "C", "to": "D", "thick": True, "color": "vermilion"},
            {"from": "B", "to": "C", "thick": True, "color": "teal"},
            {"from": "D", "to": "A", "thick": True, "color": "teal"},
        ],
        "annotations": [
            {"x": 220, "y": 284, "text": "AB + CD = (AP+PB)+(CR+RD) = (AS+DS)+(BQ+CQ) = DA + BC", "color": "vermilion"},
        ],
    }


def diag_tangent_at_point_on_circle(r_cm: float, title: str) -> dict[str, Any]:
    """Animated 5-step construction of tangent at a point A on a circle of radius r."""
    cx, cy, r_px = 220.0, 148.0, 86.0
    ax, ay = cx, cy + r_px
    return {
        "type": "geometry",
        "title": title,
        "caption": f"Circle (O, r = {r_cm:g} cm); tangent PQ constructed perpendicular to radius OA at A",
        "viewBox": [0, 0, 440, 290],
        "circles": [{"cx": cx, "cy": cy, "r": r_px, "color": "teal", "step": 1}],
        "arcs": [
            {"cx": ax, "cy": ay, "r": 36, "startAngle": 0, "endAngle": 90, "color": "gold", "dashed": True, "step": 3},
        ],
        "points": [
            {"id": "O", "x": cx, "y": cy, "label": "O", "dx": -14, "dy": -4, "style": "center", "step": 1},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": 0, "dy": 18, "step": 2},
            {"id": "P", "x": 75.0, "y": ay, "label": "P", "dx": -12, "dy": 4, "step": 5},
            {"id": "Q", "x": 365.0, "y": ay, "label": "Q", "dx": 12, "dy": 4, "step": 4},
        ],
        "segments": [
            {"from": "O", "to": "A", "thick": True, "color": "teal", "label": f"r = {r_cm:g} cm", "labelOffset": [-28, 0], "step": 2},
            {"from": "A", "to": "Q", "thick": True, "color": "vermilion", "step": 4},
            {"from": "P", "to": "A", "thick": True, "color": "vermilion", "step": 5},
        ],
        "rightAngles": [{"vertex": "A", "p1": "O", "p2": "Q", "size": 13, "step": 4}],
        "constructionSteps": [
            {"step": 1, "title": "Draw Circle (O, r)", "description": rf"With centre $O$ and radius $r = {r_cm:g}$ cm, draw the given circle."},
            {"step": 2, "title": "Mark Point A and Join Radius OA", "description": r"Take any point $A$ on the circumference and join radius $OA$."},
            {"step": 3, "title": "Construct 90° Angle at A", "description": r"With compass at $A$, draw arcs to construct a $90^\circ$ angle with $OA$ ($60^\circ, 120^\circ$ and their bisector)."},
            {"step": 4, "title": "Draw Ray AQ ⊥ OA", "description": r"Join $A$ through the $90^\circ$ intersection to draw ray $AQ \perp OA$."},
            {"step": 5, "title": "Extend Backward to P", "description": r"Extend $QA$ backwards to $P$. Then $PQ$ is the required tangent to the circle at $A$."},
        ],
    }


def diag_intersecting_circles_diameters() -> dict[str, Any]:
    """2020 Q10.i: Two circles intersect at P, Q; PA and PB are diameters ⇒ A, Q, B collinear."""
    o1x, o1y, r1 = 152, 148, 86
    o2x, o2y, r2 = 282, 148, 76
    # Intersection points of two circles
    d = o2x - o1x
    a = (r1**2 - r2**2 + d**2) / (2.0 * d)
    h = math.sqrt(max(0.0, r1**2 - a**2))
    px, py = round(o1x + a, 1), round(o1y - h, 1)
    qx, qy = round(o1x + a, 1), round(o1y + h, 1)
    # A is diametrically opposite to P in circle 1; B is diametrically opposite to P in circle 2
    ax, ay = round(2 * o1x - px, 1), round(2 * o1y - py, 1)
    bx, by = round(2 * o2x - px, 1), round(2 * o2y - py, 1)
    return {
        "type": "geometry",
        "title": "Two Intersecting Circles with Diameters PA & PB",
        "caption": "∠PQA = 90° and ∠PQB = 90° (angles in semicircles) ⇒ ∠AQB = 180° ⇒ A, Q, B collinear",
        "viewBox": [0, 0, 440, 295],
        "circles": [
            {"cx": o1x, "cy": o1y, "r": r1, "color": "teal"},
            {"cx": o2x, "cy": o2y, "r": r2, "color": "gold"},
        ],
        "points": [
            {"id": "O1", "x": o1x, "y": o1y, "label": "O₁", "dx": -14, "dy": -6, "style": "center"},
            {"id": "O2", "x": o2x, "y": o2y, "label": "O₂", "dx": 14, "dy": -6, "style": "center"},
            {"id": "P", "x": px, "y": py, "label": "P", "dx": 0, "dy": -14},
            {"id": "Q", "x": qx, "y": qy, "label": "Q", "dx": 0, "dy": 18},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": -14, "dy": 10},
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": 14, "dy": 10},
        ],
        "segments": [
            {"from": "P", "to": "A", "thick": True, "color": "teal"},
            {"from": "P", "to": "B", "thick": True, "color": "gold"},
            {"from": "P", "to": "Q", "color": "primary", "dashed": True, "thick": True},
            {"from": "A", "to": "B", "color": "vermilion", "thick": True},
        ],
        "rightAngles": [
            {"vertex": "Q", "p1": "P", "p2": "A", "size": 11},
            {"vertex": "Q", "p1": "P", "p2": "B", "size": 11},
        ],
        "annotations": [
            {"x": 220, "y": 278, "text": "∠PQA + ∠PQB = 90° + 90° = 180° ⇒ A, Q, B collinear", "color": "vermilion"},
        ],
    }


def diag_cloud_and_lake_reflection() -> dict[str, Any]:
    """2020 Q13.i: Cloud elevation α & lake reflection depression β from height h above lake."""
    return {
        "type": "geometry",
        "title": "Cloud Elevation α and Lake Reflection Depression β",
        "caption": "Observer A at height h above lake; cloud C at height H; reflection C' at depth H below lake",
        "viewBox": [0, 0, 440, 300],
        "points": [
            {"id": "L1", "x": 38, "y": 168, "style": "none"},
            {"id": "L2", "x": 402, "y": 168, "style": "none"},
            {"id": "B", "x": 86, "y": 168, "label": "B", "dx": -14, "dy": 4},
            {"id": "A", "x": 86, "y": 118, "label": "A", "dx": -14, "dy": 0},
            {"id": "M", "x": 330, "y": 168, "label": "M", "dx": 14, "dy": 4},
            {"id": "D", "x": 330, "y": 118, "label": "D", "dx": 14, "dy": 0},
            {"id": "C", "x": 330, "y": 40, "label": "C (Cloud)", "dx": 42, "dy": 4},
            {"id": "Cp", "x": 330, "y": 276, "label": "C' (Image)", "dx": 44, "dy": 4},
        ],
        "segments": [
            {"from": "L1", "to": "L2", "color": "teal", "thick": True, "label": "Lake Surface", "labelOffset": [-100, 14]},
            {"from": "A", "to": "B", "color": "primary", "thick": True, "label": "h", "labelOffset": [-14, 0]},
            {"from": "A", "to": "D", "color": "muted", "dashed": True, "label": "x", "labelOffset": [0, -10]},
            {"from": "C", "to": "Cp", "color": "teal", "dashed": True},
            {"from": "A", "to": "C", "color": "vermilion", "thick": True},
            {"from": "A", "to": "Cp", "color": "gold", "thick": True},
        ],
        "rightAngles": [
            {"vertex": "D", "p1": "A", "p2": "C", "size": 11},
        ],
        "angleMarkers": [
            {"vertex": "A", "p1": "D", "p2": "C", "radius": 32, "label": "α", "color": "vermilion"},
            {"vertex": "A", "p1": "Cp", "p2": "D", "radius": 38, "label": "β", "color": "gold"},
        ],
        "annotations": [
            {"x": 356, "y": 80, "text": "H − h", "color": "vermilion"},
            {"x": 356, "y": 222, "text": "H", "color": "gold"},
        ],
    }


def diag_chord_perp_bisector(r_label: str = "r", chord_label: str = "AB", title: str = "Theorem 32: Perpendicular from Centre Bisects Chord", caption: str = "OD ⊥ AB ⇒ ΔOAD ≅ ΔOBD (RHS) ⇒ AD = DB") -> dict[str, Any]:
    """Theorem 32 / Chord distance diagram."""
    cx, cy, r = 220, 148, 102
    ax, ay = _circle_pt(cx, cy, r, 215)
    bx, by = _circle_pt(cx, cy, r, 325)
    dx, dy = cx, ay
    return {
        "type": "geometry",
        "title": title,
        "caption": caption,
        "viewBox": [0, 0, 440, 295],
        "circles": [{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        "points": [
            {"id": "O", "x": cx, "y": cy, "label": "O", "dx": 0, "dy": -14, "style": "center"},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": -14, "dy": 8},
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": 14, "dy": 8},
            {"id": "D", "x": dx, "y": dy, "label": "D", "dx": 0, "dy": 18},
        ],
        "segments": [
            {"from": "A", "to": "D", "thick": True, "color": "primary", "ticks": 2},
            {"from": "D", "to": "B", "thick": True, "color": "primary", "ticks": 2},
            {"from": "O", "to": "A", "color": "teal", "ticks": 1, "label": r_label, "labelOffset": [-22, -6]},
            {"from": "O", "to": "B", "color": "teal", "ticks": 1},
            {"from": "O", "to": "D", "color": "vermilion", "thick": True, "dashed": True},
        ],
        "rightAngles": [{"vertex": "D", "p1": "O", "p2": "B", "size": 12}],
        "annotations": [
            {"x": 220, "y": 274, "text": f"Chord {chord_label}: AD = DB", "color": "vermilion"},
        ],
    }


def diag_secant_chords_external_angle() -> dict[str, Any]:
    """2022 Q10.ii: Chords AB and CD extended meet externally at P ⇒ ∠AOC − ∠BOD = 2∠BPC."""
    cx, cy, r = 152, 150, 88
    ax, ay = _circle_pt(cx, cy, r, 138)
    bx, by = _circle_pt(cx, cy, r, 32)
    cxp, cyp = _circle_pt(cx, cy, r, 232)
    dx, dy = _circle_pt(cx, cy, r, 338)
    # Intersection of line AB and line CD
    def line_int(p1, p2, p3, p4):
        x1, y1 = p1
        x2, y2 = p2
        x3, y3 = p3
        x4, y4 = p4
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        px = ((x1 * y2 - y1 * x2) * (x3 - x4) - (x1 - x2) * (x3 * y4 - y3 * x4)) / den
        py = ((x1 * y2 - y1 * x2) * (y3 - y4) - (y1 - y2) * (x3 * y4 - y3 * x4)) / den
        return round(px, 1), round(py, 1)

    px, py = line_int((ax, ay), (bx, by), (cxp, cyp), (dx, dy))
    return {
        "type": "geometry",
        "title": "Extended Chords AB & CD Meeting Externally at P",
        "caption": "∠AOC − ∠BOD = 2∠ADC − 2∠BAD = 2∠BPC (Exterior Angle of ΔADP)",
        "viewBox": [0, 0, 440, 295],
        "circles": [{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        "points": [
            {"id": "O", "x": cx, "y": cy, "label": "O", "dx": -14, "dy": 0, "style": "center"},
            {"id": "A", "x": ax, "y": ay, "label": "A", "dx": -12, "dy": -12},
            {"id": "B", "x": bx, "y": by, "label": "B", "dx": 8, "dy": -12},
            {"id": "C", "x": cxp, "y": cyp, "label": "C", "dx": -12, "dy": 14},
            {"id": "D", "x": dx, "y": dy, "label": "D", "dx": 8, "dy": 14},
            {"id": "P", "x": px, "y": py, "label": "P", "dx": 14, "dy": 2},
        ],
        "segments": [
            {"from": "A", "to": "P", "thick": True, "color": "primary"},
            {"from": "C", "to": "P", "thick": True, "color": "primary"},
            {"from": "O", "to": "A", "color": "vermilion", "dashed": True},
            {"from": "O", "to": "C", "color": "vermilion", "dashed": True},
            {"from": "O", "to": "B", "color": "gold", "dashed": True},
            {"from": "O", "to": "D", "color": "gold", "dashed": True},
            {"from": "A", "to": "D", "color": "teal", "dashed": True},
        ],
        "angleMarkers": [
            {"vertex": "P", "p1": "B", "p2": "D", "radius": 28, "label": "∠P", "color": "vermilion"},
            {"vertex": "O", "p1": "B", "p2": "D", "radius": 20, "color": "gold"},
        ],
        "annotations": [
            {"x": 290, "y": 272, "text": "∠AOC − ∠BOD = 2∠BPC", "color": "vermilion"},
        ],
    }


def diag_tangent_kite_pqor() -> dict[str, Any]:
    """2018 Q4.vi: Circle (O, r=5 cm), OP = 13 cm, tangents PQ & PR = 12 cm ⇒ Area(PQOR) = 60 cm²."""
    cx, cy, r = 135, 150, 74
    px, py = 355, 150
    ang = math.degrees(math.acos(5.0 / 13.0))
    qx, qy = _circle_pt(cx, cy, r, ang)
    rx, ry = _circle_pt(cx, cy, r, -ang)
    return {
        "type": "geometry",
        "title": "Tangent Quadrilateral PQOR (r = 5 cm, OP = 13 cm)",
        "caption": "Right ΔOQP & ΔORP give PQ = PR = √(13² − 5²) = 12 cm ⇒ Area(PQOR) = 2 × (1/2 × 12 × 5) = 60 cm²",
        "viewBox": [0, 0, 440, 295],
        "circles": [{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        "polygons": [{"points": ["O", "Q", "P", "R"], "fill": "rgba(196,69,54,0.08)", "stroke": "none"}],
        "points": [
            {"id": "O", "x": cx, "y": cy, "label": "O", "dx": -14, "dy": 0, "style": "center"},
            {"id": "P", "x": px, "y": py, "label": "P", "dx": 14, "dy": 0},
            {"id": "Q", "x": qx, "y": qy, "label": "Q", "dx": 4, "dy": -14},
            {"id": "R", "x": rx, "y": ry, "label": "R", "dx": 4, "dy": 16},
        ],
        "segments": [
            {"from": "O", "to": "Q", "color": "teal", "thick": True, "label": "5 cm", "labelOffset": [-18, -6]},
            {"from": "O", "to": "R", "color": "teal", "thick": True, "label": "5 cm", "labelOffset": [-18, 10]},
            {"from": "P", "to": "Q", "color": "vermilion", "thick": True, "label": "12 cm", "labelOffset": [10, -12]},
            {"from": "P", "to": "R", "color": "vermilion", "thick": True, "label": "12 cm", "labelOffset": [10, 14]},
            {"from": "O", "to": "P", "color": "gold", "dashed": True, "label": "13 cm", "labelOffset": [0, -10]},
        ],
        "rightAngles": [
            {"vertex": "Q", "p1": "O", "p2": "P", "size": 11},
            {"vertex": "R", "p1": "O", "p2": "P", "size": 11},
        ],
        "annotations": [
            {"x": 295, "y": 268, "text": "Area(PQOR) = 30 + 30 = 60 cm²", "color": "vermilion"},
        ],
    }
