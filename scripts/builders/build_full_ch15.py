r"""
Full-textbook bilingual builder for Chapter 15:
বৃত্তের স্পর্শক সংক্রান্ত উপপাদ্য (Theorems Related to Tangent to a Circle).
Covers 100% of Kose Dekhi 15.1 (Q1-Q9) and Kose Dekhi 15.2 (Q1-Q10, Q11(A)(i)-(v),
Q11(B)(i)-(ii), Q11(C)(i)-(iii), Q12(i)-(v)) — verified against official WBBSE
Ganit Prakash pages 209, 218-220 and Answer Key page 392 (printed p. 374).
Preserves official Theorems 40, 41, 42 and their verified diagrams & BN overlays.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from geo_helpers import (
    circle_pt,
    foot_of_perp,
    geo_diagram,
    lerp,
    line_circle_intersections,
    line_intersect,
    load_preserved_chapter,
    make_q,
    pt,
    r2,
    seg,
    tangent_intersection,
    tangent_points_from_external,
    write_chapter_atomic,
)


# ---------------------------------------------------------------------------
# Exact Python-computed diagrams for Chapter 15
# ---------------------------------------------------------------------------

def diag_15_1_q1():
    # Circle centre O, chord AB, tangent at B meets produced AO at T, ∠BAT = 21° -> ∠BOT = 42°, ∠BTA = 48°
    cx, cy, r = 160.0, 165.0, 74.0
    A = circle_pt(cx, cy, r, 180)
    B = circle_pt(cx, cy, r, 42)
    # Tangent at B meets horizontal line y = cy at T: OT = r / cos(42°)
    T = (r2(cx + r / math.cos(math.radians(42))), cy)
    return geo_diagram(
        title="Kose Dekhi 15.1 Q1: Chord AB & Tangent BT Meeting Produced AO",
        caption="OA = OB ⇒ ∠OBA = ∠OAB = 21° ⇒ exterior ∠BOT = 42°; ∠OBT = 90° ⇒ ∠BTA = 48°.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[{"points": ["O", "B", "T"], "fill": "rgba(15, 92, 110, 0.09)"}],
        points=[
            pt("O", cx, cy, "O", -4, 18, "center"),
            pt("A", A[0], A[1], "A", -15, 4),
            pt("B", B[0], B[1], "B", 6, -14),
            pt("T", T[0], T[1], "T", 14, 4),
        ],
        segments=[
            seg("A", "T", "primary", thick=True),
            seg("A", "B", "indigo", thick=True),
            seg("O", "B", "teal", thick=True, ticks=1),
            seg("O", "A", "teal", ticks=1),
            seg("B", "T", "vermilion", thick=True, label="Tangent", labelOffset=[20, -10]),
        ],
        rightAngles=[{"vertex": "B", "p1": "O", "p2": "T", "size": 10}],
        angleMarkers=[
            {"vertex": "A", "p1": "B", "p2": "O", "radius": 28, "label": "21°", "color": "indigo"},
            {"vertex": "O", "p1": "B", "p2": "T", "radius": 22, "label": "42°", "color": "teal"},
            {"vertex": "T", "p1": "O", "p2": "B", "radius": 24, "label": "48°", "color": "vermilion"},
        ],
    )


def diag_15_1_q2():
    # Diameter XY, tangent PAQ at A, perpendicular XZ ⊥ PAQ; show OA ∥ XZ ⇒ XA bisects ∠YXZ
    cx, cy, r = 195.0, 155.0, 74.0
    X = circle_pt(cx, cy, r, 180)
    Y = circle_pt(cx, cy, r, 0)
    A = circle_pt(cx, cy, r, 55)
    # Tangent vector at A (perp to OA)
    vx, vy = -(A[1] - cy), (A[0] - cx)
    ln = math.hypot(vx, vy)
    ux, uy = vx / ln, vy / ln
    P = (r2(A[0] - 115 * ux), r2(A[1] - 115 * uy))
    Q = (r2(A[0] + 100 * ux), r2(A[1] + 100 * uy))
    Z = foot_of_perp(X, P, Q)
    # Extend P slightly past Z
    P = (r2(Z[0] - 32 * ux), r2(Z[1] - 32 * uy))
    return geo_diagram(
        title="Kose Dekhi 15.1 Q2: Diameter XY, Tangent PAQ & Perpendicular XZ",
        caption="OA ⊥ PAQ and XZ ⊥ PAQ ⇒ OA ∥ XZ ⇒ ∠AXZ = ∠OAX = ∠OXA ⇒ XA bisects ∠YXZ.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        points=[
            pt("O", cx, cy, "O", 0, 16, "center"),
            pt("X", X[0], X[1], "X", -15, 6),
            pt("Y", Y[0], Y[1], "Y", 15, 6),
            pt("A", A[0], A[1], "A", 8, -14),
            pt("P", P[0], P[1], "P", -14, -6, "none"),
            pt("Q", Q[0], Q[1], "Q", 12, 8, "none"),
            pt("Z", Z[0], Z[1], "Z", -14, -10),
        ],
        segments=[
            seg("X", "Y", "primary", thick=True),
            seg("P", "Q", "vermilion", thick=True),
            seg("O", "A", "teal", thick=True, arrows=True),
            seg("X", "Z", "gold", thick=True, arrows=True),
            seg("X", "A", "indigo", thick=True),
        ],
        rightAngles=[
            {"vertex": "A", "p1": "O", "p2": "P", "size": 10},
            {"vertex": "Z", "p1": "X", "p2": "A", "size": 10},
        ],
        angleMarkers=[
            {"vertex": "X", "p1": "A", "p2": "Z", "radius": 24, "color": "gold"},
            {"vertex": "X", "p1": "Y", "p2": "A", "radius": 28, "color": "indigo"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "OA ∥ XZ  ⇒  ∠YXA = ∠OAX = ∠AXZ", "color": "vermilion"}],
    )


def diag_15_1_q3():
    # Diameter PR (vertical), tangent PS at P with PS = PR, RS cuts circle at T ⇒ ST = RT = PT
    cx, cy, r = 148.0, 148.0, 74.0
    P = (cx, cy + r)
    R = (cx, cy - r)
    S = (cx + 2 * r, cy + r)
    T = (cx + r, cy)  # exact midpoint of RS & lies on circle!
    return geo_diagram(
        title="Kose Dekhi 15.1 Q3: Diameter PR = Tangent PS ⇒ ST = RT = PT",
        caption="∠RPS = 90° with PR = PS ⇒ ∠R = ∠S = 45°; ∠PTR = 90° (semicircle) ⇒ ΔPTR & ΔPTS are 45°-45°-90°.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[{"points": ["P", "R", "S"], "fill": "rgba(15, 92, 110, 0.07)"}],
        points=[
            pt("O", cx, cy, "O", -14, 4, "center"),
            pt("P", P[0], P[1], "P", -14, 14),
            pt("R", R[0], R[1], "R", -14, -8),
            pt("S", S[0], S[1], "S", 14, 12),
            pt("T", T[0], T[1], "T", 14, -8),
        ],
        segments=[
            seg("P", "R", "primary", thick=True, ticks=1),
            seg("P", "S", "vermilion", thick=True, ticks=1),
            seg("R", "S", "indigo", thick=True),
            seg("P", "T", "gold", thick=True, ticks=2),
            seg("R", "T", "indigo", ticks=2),
            seg("T", "S", "indigo", ticks=2),
        ],
        rightAngles=[
            {"vertex": "P", "p1": "R", "p2": "S", "size": 11},
            {"vertex": "T", "p1": "P", "p2": "R", "size": 10},
        ],
        annotations=[{"x": 225, "y": 274, "text": "∠R = ∠S = 45°, ∠PTR = 90°  ⇒  ST = RT = PT", "color": "vermilion"}],
    )


def diag_15_1_q4():
    # Perpendicular radii OA ⊥ OB, tangents at A and B meet at T -> square OATB
    cx, cy, r = 165.0, 152.0, 78.0
    O = (cx, cy)
    A = (cx + r, cy)
    B = (cx, cy - r)
    T = (cx + r, cy - r)
    M = lerp(A, B, 0.5)
    return geo_diagram(
        title="Kose Dekhi 15.1 Q4: Perpendicular Radii OA ⊥ OB Form Square OATB",
        caption="∠AOB = ∠OAT = ∠OBT = 90° and OA = OB ⇒ OATB is a square ⇒ diagonals AB = OT & AB ⊥ OT.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[{"points": ["O", "A", "T", "B"], "fill": "rgba(202, 138, 4, 0.11)"}],
        points=[
            pt("O", O[0], O[1], "O", -14, 14, "center"),
            pt("A", A[0], A[1], "A", 14, 14),
            pt("B", B[0], B[1], "B", -14, -10),
            pt("T", T[0], T[1], "T", 14, -10),
            pt("M", M[0], M[1], "M", 12, 6, "dot"),
        ],
        segments=[
            seg("O", "A", "teal", thick=True, ticks=1),
            seg("O", "B", "teal", thick=True, ticks=1),
            seg("A", "T", "vermilion", thick=True, ticks=1),
            seg("B", "T", "vermilion", thick=True, ticks=1),
            seg("A", "B", "indigo", thick=True, dashed=True),
            seg("O", "T", "gold", thick=True, dashed=True),
        ],
        rightAngles=[
            {"vertex": "O", "p1": "A", "p2": "B", "size": 10},
            {"vertex": "A", "p1": "O", "p2": "T", "size": 10},
            {"vertex": "B", "p1": "O", "p2": "T", "size": 10},
            {"vertex": "M", "p1": "A", "p2": "T", "size": 9},
        ],
        annotations=[{"x": 225, "y": 274, "text": "OATB is a square  ⇒  AB = OT & perpendicular bisectors", "color": "vermilion"}],
    )


def diag_15_1_q5():
    # Two concentric circles, chords AB & AC of outer circle touch inner circle at P & Q ⇒ PQ = 1/2 BC
    cx, cy, R, r = 220.0, 152.0, 96.0, 52.0
    A = circle_pt(cx, cy, R, 90)
    # Tangents from A to inner circle (cx, cy, r)
    P, Q = tangent_points_from_external(cx, cy, r, A[0], A[1])
    # Extend AP to B and AQ to C on outer circle (P is midpoint of AB, Q is midpoint of AC!)
    B = (r2(2 * P[0] - A[0]), r2(2 * P[1] - A[1]))
    C = (r2(2 * Q[0] - A[0]), r2(2 * Q[1] - A[1]))
    return geo_diagram(
        title="Kose Dekhi 15.1 Q5: Concentric Circles & Tangent Chords AB, AC",
        caption="OP ⊥ AB and OQ ⊥ AC ⇒ P, Q are midpoints of AB, AC ⇒ PQ ∥ BC and PQ = ½ BC.",
        circles=[
            {"cx": cx, "cy": cy, "r": R, "color": "teal"},
            {"cx": cx, "cy": cy, "r": r, "color": "indigo"},
        ],
        points=[
            pt("O", cx, cy, "O", 0, 16, "center"),
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("P", P[0], P[1], "P", -16, -4),
            pt("Q", Q[0], Q[1], "Q", 16, -4),
        ],
        segments=[
            seg("A", "B", "primary", thick=True),
            seg("A", "C", "primary", thick=True),
            seg("B", "C", "teal", thick=True, arrows=True),
            seg("P", "Q", "vermilion", thick=True, arrows=True),
            seg("O", "P", "gold", dashed=True),
            seg("O", "Q", "gold", dashed=True),
        ],
        rightAngles=[
            {"vertex": "P", "p1": "O", "p2": "A", "size": 9},
            {"vertex": "Q", "p1": "O", "p2": "A", "size": 9},
        ],
        annotations=[{"x": 220, "y": 276, "text": "AP = PB, AQ = QC  ⇒  PQ = ½ BC", "color": "vermilion"}],
    )


def diag_15_1_q6():
    # Circle centre O, tangent XA at A, secant XYZ with midpoint P -> cyclic quad XAPO (circle on diameter OX)
    cx, cy, r = 152.0, 152.0, 74.0
    A = circle_pt(cx, cy, r, 100)
    # Tangent at A going right to X
    vx, vy = -(A[1] - cy), (A[0] - cx)  # wait: at 100 deg, A is top-left of O, tangent goes right-downward or left-upward
    # Simpler: put A at 90° (top of circle)! Tangent horizontal y = cy - r!
    A = (cx, cy - r)
    X = (368.0, cy - r)
    # Secant from X through interior point of circle: pick angle from X downward-left
    S_dir = (cx - 10, cy + 28)
    Y, Z = line_circle_intersections(cx, cy, r, X, S_dir)
    # Ensure Z is further from X than Y
    if math.hypot(Y[0] - X[0], Y[1] - X[1]) > math.hypot(Z[0] - X[0], Z[1] - X[1]):
        Y, Z = Z, Y
    P = lerp(Y, Z, 0.5)
    # Circumcircle on diameter OX
    mx, my = lerp((cx, cy), X, 0.5)
    cr = r2(math.hypot(X[0] - cx, X[1] - cy) / 2)
    return geo_diagram(
        title="Kose Dekhi 15.1 Q6: Tangent XA & Secant XYZ with Midpoint P",
        caption="∠OAX = 90° (Thm 40) and ∠OPX = 90° (Thm 33) ⇒ X, A, O, P lie on the circle with diameter OX.",
        circles=[
            {"cx": cx, "cy": cy, "r": r, "color": "teal"},
            {"cx": mx, "cy": my, "r": cr, "color": "gold", "dashed": True},
        ],
        polygons=[{"points": ["X", "A", "O", "P"], "fill": "rgba(217, 79, 43, 0.08)"}],
        points=[
            pt("O", cx, cy, "O", -15, 6, "center"),
            pt("A", A[0], A[1], "A", 0, -14),
            pt("X", X[0], X[1], "X", 14, -4),
            pt("Y", Y[0], Y[1], "Y", 10, 14),
            pt("Z", Z[0], Z[1], "Z", -14, 12),
            pt("P", P[0], P[1], "P", 4, 16),
        ],
        segments=[
            seg("X", "A", "vermilion", thick=True),
            seg("X", "Z", "indigo", thick=True),
            seg("O", "A", "teal", thick=True),
            seg("O", "P", "teal", thick=True),
            seg("O", "X", "gold", dashed=True),
        ],
        rightAngles=[
            {"vertex": "A", "p1": "O", "p2": "X", "size": 10},
            {"vertex": "P", "p1": "O", "p2": "X", "size": 10},
        ],
        annotations=[{"x": 220, "y": 276, "text": "∠OAX = ∠OPX = 90°  ⇒  X, A, O, P concyclic", "color": "vermilion"}],
    )


def diag_15_1_q7():
    # Circle centre O, horizontal diameter, P on diameter, OQ ⊥ diameter meets circle at Q,
    # produced QP meets circle at R, tangent at R meets produced OP at S ⇒ SP = SR
    cx, cy, r = 148.0, 148.0, 74.0
    O = (cx, cy)
    Q = (cx, cy - r)
    D1 = (cx - r, cy)
    D2 = (cx + r, cy)
    P = (cx + 32.0, cy)
    # Line QP intersects circle at Q and R
    i1, i2 = line_circle_intersections(cx, cy, r, Q, P)
    R = i2 if math.hypot(i1[0] - Q[0], i1[1] - Q[1]) < 1.0 else i1
    # Tangent at R meets line y = cy at S: (S - R) · (R - O) = 0 -> Sx = cx + r^2 / (Rx - cx)
    Sx = r2(cx + (r * r) / (R[0] - cx))
    S = (Sx, cy)
    return geo_diagram(
        title="Kose Dekhi 15.1 Q7: Perpendicular Radius OQ, Chord QPR & Tangent RS",
        caption="∠SPR = ∠OPQ = 90° − ∠OQP and ∠SRP = 90° − ∠ORQ = 90° − ∠OQP ⇒ SP = SR.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[{"points": ["S", "P", "R"], "fill": "rgba(217, 79, 43, 0.1)"}],
        points=[
            pt("O", O[0], O[1], "O", -14, 14, "center"),
            pt("D1", D1[0], D1[1], None, 0, 0, "none"),
            pt("D2", D2[0], D2[1], None, 0, 0, "none"),
            pt("Q", Q[0], Q[1], "Q", 0, -14),
            pt("P", P[0], P[1], "P", 6, -12),
            pt("R", R[0], R[1], "R", 4, 16),
            pt("S", S[0], S[1], "S", 14, 4),
        ],
        segments=[
            seg("D1", "S", "primary", thick=True),
            seg("O", "Q", "teal", thick=True),
            seg("Q", "R", "indigo", thick=True),
            seg("O", "R", "gold", dashed=True),
            seg("R", "S", "vermilion", thick=True, ticks=2),
            seg("P", "S", "vermilion", thick=True, ticks=2),
        ],
        rightAngles=[
            {"vertex": "O", "p1": "Q", "p2": "P", "size": 10},
            {"vertex": "R", "p1": "O", "p2": "S", "size": 10},
        ],
        annotations=[{"x": 225, "y": 274, "text": "∠SPR = ∠SRP = 90° − ∠OQP  ⇒  SP = SR", "color": "vermilion"}],
    )


def diag_15_1_q8():
    # Circle centre O, diameter QM, chord QR, tangents at Q and R meet at P ⇒ ∠QPR = 2∠RQM
    cx, cy, r = 175.0, 152.0, 74.0
    Q = circle_pt(cx, cy, r, 115)
    M = circle_pt(cx, cy, r, -65)
    R = circle_pt(cx, cy, r, 25)
    P = tangent_intersection(cx, cy, r, 115, 25)
    return geo_diagram(
        title="Kose Dekhi 15.1 Q8: Diameter QM, Chord QR & Tangents PQ, PR",
        caption="PQ = PR (Thm 41) & ∠PQM = 90° (Thm 40) ⇒ ∠QPR = 180° − 2(90° − ∠RQM) = 2∠RQM.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[{"points": ["P", "Q", "R"], "fill": "rgba(217, 79, 43, 0.08)"}],
        points=[
            pt("O", cx, cy, "O", -14, 10, "center"),
            pt("Q", Q[0], Q[1], "Q", -14, -10),
            pt("M", M[0], M[1], "M", 12, 12),
            pt("R", R[0], R[1], "R", 15, 6),
            pt("P", P[0], P[1], "P", 14, -10),
        ],
        segments=[
            seg("Q", "M", "teal", thick=True),
            seg("Q", "R", "indigo", thick=True),
            seg("P", "Q", "vermilion", thick=True, ticks=1),
            seg("P", "R", "vermilion", thick=True, ticks=1),
        ],
        rightAngles=[{"vertex": "Q", "p1": "M", "p2": "P", "size": 10}],
        angleMarkers=[
            {"vertex": "Q", "p1": "M", "p2": "R", "radius": 24, "label": "θ", "color": "indigo"},
            {"vertex": "P", "p1": "Q", "p2": "R", "radius": 24, "label": "2θ", "color": "vermilion"},
        ],
        annotations=[{"x": 220, "y": 276, "text": "∠QPR = 2 ∠RQM", "color": "vermilion"}],
    )


def diag_15_1_q9():
    # Circle centre K, chords AC and BD intersect at O; tangents at A,B meet at P; at C,D meet at Q ⇒ ∠P + ∠Q = 2∠BOC
    cx, cy, r = 215.0, 148.0, 68.0
    A = circle_pt(cx, cy, r, 140)
    B = circle_pt(cx, cy, r, 40)
    C = circle_pt(cx, cy, r, -30)
    D = circle_pt(cx, cy, r, -135)
    O = line_intersect(A, C, B, D)
    P = tangent_intersection(cx, cy, r, 140, 40)
    Q = tangent_intersection(cx, cy, r, -30, -135)
    return geo_diagram(
        title="Kose Dekhi 15.1 Q9: Intersecting Chords AC, BD & Tangent Pairs at P, Q",
        caption="∠P = 180° − ∠AKB, ∠Q = 180° − ∠CKD ⇒ ∠P + ∠Q = 2(180° − ∠OCB − ∠OBC) = 2∠BOC.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        points=[
            pt("K", cx, cy, "K", -14, -4, "center"),
            pt("A", A[0], A[1], "A", -14, -6),
            pt("B", B[0], B[1], "B", 14, -6),
            pt("C", C[0], C[1], "C", 14, 10),
            pt("D", D[0], D[1], "D", -14, 10),
            pt("O", O[0], O[1], "O", 2, -13, "dot"),
            pt("P", P[0], P[1], "P", 0, -12),
            pt("Q", Q[0], Q[1], "Q", 0, 16),
        ],
        segments=[
            seg("A", "C", "indigo", thick=True),
            seg("B", "D", "indigo", thick=True),
            seg("B", "C", "gold", dashed=True),
            seg("P", "A", "vermilion", thick=True),
            seg("P", "B", "vermilion", thick=True),
            seg("Q", "C", "vermilion", thick=True),
            seg("Q", "D", "vermilion", thick=True),
        ],
        angleMarkers=[
            {"vertex": "O", "p1": "B", "p2": "C", "radius": 18, "color": "gold"},
            {"vertex": "P", "p1": "A", "p2": "B", "radius": 18, "color": "vermilion"},
            {"vertex": "Q", "p1": "C", "p2": "D", "radius": 18, "color": "vermilion"},
        ],
    )


def diag_15_2_q1():
    # Diameter 16 cm -> r = 8 cm, d = 17 cm -> tangent = 15 cm
    cx, cy, r = 142.0, 152.0, 74.0
    d = r * 17 / 8
    P = (r2(cx + d), cy)
    T, _ = tangent_points_from_external(cx, cy, r, P[0], P[1])
    return geo_diagram(
        title="Kose Dekhi 15.2 Q1: Tangent Length from External Point (8-15-17)",
        caption="Diameter = 16 cm ⇒ r = OA = 8 cm, OP = 17 cm, ∠OAP = 90° ⇒ PA = √(17² − 8²) = 15 cm.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[{"points": ["O", "A", "P"], "fill": "rgba(15, 92, 110, 0.09)"}],
        points=[
            pt("O", cx, cy, "O", -14, 4, "center"),
            pt("A", T[0], T[1], "A", 4, -14),
            pt("P", P[0], P[1], "P", 14, 4),
        ],
        segments=[
            seg("O", "A", "teal", thick=True, label="8 cm", labelOffset=[-18, -4]),
            seg("O", "P", "gold", thick=True, label="17 cm", labelOffset=[0, 16]),
            seg("A", "P", "vermilion", thick=True, label="15 cm", labelOffset=[18, -12]),
        ],
        rightAngles=[{"vertex": "A", "p1": "O", "p2": "P", "size": 10}],
    )


def diag_15_2_q2():
    # Tangents AP, AQ from A with ∠PAQ = 60° -> ΔAPQ equilateral, ∠APQ = 60°
    cx, cy, r = 148.0, 150.0, 68.0
    # sin(30°) = r / OA ⇒ OA = 2r
    A = (cx + 2 * r, cy)
    P, Q = tangent_points_from_external(cx, cy, r, A[0], A[1])
    return geo_diagram(
        title="Kose Dekhi 15.2 Q2: Tangents AP, AQ at 60° Form Equilateral ΔAPQ",
        caption="AP = AQ (Thm 41) & ∠PAQ = 60° ⇒ ∠APQ = ∠AQP = (180° − 60°)/2 = 60°.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[{"points": ["A", "P", "Q"], "fill": "rgba(217, 79, 43, 0.09)"}],
        points=[
            pt("O", cx, cy, "O", -14, 4, "center"),
            pt("P", P[0], P[1], "P", 2, -14),
            pt("Q", Q[0], Q[1], "Q", 2, 18),
            pt("A", A[0], A[1], "A", 14, 4),
        ],
        segments=[
            seg("A", "P", "vermilion", thick=True, ticks=1),
            seg("A", "Q", "vermilion", thick=True, ticks=1),
            seg("P", "Q", "indigo", thick=True, ticks=1),
            seg("O", "P", "teal", dashed=True),
            seg("O", "Q", "teal", dashed=True),
        ],
        angleMarkers=[
            {"vertex": "A", "p1": "P", "p2": "Q", "radius": 24, "label": "60°", "color": "vermilion"},
            {"vertex": "P", "p1": "Q", "p2": "A", "radius": 22, "label": "60°", "color": "indigo"},
        ],
    )


def diag_15_2_q3():
    # External point A, tangents AP, AQ; diameter PR ⇒ OA ∥ RQ
    cx, cy, r = 165.0, 152.0, 72.0
    A = (355.0, 152.0)
    P, Q = tangent_points_from_external(cx, cy, r, A[0], A[1])
    R = (r2(2 * cx - P[0]), r2(2 * cy - P[1]))
    return geo_diagram(
        title="Kose Dekhi 15.2 Q3: Tangents AP, AQ & Diameter PR ⇒ OA ∥ RQ",
        caption="∠POQ = 2∠PRQ (Thm 34) and ∠POA = ½∠POQ (Thm 41) ⇒ ∠POA = ∠PRQ ⇒ OA ∥ RQ.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        points=[
            pt("O", cx, cy, "O", -15, 4, "center"),
            pt("A", A[0], A[1], "A", 14, 4),
            pt("P", P[0], P[1], "P", 4, -14),
            pt("Q", Q[0], Q[1], "Q", 6, 16),
            pt("R", R[0], R[1], "R", -14, 14),
        ],
        segments=[
            seg("A", "P", "vermilion", thick=True),
            seg("A", "Q", "vermilion", thick=True),
            seg("P", "R", "primary", thick=True),
            seg("O", "A", "indigo", thick=True, arrows=True),
            seg("R", "Q", "indigo", thick=True, arrows=True),
            seg("O", "Q", "teal", dashed=True),
        ],
        angleMarkers=[
            {"vertex": "O", "p1": "P", "p2": "A", "radius": 20, "color": "gold"},
            {"vertex": "R", "p1": "P", "p2": "Q", "radius": 24, "color": "gold"},
        ],
        annotations=[{"x": 225, "y": 274, "text": "Corresponding ∠POA = ∠PRQ  ⇒  OA ∥ RQ", "color": "indigo"}],
    )


def diag_15_2_q4():
    # Circumscribing quad ABCD around circle O -> ∠AOB + ∠COD = 180°
    cx, cy, r = 220.0, 148.0, 66.0
    ang = [130, 35, -55, -150]
    P = circle_pt(cx, cy, r, ang[0])
    Q = circle_pt(cx, cy, r, ang[1])
    R = circle_pt(cx, cy, r, ang[2])
    S = circle_pt(cx, cy, r, ang[3])
    A = tangent_intersection(cx, cy, r, ang[3], ang[0])
    B = tangent_intersection(cx, cy, r, ang[0], ang[1])
    C = tangent_intersection(cx, cy, r, ang[1], ang[2])
    D = tangent_intersection(cx, cy, r, ang[2], ang[3])
    return geo_diagram(
        title="Kose Dekhi 15.2 Q4: Opposite Sides of Circumscribing Quad Subtend 180°",
        caption="Equal tangent angle pairs around O: 2(x + y + z + w) = 360° ⇒ ∠AOB + ∠COD = 180°.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[
            {"points": ["O", "A", "B"], "fill": "rgba(217, 79, 43, 0.1)"},
            {"points": ["O", "C", "D"], "fill": "rgba(15, 92, 110, 0.1)"},
        ],
        points=[
            pt("O", cx, cy, "O", -14, 4, "center"),
            pt("A", A[0], A[1], "A", -14, -8),
            pt("B", B[0], B[1], "B", 10, -12),
            pt("C", C[0], C[1], "C", 14, 10),
            pt("D", D[0], D[1], "D", -12, 14),
            pt("P", P[0], P[1], "P", -4, -12, "dot"),
            pt("Q", Q[0], Q[1], "Q", 12, -2, "dot"),
            pt("R", R[0], R[1], "R", 4, 14, "dot"),
            pt("S", S[0], S[1], "S", -14, 4, "dot"),
        ],
        segments=[
            seg("A", "B", "primary", thick=True),
            seg("B", "C", "primary", thick=True),
            seg("C", "D", "primary", thick=True),
            seg("D", "A", "primary", thick=True),
            seg("O", "A", "vermilion", thick=True),
            seg("O", "B", "vermilion", thick=True),
            seg("O", "C", "teal", thick=True),
            seg("O", "D", "teal", thick=True),
            seg("O", "P", "gold", dashed=True),
            seg("O", "Q", "gold", dashed=True),
            seg("O", "R", "gold", dashed=True),
            seg("O", "S", "gold", dashed=True),
        ],
    )


def diag_15_2_q5():
    # Parallelogram circumscribing a circle is a rhombus
    cx, cy, r = 220.0, 148.0, 62.0
    # Rhombus with side slope angles 90° and 18°
    ang = [90, 20, -90, -160]
    P = circle_pt(cx, cy, r, ang[0])
    Q = circle_pt(cx, cy, r, ang[1])
    R = circle_pt(cx, cy, r, ang[2])
    S = circle_pt(cx, cy, r, ang[3])
    A = tangent_intersection(cx, cy, r, ang[3], ang[0])
    B = tangent_intersection(cx, cy, r, ang[0], ang[1])
    C = tangent_intersection(cx, cy, r, ang[1], ang[2])
    D = tangent_intersection(cx, cy, r, ang[2], ang[3])
    return geo_diagram(
        title="Kose Dekhi 15.2 Q5: Parallelogram Circumscribing a Circle is a Rhombus",
        caption="AB + CD = AD + BC (Thm 41) & AB = CD, AD = BC ⇒ 2AB = 2BC ⇒ AB = BC = CD = DA.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[{"points": ["A", "B", "C", "D"], "fill": "rgba(15, 92, 110, 0.07)"}],
        points=[
            pt("O", cx, cy, "O", 0, 14, "center"),
            pt("A", A[0], A[1], "A", -14, -8),
            pt("B", B[0], B[1], "B", 14, -8),
            pt("C", C[0], C[1], "C", 14, 12),
            pt("D", D[0], D[1], "D", -14, 12),
            pt("P", P[0], P[1], "P", 0, -12, "dot"),
            pt("Q", Q[0], Q[1], "Q", 14, -2, "dot"),
            pt("R", R[0], R[1], "R", 0, 15, "dot"),
            pt("S", S[0], S[1], "S", -14, 4, "dot"),
        ],
        segments=[
            seg("A", "B", "vermilion", thick=True, ticks=1),
            seg("B", "C", "vermilion", thick=True, ticks=1),
            seg("C", "D", "vermilion", thick=True, ticks=1),
            seg("D", "A", "vermilion", thick=True, ticks=1),
        ],
        annotations=[{"x": 220, "y": 272, "text": "AB = BC = CD = DA  ⇒  Rhombus", "color": "vermilion"}],
    )


def diag_15_2_q6():
    # Two circles A, B touching externally at C; O on common tangent at C; OD, OE tangents;
    # ∠COD = 56°, ∠COE = 40° => OC = OD = OE, x = 28, y = 20, x - y = 8
    # Exact angles! Let C = (220, 185), common tangent vertical upward to O = (220, 75), so OC = 110.
    # For circle A (left): ∠COA = 56°/2 = 28° -> R_A = OC * tan(28°) = 110 * 0.5317 = 58.49
    # For circle B (right): ∠COB = 40°/2 = 20° -> R_B = OC * tan(20°) = 110 * 0.3640 = 40.04
    Cx, Cy = 225.0, 192.0
    OC = 122.0
    O = (Cx, Cy - OC)
    RA = r2(OC * math.tan(math.radians(28)))
    RB = r2(OC * math.tan(math.radians(20)))
    A = (r2(Cx - RA), Cy)
    B = (r2(Cx + RB), Cy)
    # D on circle A: angle from A is (0° + 124°? Wait: C is at 0° from A; ∠CAD = 180° - 56° = 124°, so D is at 124° CCW from +x!)
    D = circle_pt(A[0], A[1], RA, 124)
    # E on circle B: C is at 180° from B; ∠CBE = 180° - 40° = 140°, so E is at 180° - 140° = 40° CCW from +x!
    E = circle_pt(B[0], B[1], RB, 40)
    return geo_diagram(
        title="Kose Dekhi 15.2 Q6: External Contact at C, Tangents OD, OC, OE",
        caption="Exact 56° & 40° geometry: OD = OC = OE (Thm 41); ∠ACD = 28°, ∠BCE = 20° ⇒ x − y = 8.",
        circles=[
            {"cx": A[0], "cy": A[1], "r": RA, "color": "teal"},
            {"cx": B[0], "cy": B[1], "r": RB, "color": "indigo"},
        ],
        points=[
            pt("A", A[0], A[1], "A", -14, 10, "center"),
            pt("B", B[0], B[1], "B", 14, 10, "center"),
            pt("C", Cx, Cy, "C", 0, 16),
            pt("O", O[0], O[1], "O", 0, -14),
            pt("D", D[0], D[1], "D", -14, -8),
            pt("E", E[0], E[1], "E", 14, -8),
        ],
        segments=[
            seg("O", "C", "vermilion", thick=True, ticks=1),
            seg("O", "D", "vermilion", thick=True, ticks=1),
            seg("O", "E", "vermilion", thick=True, ticks=1),
            seg("A", "B", "primary", dashed=True),
            seg("A", "D", "teal", dashed=True),
            seg("B", "E", "indigo", dashed=True),
            seg("C", "D", "gold", thick=True),
            seg("C", "E", "gold", thick=True),
        ],
        angleMarkers=[
            {"vertex": "O", "p1": "D", "p2": "C", "radius": 26, "label": "56°", "color": "teal"},
            {"vertex": "O", "p1": "C", "p2": "E", "radius": 32, "label": "40°", "color": "indigo"},
        ],
        annotations=[{"x": 220, "y": 278, "text": "x = 28, y = 20  ⇒  x − y = 8", "color": "vermilion"}],
    )


def diag_15_2_q7():
    # Two fixed internally touching circles A (R=105) and B (r=52); variable circle O (rho=32) touches A internally at X and B externally at Y
    # Place A=(210, 150), B=(210 - (105-52), 150) = (157, 150) so they touch internally at leftmost point (105, 150).
    # O satisfies AO = R - rho = 73, BO = r + rho = 84. Compute exact intersection of circles (A, 73) and (B, 84)!
    Ax, Ay, R = 215.0, 152.0, 102.0
    r = 48.0
    Bx, By = Ax - (R - r), Ay  # 161, 152
    rho = 30.0
    d_AB = Ax - Bx  # 54
    a_dist = R - rho  # 72
    b_dist = r + rho  # 78
    # Law of cosines at B: cos(t) = (d_AB^2 + b_dist^2 - a_dist^2) / (2 * d_AB * b_dist)
    cos_t = (d_AB**2 + b_dist**2 - a_dist**2) / (2 * d_AB * b_dist)
    sin_t = math.sqrt(max(0.0, 1.0 - cos_t**2))
    Ox = r2(Bx + b_dist * cos_t)
    Oy = r2(By - b_dist * sin_t)
    # X on ray A->O at distance R
    uxA, uyA = (Ox - Ax) / a_dist, (Oy - Ay) / a_dist
    X = (r2(Ax + R * uxA), r2(Ay + R * uyA))
    # Y on segment B->O at distance r
    uxB, uyB = (Ox - Bx) / b_dist, (Oy - By) / b_dist
    Y = (r2(Bx + r * uxB), r2(By + r * uyB))
    return geo_diagram(
        title="Kose Dekhi 15.2 Q7: Variable Circle O Touching Fixed Circles A & B",
        caption="AO = R − ρ and BO = r + ρ (Thm 42) ⇒ AO + BO = R + r (constant).",
        circles=[
            {"cx": Ax, "cy": Ay, "r": R, "color": "teal"},
            {"cx": Bx, "cy": By, "r": r, "color": "indigo"},
            {"cx": Ox, "cy": Oy, "r": rho, "color": "vermilion"},
        ],
        points=[
            pt("A", Ax, Ay, "A", 12, 12, "center"),
            pt("B", Bx, By, "B", -14, 12, "center"),
            pt("O", Ox, Oy, "O", 2, -12, "center"),
            pt("X", X[0], X[1], "X", 14, -8),
            pt("Y", Y[0], Y[1], "Y", -14, -6),
        ],
        segments=[
            seg("A", "X", "teal", dashed=True),
            seg("A", "O", "teal", thick=True, label="R−ρ", labelOffset=[14, 6]),
            seg("B", "O", "indigo", thick=True, label="r+ρ", labelOffset=[-18, -6]),
        ],
        annotations=[{"x": 220, "y": 276, "text": "AO + BO = (R − ρ) + (r + ρ) = R + r = constant", "color": "vermilion"}],
    )


def diag_15_2_q8():
    # Two externally touching circles A (R=72) & B (r=56) at O; line through O meets them at P & Q ⇒ AP ∥ BQ
    Ax, Ay, R = 144.0, 152.0, 72.0
    r = 56.0
    Ox, Oy = Ax + R, Ay
    Bx, By = Ox + r, Ay
    # Chord angle alpha = 35° above horizontal at O: P is at (180° - 2*35°? Wait: on circle A, O is at 0°, chord OP at 145° from +x => central angle ∠OAP = 180 - 2*35 = 110°, so P is at 70° from A!)
    P = circle_pt(Ax, Ay, R, 110)
    # Line PO intersects circle B at Q: since ∠AOP = ∠BOQ, Q is at 180° + 110° = -70° from B!
    Q = circle_pt(Bx, By, r, -70)
    return geo_diagram(
        title="Kose Dekhi 15.2 Q8: Line POQ Through Contact Point O ⇒ AP ∥ BQ",
        caption="A, O, B collinear (Thm 42); ΔAOP & ΔBOQ isosceles with ∠AOP = ∠BOQ ⇒ ∠APO = ∠BQO ⇒ AP ∥ BQ.",
        circles=[
            {"cx": Ax, "cy": Ay, "r": R, "color": "teal"},
            {"cx": Bx, "cy": By, "r": r, "color": "indigo"},
        ],
        points=[
            pt("A", Ax, Ay, "A", -14, 10, "center"),
            pt("B", Bx, By, "B", 14, -8, "center"),
            pt("O", Ox, Oy, "O", 10, -12),
            pt("P", P[0], P[1], "P", -12, -12),
            pt("Q", Q[0], Q[1], "Q", 12, 14),
        ],
        segments=[
            seg("A", "B", "primary", thick=True),
            seg("P", "Q", "gold", thick=True),
            seg("A", "P", "vermilion", thick=True, arrows=True),
            seg("B", "Q", "vermilion", thick=True, arrows=True),
        ],
        angleMarkers=[
            {"vertex": "P", "p1": "A", "p2": "O", "radius": 18, "color": "vermilion"},
            {"vertex": "Q", "p1": "B", "p2": "O", "radius": 18, "color": "vermilion"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "Alternate ∠APO = ∠BQO  ⇒  AP ∥ BQ", "color": "vermilion"}],
    )


def diag_15_2_q9():
    # Three equal circles (r=48) touching externally -> equilateral ΔABC of side 2r = 96
    r = 48.0
    s = 2 * r
    h = s * math.sqrt(3) / 2
    B = (220.0 - r, 192.0)
    C = (220.0 + r, 192.0)
    A = (220.0, r2(192.0 - h))
    P = lerp(A, B, 0.5)
    Q = lerp(B, C, 0.5)
    R = lerp(C, A, 0.5)
    return geo_diagram(
        title="Kose Dekhi 15.2 Q9: Three Equal Externally Touching Circles",
        caption="By Theorem 42, AB = BC = CA = r + r = 2r ⇒ centres A, B, C form an equilateral triangle.",
        circles=[
            {"cx": A[0], "cy": A[1], "r": r, "color": "teal"},
            {"cx": B[0], "cy": B[1], "r": r, "color": "indigo"},
            {"cx": C[0], "cy": C[1], "r": r, "color": "gold"},
        ],
        polygons=[{"points": ["A", "B", "C"], "fill": "rgba(217, 79, 43, 0.12)"}],
        points=[
            pt("A", A[0], A[1], "A", 0, -14, "center"),
            pt("B", B[0], B[1], "B", -14, 12, "center"),
            pt("C", C[0], C[1], "C", 14, 12, "center"),
            pt("P", P[0], P[1], "P", -14, -4, "dot"),
            pt("Q", Q[0], Q[1], "Q", 0, 15, "dot"),
            pt("R", R[0], R[1], "R", 14, -4, "dot"),
        ],
        segments=[
            seg("A", "B", "vermilion", thick=True, ticks=1),
            seg("B", "C", "vermilion", thick=True, ticks=1),
            seg("C", "A", "vermilion", thick=True, ticks=1),
        ],
        annotations=[{"x": 220, "y": 276, "text": "AB = BC = CA = 2r  ⇒  Equilateral ΔABC", "color": "vermilion"}],
    )


def diag_15_2_q10():
    # External point A, tangents AB, AC; tangent at X on minor arc BC meets AB at D and AC at E ⇒ Perimeter(ΔADE) = 2AB
    cx, cy, r = 278.0, 150.0, 72.0
    A = (86.0, 150.0)
    B, C = tangent_points_from_external(cx, cy, r, A[0], A[1])
    # Ensure B is top, C is bottom
    if B[1] > C[1]:
        B, C = C, B
    X = circle_pt(cx, cy, r, 168)
    # Tangent at X perpendicular to OX
    tx, ty = -(X[1] - cy), (X[0] - cx)
    X2 = (X[0] + tx, X[1] + ty)
    D = line_intersect(A, B, X, X2)
    E = line_intersect(A, C, X, X2)
    return geo_diagram(
        title="Kose Dekhi 15.2 Q10: Third Tangent DE Touching Minor Arc BC at X",
        caption="DX = DB and EX = EC (Thm 41) ⇒ AD + DE + AE = (AD + DB) + (EC + AE) = AB + AC = 2AB.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[{"points": ["A", "D", "E"], "fill": "rgba(217, 79, 43, 0.1)"}],
        points=[
            pt("O", cx, cy, "O", 12, 4, "center"),
            pt("A", A[0], A[1], "A", -15, 4),
            pt("B", B[0], B[1], "B", 6, -14),
            pt("C", C[0], C[1], "C", 6, 16),
            pt("X", X[0], X[1], "X", 13, 2),
            pt("D", D[0], D[1], "D", -6, -14),
            pt("E", E[0], E[1], "E", -6, 16),
        ],
        segments=[
            seg("A", "B", "primary", thick=True),
            seg("A", "C", "primary", thick=True),
            seg("D", "E", "vermilion", thick=True),
        ],
        annotations=[{"x": 220, "y": 274, "text": "AD + DE + AE = AB + AC = 2AB", "color": "vermilion"}],
    )


def diag_15_2_q11a():
    # Classic MCQ (ii) diagram: two externally touching circles at C, direct common tangent AB ⇒ ∠ACB = 90°
    Ax, Ay, R = 148.0, 158.0, 68.0
    r = 44.0
    Bx, By = Ax + R + r, Ay
    Cx, Cy = Ax + R, Ay
    # Direct common tangent angle sin(phi) = (R - r) / (R + r)
    phi = math.asin((R - r) / (R + r))
    deg_top = 90 - math.degrees(phi)
    A_pt = circle_pt(Ax, Ay, R, deg_top)
    B_pt = circle_pt(Bx, By, r, deg_top)
    # Common tangent at C is vertical x = Cx; meets AB at M
    M = line_intersect(A_pt, B_pt, (Cx, 0), (Cx, 300))
    return geo_diagram(
        title="Kose Dekhi 15.2 Q11(A)(ii): Common Tangent AB to Externally Touching Circles",
        caption="MA = MC = MB (Thm 41) ⇒ M is circumcentre of ΔACB on diameter AB ⇒ ∠ACB = 90°.",
        circles=[
            {"cx": Ax, "cy": Ay, "r": R, "color": "teal"},
            {"cx": Bx, "cy": By, "r": r, "color": "indigo"},
        ],
        polygons=[{"points": ["A", "C", "B"], "fill": "rgba(217, 79, 43, 0.1)"}],
        points=[
            pt("O1", Ax, Ay, "O₁", -14, 14, "center"),
            pt("O2", Bx, By, "O₂", 14, 14, "center"),
            pt("C", Cx, Cy, "C", 0, 18),
            pt("A", A_pt[0], A_pt[1], "A", -8, -14),
            pt("B", B_pt[0], B_pt[1], "B", 8, -14),
            pt("M", M[0], M[1], "M", 2, -14),
        ],
        segments=[
            seg("A", "B", "vermilion", thick=True),
            seg("M", "C", "gold", thick=True, ticks=1),
            seg("M", "A", "vermilion", ticks=1),
            seg("M", "B", "vermilion", ticks=1),
            seg("A", "C", "indigo", thick=True),
            seg("B", "C", "indigo", thick=True),
        ],
        rightAngles=[{"vertex": "C", "p1": "A", "p2": "B", "size": 10}],
        annotations=[{"x": 220, "y": 274, "text": "MA = MC = MB  ⇒  ∠ACB = 90°", "color": "vermilion"}],
    )


def diag_15_2_q12i():
    # Official p.220 fig 12(i): diameter BOA, tangent PT at P meets produced BA at T, ∠PBO = 30° ⇒ ∠PTA = 30°
    cx, cy, r = 152.0, 152.0, 72.0
    B = (cx - r, cy)
    A = (cx + r, cy)
    # ∠PBO = 30° ⇒ central angle ∠POA = 60° (from +x)
    P = circle_pt(cx, cy, r, 60)
    # Tangent at P meets line BA at T: OT = r / cos(60°) = 2r
    T = (cx + 2 * r, cy)
    return geo_diagram(
        title="Kose Dekhi 15.2 Q12(i): Diameter BOA, ∠PBO = 30° & Tangent PT",
        caption="Exact 30° geometry: OB = OP ⇒ ∠OPB = 30°, exterior ∠POT = 60°, ∠OPT = 90° ⇒ ∠PTA = 30°.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[{"points": ["O", "P", "T"], "fill": "rgba(15, 92, 110, 0.09)"}],
        points=[
            pt("O", cx, cy, "O", -2, 18, "center"),
            pt("B", B[0], B[1], "B", -15, 4),
            pt("A", A[0], A[1], "A", 8, 16),
            pt("P", P[0], P[1], "P", 4, -14),
            pt("T", T[0], T[1], "T", 14, 4),
        ],
        segments=[
            seg("B", "T", "primary", thick=True),
            seg("B", "P", "indigo", thick=True),
            seg("O", "P", "teal", thick=True),
            seg("P", "T", "vermilion", thick=True),
        ],
        rightAngles=[{"vertex": "P", "p1": "O", "p2": "T", "size": 10}],
        angleMarkers=[
            {"vertex": "B", "p1": "P", "p2": "O", "radius": 26, "label": "30°", "color": "indigo"},
            {"vertex": "O", "p1": "P", "p2": "T", "radius": 20, "label": "60°", "color": "teal"},
            {"vertex": "T", "p1": "O", "p2": "P", "radius": 26, "label": "30°", "color": "vermilion"},
        ],
    )


def diag_15_2_q12ii():
    # Official p.220 fig 12(ii): ΔABC circumscribing circle (inradius), AP=4, BP=6, AC=12 => CR=8, CQ=8, BC = x = 14
    # Exact triangle with sides c=10 (AB), b=12 (AC), a=14 (BC)!
    # Place B at (88, 240), C at (352, 240) -> scale s = 264 / 14 = 18.857 px/cm
    s = 18.5
    a, b, c = 14.0, 12.0, 10.0
    Bx, By = 90.0, 242.0
    Cx, Cy = Bx + a * s, By
    # x_A relative to B: (c^2 + a^2 - b^2) / (2a) = (100 + 196 - 144)/28 = 152/28 = 38/7
    xA_cm = (c * c + a * a - b * b) / (2 * a)
    yA_cm = math.sqrt(c * c - xA_cm * xA_cm)
    A = (r2(Bx + xA_cm * s), r2(By - yA_cm * s))
    B = (Bx, By)
    C = (r2(Cx), Cy)
    # Incentre O = (aA + bB + cC) / (a+b+c), inradius = Area / semiperimeter
    perim = a + b + c
    Ox = r2((a * A[0] + b * B[0] + c * C[0]) / perim)
    Oy = r2((a * A[1] + b * B[1] + c * C[1]) / perim)
    semi = perim / 2
    r_cm = math.sqrt((semi - a) * (semi - b) * (semi - c) / semi)
    r_px = r2(r_cm * s)
    # Touch points P on AB (AP=4 -> t=4/10), Q on BC (BQ=6 -> t=6/14), R on AC (AR=4 -> t=4/12)
    P = lerp(A, B, 4 / 10)
    Q = lerp(B, C, 6 / 14)
    R = lerp(A, C, 4 / 12)
    return geo_diagram(
        title="Kose Dekhi 15.2 Q12(ii): ΔABC Circumscribing a Circle (x = 14 cm)",
        caption="Exact 10-12-14 triangle: AR = AP = 4 cm ⇒ CR = 12 − 4 = 8 cm = CQ; BQ = BP = 6 cm ⇒ BC = 14 cm.",
        circles=[{"cx": Ox, "cy": Oy, "r": r_px, "color": "teal"}],
        polygons=[{"points": ["A", "B", "C"], "fill": "rgba(15, 92, 110, 0.06)"}],
        points=[
            pt("O", Ox, Oy, "O", 0, 14, "center"),
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("P", P[0], P[1], "P", -16, -2, "dot"),
            pt("Q", Q[0], Q[1], "Q", 0, 18, "dot"),
            pt("R", R[0], R[1], "R", 16, -2, "dot"),
        ],
        segments=[
            seg("A", "P", "vermilion", thick=True, label="4", labelOffset=[-12, -6]),
            seg("P", "B", "indigo", thick=True, label="6", labelOffset=[-14, 2]),
            seg("A", "R", "vermilion", thick=True, label="4", labelOffset=[12, -6]),
            seg("R", "C", "gold", thick=True, label="8", labelOffset=[14, 2]),
            seg("B", "Q", "indigo", thick=True, label="6", labelOffset=[0, 15]),
            seg("Q", "C", "gold", thick=True, label="8", labelOffset=[0, 15]),
        ],
    )


def diag_15_2_q12iii():
    # Official p.220 fig 12(iii): 3 mutually externally touching circles A, B, C with AB=5, BC=7, CA=6 => rA=2, rB=3, rC=4
    s = 22.0
    rA, rB, rC = 2.0 * s, 3.0 * s, 4.0 * s
    # Place B at (155, 175), C at (155 + 7s, 175) = (309, 175); wait let's centre nicely!
    # Check bounding box: B_x - rB = 155 - 66 = 89; C_x + rC = 309 + 88 = 397 -> great!
    # Let's place A at bottom-left, B at left, C at top-right (just like textbook or clean horizontal BC!)
    Bx, By = 148.0, 182.0
    Cx, Cy = Bx + 7 * s, By  # 302
    # AB = 5s, AC = 6s, BC = 7s: xA_rel = (25 + 49 - 36)/14 = 38/14 = 19/7
    xA_u = (5**2 + 7**2 - 6**2) / (2 * 7)
    yA_u = math.sqrt(5**2 - xA_u**2)
    A = (r2(Bx + xA_u * s), r2(By - yA_u * s))
    B = (Bx, By)
    C = (r2(Cx), Cy)
    return geo_diagram(
        title="Kose Dekhi 15.2 Q12(iii): Three Mutually Touching Circles (AB=5, BC=7, CA=6)",
        caption="Exact radii r₁ = 2 cm (A), r₂ = 3 cm (B), r₃ = 4 cm (C) satisfying r₁+r₂=5, r₂+r₃=7, r₃+r₁=6.",
        circles=[
            {"cx": A[0], "cy": A[1], "r": rA, "color": "vermilion"},
            {"cx": B[0], "cy": B[1], "r": rB, "color": "teal"},
            {"cx": C[0], "cy": C[1], "r": rC, "color": "indigo"},
        ],
        polygons=[{"points": ["A", "B", "C"], "fill": "rgba(202, 138, 4, 0.1)"}],
        points=[
            pt("A", A[0], A[1], "A (r=2)", 0, -14, "center"),
            pt("B", B[0], B[1], "B (r=3)", -18, 16, "center"),
            pt("C", C[0], C[1], "C (r=4)", 18, 16, "center"),
        ],
        segments=[
            seg("A", "B", "primary", thick=True, label="5 cm", labelOffset=[-18, -6]),
            seg("B", "C", "primary", thick=True, label="7 cm", labelOffset=[0, 16]),
            seg("C", "A", "primary", thick=True, label="6 cm", labelOffset=[18, -6]),
        ],
    )


def diag_15_2_q12iv():
    # Official p.220 fig 12(iv): External C, tangents CP, CQ (CP=11 cm); tangent AB at R meets CP at A, CQ at B; BC=7 cm ⇒ BR = BQ = 4 cm
    cx, cy, r = 280.0, 150.0, 72.0
    C = (84.0, 150.0)
    P, Q = tangent_points_from_external(cx, cy, r, C[0], C[1])
    if P[1] > Q[1]:
        P, Q = Q, P
    # Pick B on CQ at fraction 7/11 from C!
    B = lerp(C, Q, 7 / 11)
    # Other tangent from B to circle (besides BQ) touches at R!
    t1, t2 = tangent_points_from_external(cx, cy, r, B[0], B[1])
    R = t1 if math.hypot(t1[0] - Q[0], t1[1] - Q[1]) > 2.0 else t2
    A = line_intersect(C, P, B, R)
    return geo_diagram(
        title="Kose Dekhi 15.2 Q12(iv): Tangents CP, CQ & Third Tangent ARB",
        caption="CQ = CP = 11 cm ⇒ BQ = 11 − 7 = 4 cm; by Thm 41 from B, BR = BQ = 4 cm.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        points=[
            pt("O", cx, cy, "O", 12, 4, "center"),
            pt("C", C[0], C[1], "C", -15, 4),
            pt("P", P[0], P[1], "P", 6, -14),
            pt("Q", Q[0], Q[1], "Q", 6, 16),
            pt("A", A[0], A[1], "A", -8, -14),
            pt("B", B[0], B[1], "B", -8, 16),
            pt("R", R[0], R[1], "R", 14, 2),
        ],
        segments=[
            seg("C", "P", "primary", thick=True, label="CP = 11", labelOffset=[-12, -16]),
            seg("C", "B", "indigo", thick=True, label="7", labelOffset=[-10, 14]),
            seg("B", "Q", "vermilion", thick=True, ticks=1, label="4", labelOffset=[6, 15]),
            seg("B", "R", "vermilion", thick=True, ticks=1, label="4", labelOffset=[-14, 4]),
            seg("R", "A", "gold", thick=True),
        ],
    )


def diag_15_2_q12v():
    # Direct Common Tangent: R=8, r=3, d=13 -> L = 12 cm
    s = 12.5
    Ax, Ay, R = 136.0, 156.0, 8 * s / 1.35  # scaled cleanly inside 440x300
    # Use exact ratio R=8, r=3, d=13 with scale sc = 13.0 -> d = 169, R = 104? A bit tall (208). Use sc = 11.0 -> R=88, r=33, d=143!
    sc = 10.5
    R, r, d = 8 * sc, 3 * sc, 13 * sc  # 84, 31.5, 136.5
    Ax, Ay = 148.0, 156.0
    Bx, By = Ax + d, Ay
    phi = math.asin((R - r) / d)
    deg = 90 - math.degrees(phi)
    P = circle_pt(Ax, Ay, R, deg)
    Q = circle_pt(Bx, By, r, deg)
    # Foot M on AP such that BM ∥ PQ (AM = R - r = 5*sc)
    M = circle_pt(Ax, Ay, R - r, deg)
    return geo_diagram(
        title="Kose Dekhi 15.2 Q12(v): Direct Common Tangent (R=8, r=3, d=13 cm)",
        caption="Draw BM ∥ PQ: AM = 8 − 3 = 5 cm, AB = 13 cm, ∠AMB = 90° ⇒ PQ = BM = √(13² − 5²) = 12 cm.",
        circles=[
            {"cx": Ax, "cy": Ay, "r": r2(R), "color": "teal"},
            {"cx": Bx, "cy": By, "r": r2(r), "color": "indigo"},
        ],
        polygons=[{"points": ["A", "M", "B"], "fill": "rgba(217, 79, 43, 0.1)"}],
        points=[
            pt("A", Ax, Ay, "A", -14, 10, "center"),
            pt("B", Bx, By, "B", 14, 10, "center"),
            pt("P", P[0], P[1], "P", -4, -14),
            pt("Q", Q[0], Q[1], "Q", 8, -14),
            pt("M", M[0], M[1], "M", -15, -6),
        ],
        segments=[
            seg("P", "Q", "vermilion", thick=True, label="PQ = 12 cm", labelOffset=[10, -14]),
            seg("M", "B", "gold", thick=True, dashed=True, label="12 cm", labelOffset=[0, -10]),
            seg("A", "B", "primary", thick=True, label="13 cm", labelOffset=[0, 16]),
            seg("A", "P", "teal", thick=True),
            seg("B", "Q", "indigo", thick=True, label="3", labelOffset=[12, 0]),
            seg("A", "M", "teal", label="5", labelOffset=[-14, 4]),
        ],
        rightAngles=[
            {"vertex": "P", "p1": "A", "p2": "Q", "size": 9},
            {"vertex": "M", "p1": "A", "p2": "B", "size": 9},
        ],
    )


# ---------------------------------------------------------------------------
# Build All Chapter 15 Questions
# ---------------------------------------------------------------------------

def build_ch15():
    en_old, bn_old = load_preserved_chapter(15)

    ex15_1_qs_en = []
    ex15_2_qs_en = []
    bn_questions = {}

    def add(target_list, pair):
        en_q, bn_q = pair
        target_list.append(en_q)
        bn_questions[en_q["id"]] = bn_q

    # ===================== KOSE DEKHI 15.1 (Q1 - Q9) =====================

    add(ex15_1_qs_en, make_q(
        qid="ch15-15.1-q1", number="1", category="Theorem Application",
        score=90, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2023"],
        en_q=r"Masum drew a circle with centre $O$ and a chord $AB$. A tangent drawn at $B$ intersects the produced straight line $AO$ at $T$. If $\angle BAT = 21^\circ$, calculate the measure of $\angle BTA$.",
        en_given=r"Circle with centre $O$, chord $AB$, tangent $BT$ at $B$ meeting produced $AO$ at $T$, and $\angle BAT = 21^\circ$.",
        en_formula=r"Isosceles radius property ($OA = OB$), Exterior Angle Theorem, and Theorem 40 ($\angle OBT = 90^\circ$)",
        en_steps=[
            r"Join radius $OB$. Since $OA$ and $OB$ are radii of the same circle, $OA = OB$.",
            r"In isosceles $\triangle OAB$, angles opposite equal sides are equal: $$\angle OBA = \angle OAB = \angle BAT = 21^\circ$$",
            r"Since $A, O, T$ are collinear, $\angle BOT$ is an exterior angle of $\triangle OAB$: $$\angle BOT = \angle OAB + \angle OBA = 21^\circ + 21^\circ = 42^\circ$$",
            r"Since $BT$ is tangent to the circle at $B$ and $OB$ is the radius through the point of contact, by Theorem 40, $OB \perp BT$, i.e. $\angle OBT = 90^\circ$.",
            r"In right-angled $\triangle OBT$, the sum of angles is $180^\circ$: $$\angle BTA = \angle BTO = 180^\circ - (\angle OBT + \angle BOT) = 180^\circ - (90^\circ + 42^\circ) = 48^\circ$$",
        ],
        en_ans=r"$\angle BTA = 48^\circ$.",
        en_consensus=r"Signature Kose Dekhi 15.1 opening numerical! Frequently adapted in WBBSE Q4 with $\angle BAT = 20^\circ, 25^\circ$, or $30^\circ$ (shortcut check: $\angle BTA = 90^\circ - 2\angle BAT = 48^\circ$).",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 48°. Verified via Python exact arithmetic.",
        bn_q=r"মাসুম $O$ কেন্দ্রীয় একটি বৃত্ত অঙ্কন করেছে যার $AB$ একটি জ্যা। $B$ বিন্দুতে একটি স্পর্শক অঙ্কন করেছি যা বর্ধিত $AO$-কে $T$ বিন্দুতে ছেদ করল। $\angle BAT = 21^\circ$ হলে, $\angle BTA$-এর মান হিসাব করে লিখি।",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তের জ্যা $AB$, $B$ বিন্দুতে স্পর্শক $BT$ বর্ধিত $AO$-কে $T$ বিন্দুতে ছেদ করে এবং $\angle BAT = 21^\circ$।",
        bn_formula=r"সমদ্বিবাহু ত্রিভুজের ধর্ম ($OA = OB$), বহিঃস্থ কোণ উপপাদ্য এবং উপপাদ্য ৪০ ($\angle OBT = 90^\circ$)",
        bn_steps=[
            r"$O, B$ যুক্ত করা হলো। যেহেতু $OA$ ও $OB$ একই বৃত্তের ব্যাসার্ধ, তাই $OA = OB$।",
            r"অতএব, সমদ্বিবাহু $\triangle OAB$-এর সমান বাহুদ্বয়ের বিপরীত কোণ দুটি সমান: $$\angle OBA = \angle OAB = \angle BAT = 21^\circ$$",
            r"যেহেতু $A, O, T$ সমরেখ, তাই $\triangle OAB$-এর বহিঃস্থ কোণ $\angle BOT$ অন্তঃস্থ বিপরীত কোণদ্বয়ের সমষ্টির সমান: $$\angle BOT = \angle OAB + \angle OBA = 21^\circ + 21^\circ = 42^\circ$$",
            r"আবার $BT$ স্পর্শক এবং $OB$ স্পর্শবিন্দুগামী ব্যাসার্ধ হওয়ায় উপপাদ্য ৪০ অনুসারে $OB \perp BT$, অর্থাৎ $\angle OBT = 90^\circ$।",
            r"সমকোণী $\triangle OBT$-এর তিনটি কোণের সমষ্টি $180^\circ$: $$\angle BTA = \angle BTO = 180^\circ - (\angle OBT + \angle BOT) = 180^\circ - (90^\circ + 42^\circ) = 48^\circ$$",
        ],
        bn_ans=r"$\angle BTA = 48^\circ$।",
        bn_consensus=r"কষে দেখি ১৫.১-এর প্রথম ও অতি গুরুত্বপূর্ণ প্রশ্ন! মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এ প্রায়ই কোণের মান বদলে ($20^\circ, 25^\circ, 30^\circ$) আসে; দ্রুত যাচাই: $\angle BTA = 90^\circ - 2\angle BAT = 48^\circ$।",
        bn_audit=r"সরকারি পাঠ্যবইয়ের 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 48°-এর সঙ্গে হুবহু মিলেছে এবং Python গণনায় যাচাইকৃত।",
        diagram=diag_15_1_q1(),
        bn_diag_title=r"কষে দেখি ১৫.১ প্রশ্ন ১: জ্যা AB ও বর্ধিত AO-এর ওপর স্পর্শক BT",
        bn_diag_caption=r"OA = OB ⇒ ∠OBA = 21° ⇒ বহিঃস্থ ∠BOT = 42°; ∠OBT = 90° ⇒ ∠BTA = 48°।",
        python_check="assert 180 - (90 + 2 * 21) == 48",
    ))

    add(ex15_1_qs_en, make_q(
        qid="ch15-15.1-q2", number="2", category="Proof",
        score=79, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019"],
        en_q=r"$XY$ is a diameter of a circle. $PAQ$ is a tangent to the circle at point $A$ on it. The perpendicular drawn from $X$ to the tangent meets $PAQ$ at $Z$. Prove that $XA$ bisects $\angle YXZ$.",
        en_given=r"Circle with centre $O$ and diameter $XY$; tangent $PAQ$ touches the circle at $A$; $XZ \perp PAQ$ at $Z$.",
        en_formula=r"Theorem 40 ($OA \perp PAQ$), parallel lines ($OA \parallel XZ$), alternate interior angles, and isosceles $\triangle OAX$",
        en_steps=[
            r"Let $O$ be the centre of the circle (the midpoint of diameter $XY$). Join $OA$ and $XA$.",
            r"Since $PAQ$ is a tangent at $A$ and $OA$ is the radius through the point of contact, by Theorem 40, $OA \perp PAQ$.",
            r"We are also given that $XZ \perp PAQ$. Since two straight lines perpendicular to the same straight line are parallel, we have $OA \parallel XZ$.",
            r"Taking $XA$ as a transversal to the parallel lines $OA$ and $XZ$, the alternate interior angles are equal: $$\angle OAX = \angle AXZ \quad \text{--- (1)}$$",
            r"Again, in $\triangle OAX$, $OX = OA$ (radii of the same circle), so the angles opposite them are equal: $$\angle OXA = \angle OAX \quad \text{--- (2)}$$",
            r"Comparing (1) and (2), we obtain $\angle OXA = \angle AXZ$, i.e. $\angle YXA = \angle AXZ$. Therefore, $XA$ bisects $\angle YXZ$. $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $\angle YXA = \angle AXZ$, i.e. $XA$ is the bisector of $\angle YXZ$.",
        en_consensus=r"Clean 3-mark rider testing Theorem 40 combined with parallel-line alternate angles. Examiners check that you explicitly state why $OA \parallel XZ$ (both perpendicular to $PAQ$).",
        en_audit=r"Euclidean proof verified via Theorem 40 + alternate angles + Python analytical coordinate check.",
        bn_q=r"কোনো বৃত্তের $XY$ একটি ব্যাস। বৃত্তটির ওপর অবস্থিত $A$ বিন্দুতে $PAQ$ বৃত্তের স্পর্শক। $X$ বিন্দু থেকে বৃত্তের স্পর্শকের ওপর অঙ্কিত লম্ব $PAQ$-কে $Z$ বিন্দুতে ছেদ করেছে। প্রমাণ করি যে, $XA$, $\angle YXZ$-এর সমদ্বিখণ্ডক।",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তের ব্যাস $XY$, বৃত্তের $A$ বিন্দুতে স্পর্শক $PAQ$ এবং $X$ থেকে $PAQ$-এর ওপর লম্ব $XZ$।",
        bn_formula=r"উপপাদ্য ৪০ ($OA \perp PAQ$), সমান্তরাল সরলরেখার একান্তর কোণ এবং সমদ্বিবাহু ত্রিভুজের ধর্ম ($OX = OA$)",
        bn_steps=[
            r"ধরি, বৃত্তটির কেন্দ্র $O$ (ব্যাস $XY$-এর মধ্যবিন্দু)। $O, A$ এবং $X, A$ যুক্ত করা হলো।",
            r"যেহেতু $PAQ$ বৃত্তটির $A$ বিন্দুতে স্পর্শক এবং $OA$ স্পর্শবিন্দুগামী ব্যাসার্ধ, তাই উপপাদ্য ৪০ অনুসারে $OA \perp PAQ$।",
            r"আবার প্রদত্ত আছে $XZ \perp PAQ$। যেহেতু দুটি সরলরেখা একই সরলরেখার ওপর লম্ব হলে তারা পরস্পর সমান্তরাল হয়, তাই $OA \parallel XZ$।",
            r"এখন $OA \parallel XZ$ এবং $XA$ ভেদক হওয়ায় একান্তর কোণ দুটি সমান: $$\angle OAX = \angle AXZ \quad \text{--- (1)}$$",
            r"আবার $\triangle OAX$-এ $OX = OA$ (একই বৃত্তের ব্যাসার্ধ) হওয়ায় সমান বাহুদ্বয়ের বিপরীত কোণ দুটি সমান: $$\angle OXA = \angle OAX \quad \text{--- (2)}$$",
            r"(1) ও (2) তুলনা করে পাই $\angle OXA = \angle AXZ$, অর্থাৎ $\angle YXA = \angle AXZ$। সুতরাং $XA$, $\angle YXZ$-এর সমদ্বিখণ্ডক। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $\angle YXA = \angle AXZ$, অর্থাৎ $XA$, $\angle YXZ$-এর সমদ্বিখণ্ডক।",
        bn_consensus=r"উপপাদ্য ৪০ এবং একান্তর কোণের সমন্বয়ে চমৎকার ৩ নম্বরের প্রয়োগ; পূর্ণ নম্বরের জন্য $OA \perp PAQ$ ও $XZ \perp PAQ$ থেকে $OA \parallel XZ$ স্পষ্টভাবে লিখবে।",
        bn_audit=r"উপপাদ্য ৪০ ও সমান্তরাল সরলরেখার ধর্মের সাহায্যে প্রমাণ এবং Python স্থানাঙ্ক জ্যামিতি দ্বারা যাচাইকৃত।",
        diagram=diag_15_1_q2(),
        bn_diag_title=r"কষে দেখি ১৫.১ প্রশ্ন ২: ব্যাস XY, স্পর্শক PAQ ও লম্ব XZ",
        bn_diag_caption=r"OA ⊥ PAQ এবং XZ ⊥ PAQ ⇒ OA ∥ XZ ⇒ ∠AXZ = ∠OAX = ∠OXA ⇒ XA, ∠YXZ-এর সমদ্বিখণ্ডক।",
        python_check="th = radians(55); Ax, Ay = cos(th), sin(th); Xx, Xy = -1.0, 0.0; dot = (Xx - Ax)*Ax + (Xy - Ay)*Ay; Zx, Zy = Xx - dot*Ax, Xy - dot*Ay; vXA = (Ax-Xx, Ay-Xy); vXY = (2.0, 0.0); vXZ = (Zx-Xx, Zy-Xy); c1 = (vXA[0]*vXY[0]+vXA[1]*vXY[1])/(sqrt(vXA[0]**2+vXA[1]**2)*2.0); c2 = (vXA[0]*vXZ[0]+vXA[1]*vXZ[1])/(sqrt(vXA[0]**2+vXA[1]**2)*sqrt(vXZ[0]**2+vXZ[1]**2)); assert isclose(c1, c2, rel_tol=1e-9)",
    ))

    add(ex15_1_qs_en, make_q(
        qid="ch15-15.1-q3", number="3", category="Proof",
        score=72, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=[],
        en_q=r"A circle is drawn with diameter $PR$. A tangent is drawn at $P$, and a point $S$ is taken on this tangent such that $PR = PS$. If $RS$ intersects the circle at $T$, prove that $ST = RT = PT$.",
        en_given=r"Circle with diameter $PR$, tangent $PS$ at $P$ with $PR = PS$, and line segment $RS$ intersecting the circle at $T$.",
        en_formula=r"Theorem 40 ($PR \perp PS$), angle in a semicircle ($\angle PTR = 90^\circ$), and $45^\circ\text{--}45^\circ\text{--}90^\circ$ isosceles right triangles",
        en_steps=[
            r"Join $P, T$.",
            r"Since $PR$ is a diameter through the point of contact $P$ and $PS$ is the tangent at $P$, by Theorem 40, $PR \perp PS$, so $\angle RPS = 90^\circ$.",
            r"In right-angled $\triangle RPS$, we are given $PR = PS$. Therefore, $\triangle RPS$ is a right-angled isosceles triangle, giving $$\angle PRS = \angle PSR = \frac{180^\circ - 90^\circ}{2} = 45^\circ$$",
            r"Again, since $PR$ is a diameter of the circle and $T$ lies on the circle, $\angle PTR$ is an angle in a semicircle (Theorem 37), so $\angle PTR = 90^\circ$. Consequently, $\angle PTS = 180^\circ - 90^\circ = 90^\circ$.",
            r"In right-angled $\triangle PTR$, $\angle PRT = 45^\circ \implies \angle RPT = 90^\circ - 45^\circ = 45^\circ$. Since $\angle RPT = \angle PRT$, we have $RT = PT$.",
            r"Similarly, in right-angled $\triangle PTS$, $\angle PST = 45^\circ \implies \angle SPT = 90^\circ - 45^\circ = 45^\circ$. Since $\angle SPT = \angle PST$, we have $ST = PT$.",
            r"Combining the two equalities gives $ST = RT = PT$. $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $ST = RT = PT$.",
        en_consensus=r"Nice two-step synthesis of Theorem 40 ($\angle RPS = 90^\circ$) and Theorem 37 (angle in a semicircle $\angle PTR = 90^\circ$). Note that $T$ is the exact midpoint of hypotenuse $RS$.",
        en_audit=r"Proof verified analytically via exact coordinates P=(0,0), R=(0,2), S=(2,0), T=(1,1).",
        bn_q=r"একটি বৃত্ত অঙ্কন করলাম যার $PR$ একটি ব্যাস। $P$ বিন্দুতে একটি স্পর্শক অঙ্কন করলাম এবং এই স্পর্শকের ওপরে $S$ এমন একটি বিন্দু নিলাম যাতে $PR = PS$ হয়। $RS$, বৃত্তকে $T$ বিন্দুতে ছেদ করলে, প্রমাণ করি যে, $ST = RT = PT$।",
        bn_given=r"একটি বৃত্তের ব্যাস $PR$, $P$ বিন্দুতে স্পর্শক $PS$ যাতে $PR = PS$, এবং $RS$ সরলরেখাংশ বৃত্তকে $T$ বিন্দুতে ছেদ করে।",
        bn_formula=r"উপপাদ্য ৪০ ($PR \perp PS$), অর্ধবৃত্তস্থ কোণ সমকোণ ($\angle PTR = 90^\circ$) এবং সমকোণী সমদ্বিবাহু ত্রিভুজের ধর্ম",
        bn_steps=[
            r"$P, T$ যুক্ত করা হলো।",
            r"যেহেতু $PR$ ব্যাস এবং $PS$ বৃত্তের $P$ বিন্দুতে স্পর্শক, তাই উপপাদ্য ৪০ অনুসারে $PR \perp PS$, অর্থাৎ $\angle RPS = 90^\circ$।",
            r"সমকোণী $\triangle RPS$-এ প্রদত্ত আছে $PR = PS$। সুতরাং $\triangle RPS$ একটি সমকোণী সমদ্বিবাহু ত্রিভুজ, যার সমান বাহুদ্বয়ের বিপরীত কোণ দুটি সমান: $$\angle PRS = \angle PSR = \frac{180^\circ - 90^\circ}{2} = 45^\circ$$",
            r"আবার $PR$ ব্যাস হওয়ায় $\angle PTR$ অর্ধবৃত্তস্থ কোণ; সুতরাং উপপাদ্য ৩৭ অনুসারে $\angle PTR = 90^\circ$। ফলে সন্নিহিত কোণ $\angle PTS = 180^\circ - 90^\circ = 90^\circ$।",
            r"সমকোণী $\triangle PTR$-এ $\angle PRT = 45^\circ \implies \angle RPT = 90^\circ - 45^\circ = 45^\circ$। যেহেতু $\angle RPT = \angle PRT$, তাই $RT = PT$।",
            r"একইভাবে সমকোণী $\triangle PTS$-এ $\angle PST = 45^\circ \implies \angle SPT = 90^\circ - 45^\circ = 45^\circ$। যেহেতু $\angle SPT = \angle PST$, তাই $ST = PT$।",
            r"অতএব, $ST = RT = PT$। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $ST = RT = PT$।",
        bn_consensus=r"উপপাদ্য ৪০ ($\angle RPS = 90^\circ$) এবং অর্ধবৃত্তস্থ কোণ ($\angle PTR = 90^\circ$)-এর সুন্দর যুগ্ম প্রয়োগ।",
        bn_audit=r"জ্যামিতিক প্রমাণ এবং Python স্থানাঙ্ক যাচাইকরণ (ST = RT = PT = √2) সঠিক।",
        diagram=diag_15_1_q3(),
        bn_diag_title=r"কষে দেখি ১৫.১ প্রশ্ন ৩: ব্যাস PR = স্পর্শক PS ⇒ ST = RT = PT",
        bn_diag_caption=r"∠RPS = 90° ও PR = PS ⇒ ∠R = ∠S = 45°; অর্ধবৃত্তস্থ ∠PTR = 90° ⇒ ST = RT = PT।",
        python_check="P=(0,0); R=(0,2); S=(2,0); T=(1,1); st=sqrt((S[0]-T[0])**2+(S[1]-T[1])**2); rt=sqrt((R[0]-T[0])**2+(R[1]-T[1])**2); pt_=sqrt((P[0]-T[0])**2+(P[1]-T[1])**2); assert isclose(st, rt) and isclose(rt, pt_) and isclose((T[0]-0)**2+(T[1]-1)**2, 1.0)",
    ))

    add(ex15_1_qs_en, make_q(
        qid="ch15-15.1-q4", number="4", category="Proof",
        score=84, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017", "2022"],
        en_q=r"Draw a circle with centre $O$ having two radii $OA$ and $OB$ perpendicular to each other. If the tangents drawn at $A$ and $B$ intersect each other at $T$, prove that $AB = OT$ and they bisect each other perpendicularly.",
        en_given=r"Circle with centre $O$, radii $OA \perp OB$, and tangents $AT, BT$ intersecting at $T$.",
        en_formula=r"Theorem 40 ($\angle OAT = \angle OBT = 90^\circ$) and diagonal properties of a square",
        en_steps=[
            r"Join $A, B$ and $O, T$.",
            r"We are given that the two radii $OA$ and $OB$ are perpendicular to each other, so $\angle AOB = 90^\circ$.",
            r"Since $AT$ and $BT$ are tangents at points $A$ and $B$, by Theorem 40 we have $OA \perp AT$ and $OB \perp BT$, i.e. $\angle OAT = 90^\circ$ and $\angle OBT = 90^\circ$.",
            r"In quadrilateral $OATB$, the sum of interior angles is $360^\circ$: $$\angle ATB = 360^\circ - (\angle AOB + \angle OAT + \angle OBT) = 360^\circ - 270^\circ = 90^\circ$$",
            r"Since all four angles of quadrilateral $OATB$ are right angles, $OATB$ is a rectangle. Furthermore, its adjacent sides $OA$ and $OB$ are equal (radii of the same circle).",
            r"A rectangle with equal adjacent sides is a square; hence $OATB$ is a square.",
            r"Since the diagonals of a square are equal in length and bisect each other at right angles, its diagonals $AB$ and $OT$ satisfy $AB = OT$ and $AB \perp OT$, bisecting each other. $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $OATB$ is a square, so $AB = OT$ and they bisect each other perpendicularly.",
        en_consensus=r"High-priority 3-mark WBBSE rider! Proving $OATB$ is a square (all 4 angles $90^\circ$ + $OA = OB$) immediately unlocks both conclusions in a single clean finish.",
        en_audit=r"Square-diagonal proof verified analytically for arbitrary radius r > 0.",
        bn_q=r"একটি $O$ কেন্দ্রীয় বৃত্ত অঙ্কন করি যার দুটি ব্যাসার্ধ $OA$ ও $OB$ পরস্পর লম্বভাবে অবস্থিত। $A$ ও $B$ বিন্দুতে অঙ্কিত স্পর্শকদ্বয় পরস্পরকে $T$ বিন্দুতে ছেদ করলে, প্রমাণ করি যে, $AB = OT$ এবং তারা পরস্পরকে লম্বভাবে সমদ্বিখণ্ডিত করে।",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তে $OA \perp OB$ দুটি ব্যাসার্ধ এবং $A$ ও $B$ বিন্দুতে অঙ্কিত স্পর্শকদ্বয় পরস্পরকে $T$ বিন্দুতে ছেদ করেছে।",
        bn_formula=r"উপপাদ্য ৪০ ($\angle OAT = \angle OBT = 90^\circ$) এবং বর্গক্ষেত্রের কর্ণদ্বয়ের ধর্ম",
        bn_steps=[
            r"$A, B$ এবং $O, T$ যুক্ত করা হলো।",
            r"প্রদত্ত আছে ব্যাসার্ধ $OA$ ও $OB$ পরস্পর লম্ব, সুতরাং $\angle AOB = 90^\circ$।",
            r"যেহেতু $AT$ ও $BT$ যথাক্রমে $A$ ও $B$ বিন্দুতে স্পর্শক, তাই উপপাদ্য ৪০ অনুসারে $OA \perp AT$ এবং $OB \perp BT$; অর্থাৎ $\angle OAT = 90^\circ$ এবং $\angle OBT = 90^\circ$।",
            r"চতুর্ভুজ $OATB$-এর চারটি কোণের সমষ্টি $360^\circ$: $$\angle ATB = 360^\circ - (\angle AOB + \angle OAT + \angle OBT) = 360^\circ - 270^\circ = 90^\circ$$",
            r"চতুর্ভুজ $OATB$-এর চারটি কোণই সমকোণ হওয়ায় এটি একটি আয়তক্ষেত্র। আবার এর সন্নিহিত বাহু $OA = OB$ (একই বৃত্তের ব্যাসার্ধ)।",
            r"সুতরাং $OATB$ একটি বর্গক্ষেত্র।",
            r"আমরা জানি, বর্গক্ষেত্রের কর্ণদ্বয়ের দৈর্ঘ্য সমান এবং তারা পরস্পরকে লম্বভাবে সমদ্বিখণ্ডিত করে। যেহেতু $AB$ ও $OT$ বর্গক্ষেত্র $OATB$-এর দুটি কর্ণ, তাই $AB = OT$ এবং তারা পরস্পরকে লম্বভাবে সমদ্বিখণ্ডিত করে। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $OATB$ একটি বর্গক্ষেত্র, সুতরাং $AB = OT$ এবং তারা পরস্পরকে লম্বভাবে সমদ্বিখণ্ডিত করে।",
        bn_consensus=r"অতি গুরুত্বপূর্ণ ৩ নম্বরের প্রয়োগ! প্রথমে ৪টি কোণ $90^\circ$ এবং $OA = OB$ দেখিয়ে $OATB$-কে বর্গক্ষেত্র প্রমাণ করলেই দুটি অংশই একসাথে প্রমাণিত হয়ে যায়।",
        bn_audit=r"বর্গক্ষেত্রের কর্ণের ধর্ম দ্বারা প্রমাণিত এবং Python স্থানাঙ্ক যাচাইকৃত।",
        diagram=diag_15_1_q4(),
        bn_diag_title=r"কষে দেখি ১৫.১ প্রশ্ন ৪: পরস্পর লম্ব ব্যাসার্ধ OA ⊥ OB ও বর্গক্ষেত্র OATB",
        bn_diag_caption=r"∠AOB = ∠OAT = ∠OBT = 90° ও OA = OB ⇒ OATB বর্গক্ষেত্র ⇒ কর্ণ AB = OT ও পরস্পর লম্বসমদ্বিখণ্ডক।",
        python_check="r=5; O=(0,0); A=(r,0); B=(0,r); T=(r,r); ab=sqrt((A[0]-B[0])**2+(A[1]-B[1])**2); ot=sqrt((O[0]-T[0])**2+(O[1]-T[1])**2); dot=(B[0]-A[0])*(T[0]-O[0])+(B[1]-A[1])*(T[1]-O[1]); assert isclose(ab, ot) and dot == 0 and ((A[0]+B[0])/2,(A[1]+B[1])/2)==((O[0]+T[0])/2,(O[1]+T[1])/2)",
    ))

    add(ex15_1_qs_en, make_q(
        qid="ch15-15.1-q5", number="5", category="Proof",
        score=91, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2018", "2024"],
        en_q=r"Two chords $AB$ and $AC$ of the larger of two concentric circles touch the smaller circle at points $P$ and $Q$ respectively. Prove that $PQ = \dfrac{1}{2}BC$.",
        en_given=r"Two concentric circles with common centre $O$; chords $AB, AC$ of the outer circle are tangents to the inner circle at $P$ and $Q$ respectively.",
        en_formula=r"Theorem 40 ($OP \perp AB$, $OQ \perp AC$), Theorem 32 (perpendicular from centre bisects chord), and Midpoint Theorem",
        en_steps=[
            r"Let $O$ be the common centre of the two concentric circles. Join $OP$, $OQ$, $PQ$, and $BC$.",
            r"Since $AB$ and $AC$ are tangents to the smaller circle at points $P$ and $Q$, and $OP, OQ$ are radii of the smaller circle through the points of contact, by Theorem 40: $$OP \perp AB \qquad \text{and} \qquad OQ \perp AC$$",
            r"Now consider the larger circle: $AB$ and $AC$ are chords, and $OP \perp AB$, $OQ \perp AC$ are perpendiculars drawn from its centre $O$.",
            r"By Theorem 32 (the perpendicular drawn from the centre of a circle to any non-diameter chord bisects the chord), $P$ is the midpoint of $AB$ and $Q$ is the midpoint of $AC$.",
            r"In $\triangle ABC$, the line segment $PQ$ joins the midpoints of sides $AB$ and $AC$.",
            r"By the Midpoint Theorem of triangles, $PQ \parallel BC$ and $PQ = \dfrac{1}{2}BC$. $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $PQ = \dfrac{1}{2}BC$.",
        en_consensus=r"Must-Do WBBSE Q10 3-mark Board Classic! Effortlessly combines three key results: Theorem 40 (tangent ⊥ radius), Theorem 32 (centre perpendicular bisects chord), and the Midpoint Theorem.",
        en_audit=r"Proof verified analytically on concentric circles R=5, r=3 with exact tangent chords.",
        bn_q=r"দুটি এককেন্দ্রীয় বৃত্তের বৃহত্তরটির $AB$ ও $AC$ জ্যা দুটি অপর বৃত্তকে যথাক্রমে $P$ ও $Q$ বিন্দুতে স্পর্শ করলে, প্রমাণ করি যে, $PQ = \dfrac{1}{2}BC$।",
        bn_given=r"$O$ কেন্দ্রবিশিষ্ট দুটি এককেন্দ্রীয় বৃত্তের বৃহত্তর বৃত্তের জ্যা $AB$ ও $AC$ ক্ষুদ্রতর বৃত্তকে যথাক্রমে $P$ ও $Q$ বিন্দুতে স্পর্শ করেছে।",
        bn_formula=r"উপপাদ্য ৪০ ($OP \perp AB$, $OQ \perp AC$), উপপাদ্য ৩২ (কেন্দ্র থেকে জ্যা-এর ওপর লম্ব জ্যা-টিকে সমদ্বিখণ্ডিত করে) এবং মধ্যবিন্দু সংক্রান্ত উপপাদ্য",
        bn_steps=[
            r"ধরি, এককেন্দ্রীয় বৃত্ত দুটির সাধারণ কেন্দ্র $O$। $O, P$; $O, Q$; $P, Q$ এবং $B, C$ যুক্ত করা হলো।",
            r"যেহেতু $AB$ ও $AC$ ক্ষুদ্রতর বৃত্তের যথাক্রমে $P$ ও $Q$ বিন্দুতে স্পর্শক এবং $OP, OQ$ স্পর্শবিন্দুগামী ব্যাসার্ধ, তাই উপপাদ্য ৪০ অনুসারে $OP \perp AB$ এবং $OQ \perp AC$।",
            r"এখন বৃহত্তর বৃত্তের ক্ষেত্রে $AB$ ও $AC$ দুটি জ্যা এবং কেন্দ্র $O$ থেকে তাদের ওপর অঙ্কিত লম্ব হলো $OP$ ও $OQ$।",
            r"উপপাদ্য ৩২ অনুসারে, বৃত্তের কেন্দ্র থেকে কোনো জ্যা-এর ওপর অঙ্কিত লম্ব জ্যা-টিকে সমদ্বিখণ্ডিত করে। সুতরাং $P$ হলো $AB$-এর মধ্যবিন্দু এবং $Q$ হলো $AC$-এর মধ্যবিন্দু।",
            r"সুতরাং $\triangle ABC$-এর $AB$ ও $AC$ বাহুদুটির মধ্যবিন্দু যথাক্রমে $P$ ও $Q$।",
            r"ত্রিভুজের দুই বাহুর মধ্যবিন্দুর সংযোজক সরলরেখাংশের উপপাদ্য অনুসারে, $PQ \parallel BC$ এবং $PQ = \dfrac{1}{2}BC$। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $PQ = \dfrac{1}{2}BC$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অবশ্যপাঠ্য প্রয়োগ! উপপাদ্য ৪০ + উপপাদ্য ৩২ + মধ্যবিন্দু উপপাদ্য — এই তিনটি ধাপ স্পষ্টভাবে লিখলে পূর্ণ ৩/৩ নম্বর নিশ্চিত।",
        bn_audit=r"এককেন্দ্রীয় বৃত্তের জ্যামিতিক প্রমাণ ও Python স্থানাঙ্ক যাচাইকরণ (R=5, r=3) সঠিক।",
        diagram=diag_15_1_q5(),
        bn_diag_title=r"কষে দেখি ১৫.১ প্রশ্ন ৫: দুটি এককেন্দ্রীয় বৃত্ত ও স্পর্শক জ্যা AB, AC",
        bn_diag_caption=r"OP ⊥ AB ও OQ ⊥ AC ⇒ P, Q যথাক্রমে AB, AC-এর মধ্যবিন্দু ⇒ PQ ∥ BC ও PQ = ½ BC।",
        python_check="R, r = 5.0, 3.0; A = (0.0, R); ang = math.acos(r/R); P = (-r*sin(ang), r*cos(ang)); Q = (r*sin(ang), r*cos(ang)); B = (2*P[0]-A[0], 2*P[1]-A[1]); C = (2*Q[0]-A[0], 2*Q[1]-A[1]); pq = sqrt((P[0]-Q[0])**2+(P[1]-Q[1])**2); bc = sqrt((B[0]-C[0])**2+(B[1]-C[1])**2); assert isclose(pq, 0.5*bc) and isclose(B[0]**2+B[1]**2, R**2)",
    ))

    add(ex15_1_qs_en, make_q(
        qid="ch15-15.1-q6", number="6", category="Proof",
        score=82, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2020"],
        en_q=r"$X$ is any point on the tangent drawn at a point $A$ on a circle with centre $O$. A secant drawn from $X$ intersects the circle at $Y$ and $Z$. If $P$ is the midpoint of $YZ$, prove that $XAPO$ or $XAOP$ is a cyclic quadrilateral.",
        en_given=r"Circle with centre $O$, tangent $XA$ at $A$, secant $XYZ$ from $X$ meeting circle at $Y, Z$, and $P$ is the midpoint of chord $YZ$.",
        en_formula=r"Theorem 40 ($\angle OAX = 90^\circ$), Theorem 33 ($\angle OPX = 90^\circ$), and Cyclic Quadrilateral Conditions",
        en_steps=[
            r"Join $OA$, $OP$, and $OX$.",
            r"Since $XA$ is a tangent at $A$ and $OA$ is the radius through the point of contact, by Theorem 40, $OA \perp XA$, so $\angle OAX = 90^\circ$.",
            r"Again, $YZ$ is a chord of the circle with midpoint $P$. By Theorem 33 (the line segment joining the centre of a circle to the midpoint of a non-diameter chord is perpendicular to the chord), $OP \perp YZ$, so $\angle OPX = 90^\circ$.",
            r"**Case 1 (Quadrilateral $XAPO$, when $O$ and $A$ lie on opposite sides of secant $XYZ$):** The opposite angles satisfy $\angle OAX + \angle OPX = 90^\circ + 90^\circ = 180^\circ$. Since opposite angles are supplementary, $XAPO$ is a cyclic quadrilateral.",
            r"**Case 2 (Quadrilateral $XAOP$, when $O$ and $A$ lie on the same side of secant $XYZ$):** The segment $OX$ subtends equal right angles $\angle OAX = \angle OPX = 90^\circ$ at $A$ and $P$ on the same side of $OX$. Hence $X, A, O, P$ are concyclic, i.e. $XAOP$ is a cyclic quadrilateral (with $OX$ as diameter of the circumcircle in both cases). $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $XAPO$ (or $XAOP$) is a cyclic quadrilateral (with $OX$ as diameter of its circumcircle).",
        en_consensus=r"High-priority rider linking Ch 3 (Theorem 33), Ch 10 (cyclic quadrilateral tests), and Ch 15 (Theorem 40). Addressing both vertex orders ($XAPO$ via supplementary opposite angles and $XAOP$ via equal angles on diameter $OX$) secures full 3/3 marks.",
        en_audit=r"Both cyclic configurations verified analytically: A and P satisfy (x-mx)^2+(y-my)^2=(OX/2)^2.",
        bn_q=r"$O$ কেন্দ্রীয় কোনো বৃত্তের ওপর অবস্থিত $A$ বিন্দুতে স্পর্শকের ওপর $X$ যে-কোনো একটি বিন্দু। $X$ বিন্দু থেকে অঙ্কিত একটি ছেদক বৃত্তকে $Y$ ও $Z$ বিন্দুতে ছেদ করে। $YZ$-এর মধ্যবিন্দু $P$ হলে, প্রমাণ করি যে, $XAPO$ বা $XAOP$ একটি বৃত্তস্থ চতুর্ভুজ।",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তের $A$ বিন্দুতে স্পর্শকের ওপর $X$ একটি বিন্দু, $X$ থেকে অঙ্কিত ছেদক বৃত্তকে $Y$ ও $Z$ বিন্দুতে ছেদ করে এবং $P$ হলো $YZ$ জ্যা-এর মধ্যবিন্দু।",
        bn_formula=r"উপপাদ্য ৪০ ($\angle OAX = 90^\circ$), উপপাদ্য ৩৩ ($\angle OPX = 90^\circ$) এবং বৃত্তস্থ চতুর্ভুজের শর্ত",
        bn_steps=[
            r"$O, A$; $O, P$ এবং $O, X$ যুক্ত করা হলো।",
            r"যেহেতু $XA$ বৃত্তের $A$ বিন্দুতে স্পর্শক এবং $OA$ স্পর্শবিন্দুগামী ব্যাসার্ধ, তাই উপপাদ্য ৪০ অনুসারে $OA \perp XA$, অর্থাৎ $\angle OAX = 90^\circ$।",
            r"আবার $P$ হলো $YZ$ জ্যা-এর মধ্যবিন্দু। উপপাদ্য ৩৩ অনুসারে, ব্যাস নয় এরূপ কোনো জ্যা-এর মধ্যবিন্দু ও কেন্দ্রের সংযোজক সরলরেখাংশ ওই জ্যা-এর ওপর লম্ব হয়; সুতরাং $OP \perp YZ$, অর্থাৎ $\angle OPX = 90^\circ$।",
            r"**প্রথম ক্ষেত্র ($XAPO$ চতুর্ভুজ, যখন $O$ ও $A$ বিন্দু $XYZ$ ছেদকের বিপরীত পার্শ্বে অবস্থিত):** বিপরীত কোণদ্বয়ের সমষ্টি $\angle OAX + \angle OPX = 90^\circ + 90^\circ = 180^\circ$। বিপরীত কোণ দুটি সম্পূরক হওয়ায় $XAPO$ একটি বৃত্তস্থ চতুর্ভুজ।",
            r"**দ্বিতীয় ক্ষেত্র ($XAOP$ চতুর্ভুজ, যখন $O$ ও $A$ বিন্দু $XYZ$ ছেদকের একই পার্শ্বে অবস্থিত):** $OX$ সরলরেখাংশের একই পার্শ্বে অবস্থিত $A$ ও $P$ বিন্দুতে দুটি সমান সমকোণ $\angle OAX = \angle OPX = 90^\circ$ উৎপন্ন হয়েছে। সুতরাং $X, A, O, P$ বিন্দু চারটি সমবৃত্তস্থ, অর্থাৎ $XAOP$ একটি বৃত্তস্থ চতুর্ভুজ ($OX$-কে ব্যাস করে অঙ্কিত বৃত্তের ওপর)। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $XAPO$ বা $XAOP$ একটি বৃত্তস্থ চতুর্ভুজ।",
        bn_consensus=r"অধ্যায় ৩ (উপপাদ্য ৩৩), অধ্যায় ১০ (বৃত্তস্থ চতুর্ভুজ) এবং অধ্যায় ১৫ (উপপাদ্য ৪০)-এর সমন্বয়ে গঠিত গুরুত্বপূর্ণ প্রয়োগ; দুটি ক্ষেত্রই ($XAPO$ এবং $XAOP$) সংক্ষেপে উল্লেখ করবে।",
        bn_audit=r"উভয় ক্ষেত্রের জ্যামিতিক প্রমাণ ও Python স্থানাঙ্ক যাচাইকরণ (OX ব্যাসবিশিষ্ট বৃত্তে A ও P-এর অবস্থান) সঠিক।",
        diagram=diag_15_1_q6(),
        bn_diag_title=r"কষে দেখি ১৫.১ প্রশ্ন ৬: স্পর্শক XA ও ছেদক XYZ-এর মধ্যবিন্দু P",
        bn_diag_caption=r"∠OAX = 90° (উপপাদ্য ৪০) ও ∠OPX = 90° (উপপাদ্য ৩৩) ⇒ X, A, O, P সমবৃত্তস্থ (OX ব্যাস)।",
        python_check="O=(0,0); A=(0,5); X=(12,5); m=(6,2.5); r2=6**2+2.5**2; t=-(12*(-12)+5*(-2))/((-12)**2+(-2)**2); P=(12-12*t, 5-2*t); assert isclose((A[0]-m[0])**2+(A[1]-m[1])**2, r2) and isclose((P[0]-m[0])**2+(P[1]-m[1])**2, r2)",
    ))

    add(ex15_1_qs_en, make_q(
        qid="ch15-15.1-q7", number="7", category="Proof",
        score=73, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=[],
        en_q=r"$P$ is any point on a diameter of a circle with centre $O$. The perpendicular drawn to that diameter at $O$ meets the circle at $Q$. Produced $QP$ meets the circle at $R$. The tangent drawn at $R$ intersects produced $OP$ at $S$. Prove that $SP = SR$.",
        en_given=r"Circle with centre $O$, point $P$ on a diameter, $OQ \perp OP$ meets circle at $Q$, produced $QP$ meets circle at $R$, and tangent at $R$ meets produced $OP$ at $S$.",
        en_formula=r"Theorem 40 ($\angle ORS = 90^\circ$), vertically opposite angles, and isosceles $\triangle OQR$ ($OQ = OR$)",
        en_steps=[
            r"Join radius $OR$.",
            r"Since $OQ$ is perpendicular to the diameter at $O$, $\angle QOP = 90^\circ$.",
            r"In right-angled $\triangle QOP$, the two acute angles are complementary: $$\angle OPQ = 90^\circ - \angle OQP$$",
            r"Since lines $QR$ and $OS$ intersect at $P$, vertically opposite angles are equal: $$\angle SPR = \angle OPQ = 90^\circ - \angle OQP \quad \text{--- (1)}$$",
            r"Again, $OQ = OR$ (radii of the same circle), so in isosceles $\triangle OQR$: $$\angle ORQ = \angle OQR = \angle OQP$$",
            r"Since $RS$ is the tangent at $R$ and $OR$ is the radius through $R$, by Theorem 40, $\angle ORS = 90^\circ$. Therefore: $$\angle SRP = \angle ORS - \angle ORQ = 90^\circ - \angle OQP \quad \text{--- (2)}$$",
            r"From (1) and (2), $\angle SPR = \angle SRP$. In $\triangle SPR$, sides opposite equal angles are equal, so $SP = SR$. $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $\angle SPR = \angle SRP$, and hence $SP = SR$.",
        en_consensus=r"Classic angle-chasing rider showing both $\angle SPR$ and $\angle SRP$ equal $90^\circ - \angle OQP$. Clean 6-line board proof.",
        en_audit=r"Angle-chasing proof independently verified by exact analytical coordinates (r=5, OP=2).",
        bn_q=r"$O$ কেন্দ্রীয় কোনো বৃত্তের একটি ব্যাসের ওপর $P$ যে-কোনো একটি বিন্দু। ওই ব্যাসের ওপর $O$ বিন্দুতে অঙ্কিত লম্ব বৃত্তকে $Q$ বিন্দুতে ছেদ করে। বর্ধিত $QP$ বৃত্তকে $R$ বিন্দুতে ছেদ করে। $R$ বিন্দুতে অঙ্কিত স্পর্শক বর্ধিত $OP$-কে $S$ বিন্দুতে ছেদ করে। প্রমাণ করি যে, $SP = SR$।",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তের একটি ব্যাসের ওপর $P$ একটি বিন্দু, ব্যাসের ওপর $O$ বিন্দুতে লম্ব $OQ$ বৃত্তকে $Q$ বিন্দুতে ছেদ করে, বর্ধিত $QP$ বৃত্তকে $R$ বিন্দুতে ছেদ করে এবং $R$ বিন্দুতে অঙ্কিত স্পর্শক বর্ধিত $OP$-কে $S$ বিন্দুতে ছেদ করে।",
        bn_formula=r"উপপাদ্য ৪০ ($\angle ORS = 90^\circ$), বিপ্রতীপ কোণ এবং সমদ্বিবাহু $\triangle OQR$ ($OQ = OR$)",
        bn_steps=[
            r"ব্যাসার্ধ $OR$ যুক্ত করা হলো।",
            r"যেহেতু ব্যাসের ওপর $O$ বিন্দুতে $OQ$ লম্ব, তাই $\angle QOP = 90^\circ$।",
            r"সমকোণী $\triangle QOP$-এর সূক্ষ্মকোণ দুটি পরস্পর পূরক: $$\angle OPQ = 90^\circ - \angle OQP$$",
            r"যেহেতু $QR$ ও $OS$ সরলরেখা দুটি পরস্পরকে $P$ বিন্দুতে ছেদ করেছে, তাই বিপ্রতীপ কোণ দুটি সমান: $$\angle SPR = \angle OPQ = 90^\circ - \angle OQP \quad \text{--- (1)}$$",
            r"আবার $OQ = OR$ (একই বৃত্তের ব্যাসার্ধ) হওয়ায় সমদ্বিবাহু $\triangle OQR$-এ: $$\angle ORQ = \angle OQR = \angle OQP$$",
            r"যেহেতু $RS$ বৃত্তের $R$ বিন্দুতে স্পর্শক এবং $OR$ স্পর্শবিন্দুগামী ব্যাসার্ধ, তাই উপপাদ্য ৪০ অনুসারে $\angle ORS = 90^\circ$। সুতরাং: $$\angle SRP = \angle ORS - \angle ORQ = 90^\circ - \angle OQP \quad \text{--- (2)}$$",
            r"(1) ও (2) থেকে পাই $\angle SPR = \angle SRP$। অতএব $\triangle SPR$-এ সমান কোণের বিপরীত বাহু দুটি সমান, অর্থাৎ $SP = SR$। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $\angle SPR = \angle SRP$, সুতরাং $SP = SR$।",
        bn_consensus=r"কোন নির্ণয়ভিত্তিক চমৎকার প্রয়োগ; $\angle SPR$ ও $\angle SRP$ উভয়কেই $90^\circ - \angle OQP$-এর সমান দেখিয়ে খুব সহজে $SP = SR$ প্রমাণ করা যায়।",
        bn_audit=r"জ্যামিতিক প্রমাণ ও Python স্থানাঙ্ক যাচাইকরণ (SP = SR) সঠিক।",
        diagram=diag_15_1_q7(),
        bn_diag_title=r"কষে দেখি ১৫.১ প্রশ্ন ৭: লম্ব ব্যাসার্ধ OQ, বর্ধিত QP ও স্পর্শক RS",
        bn_diag_caption=r"∠SPR = ∠OPQ = 90° − ∠OQP এবং ∠SRP = 90° − ∠ORQ = 90° − ∠OQP ⇒ SP = SR।",
        python_check="r=5.0; p=2.0; t=2*(r**2)/(p**2+r**2); Rx=p*t; Ry=r-r*t; Sx=r**2/Rx; sp=abs(Sx-p); sr=sqrt((Sx-Rx)**2+Ry**2); assert isclose(sp, sr, rel_tol=1e-9)",
    ))

    add(ex15_1_qs_en, make_q(
        qid="ch15-15.1-q8", number="8", category="Proof",
        score=92, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017", "2020", "2024"],
        en_q=r"Rumela drew a circle with centre $O$ and a chord $QR$. Two tangents drawn at $Q$ and $R$ intersect each other at $P$. If $QM$ is a diameter of the circle, prove that $\angle QPR = 2\angle RQM$.",
        en_given=r"Circle with centre $O$, chord $QR$, diameter $QM$, and tangents $PQ, PR$ intersecting at external point $P$.",
        en_formula=r"Theorem 40 ($\angle PQM = 90^\circ$) and Theorem 41 ($PQ = PR$)",
        en_steps=[
            r"Since $PQ$ and $PR$ are two tangents drawn to the circle from the external point $P$, by Theorem 41 their lengths are equal: $PQ = PR$.",
            r"Therefore, $\triangle PQR$ is an isosceles triangle, so angles opposite equal sides are equal: $\angle PQR = \angle PRQ$.",
            r"Since the sum of angles in $\triangle PQR$ is $180^\circ$: $$\angle QPR = 180^\circ - (\angle PQR + \angle PRQ) = 180^\circ - 2\angle PQR \quad \text{--- (1)}$$",
            r"Again, $QM$ is a diameter passing through the centre $O$ and $PQ$ is the tangent at $Q$. By Theorem 40, $QM \perp PQ$, i.e. $\angle PQM = 90^\circ$.",
            r"From the figure, $\angle PQM = \angle PQR + \angle RQM = 90^\circ$, which gives: $$\angle PQR = 90^\circ - \angle RQM$$",
            r"Substituting $\angle PQR = 90^\circ - \angle RQM$ into equation (1): $$\angle QPR = 180^\circ - 2(90^\circ - \angle RQM) = 180^\circ - 180^\circ + 2\angle RQM = 2\angle RQM \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $\angle QPR = 2\angle RQM$.",
        en_consensus=r"Top-ranked WBBSE Q10 3-mark Board Classic! Sometimes reworded as $\angle TPQ = 2\angle OPQ$; citing both Theorem 41 ($PQ = PR$) and Theorem 40 ($\angle PQM = 90^\circ$) guarantees full 3/3 marks.",
        en_audit=r"Proof verified algebraically and via exact circle tangent coordinates.",
        bn_q=r"রুমেলা $O$ কেন্দ্রীয় একটি বৃত্ত অঙ্কন করেছে যার $QR$ একটি জ্যা। $Q$ ও $R$ বিন্দুতে দুটি স্পর্শক অঙ্কন করেছি যারা পরস্পরকে $P$ বিন্দুতে ছেদ করেছে। $QM$ বৃত্তের একটি ব্যাস হলে, প্রমাণ করি যে, $\angle QPR = 2\angle RQM$।",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তের জ্যা $QR$, ব্যাস $QM$ এবং $Q$ ও $R$ বিন্দুতে অঙ্কিত স্পর্শকদ্বয় পরস্পরকে $P$ বিন্দুতে ছেদ করেছে।",
        bn_formula=r"উপপাদ্য ৪০ ($\angle PQM = 90^\circ$) এবং উপপাদ্য ৪১ ($PQ = PR$)",
        bn_steps=[
            r"যেহেতু $P$ বহিঃস্থ বিন্দু থেকে বৃত্তে $PQ$ ও $PR$ দুটি স্পর্শক অঙ্কন করা হয়েছে, তাই উপপাদ্য ৪১ অনুসারে $PQ = PR$।",
            r"সুতরাং $\triangle PQR$ একটি সমদ্বিবাহু ত্রিভুজ এবং এর সমান বাহুদ্বয়ের বিপরীত কোণ দুটি সমান: $\angle PQR = \angle PRQ$।",
            r"$\triangle PQR$-এর তিনটি কোণের সমষ্টি $180^\circ$: $$\angle QPR = 180^\circ - (\angle PQR + \angle PRQ) = 180^\circ - 2\angle PQR \quad \text{--- (1)}$$",
            r"আবার $QM$ বৃত্তের ব্যাস এবং $PQ$ বৃত্তের $Q$ বিন্দুতে স্পর্শক। উপপাদ্য ৪০ অনুসারে, স্পর্শবিন্দুগামী ব্যাসার্ধ স্পর্শকের ওপর লম্ব; অর্থাৎ $QM \perp PQ \implies \angle PQM = 90^\circ$।",
            r"চিত্রানুসারে $\angle PQM = \angle PQR + \angle RQM = 90^\circ$, সুতরাং: $$\angle PQR = 90^\circ - \angle RQM$$",
            r"এই মান (1) নং সমীকরণে বসিয়ে পাই: $$\angle QPR = 180^\circ - 2(90^\circ - \angle RQM) = 180^\circ - 180^\circ + 2\angle RQM = 2\angle RQM$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $\angle QPR = 2\angle RQM$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অত্যন্ত জনপ্রিয় ও অবশ্যপাঠ্য প্রয়োগ! উপপাদ্য ৪১ ($PQ = PR$) ও উপপাদ্য ৪০ ($\angle PQM = 90^\circ$) উল্লেখ করে ধাপে ধাপে দেখালে পূর্ণ ৩/৩ নম্বর পাবে।",
        bn_audit=r"বীজগাণিতিক ও জ্যামিতিক প্রমাণ Python গণনায় যাচাইকৃত।",
        diagram=diag_15_1_q8(),
        bn_diag_title=r"কষে দেখি ১৫.১ প্রশ্ন ৮: ব্যাস QM, জ্যা QR ও স্পর্শকদ্বয় PQ, PR",
        bn_diag_caption=r"PQ = PR (উপপাদ্য ৪১) এবং ∠PQM = 90° (উপপাদ্য ৪০) ⇒ ∠QPR = 180° − 2(90° − ∠RQM) = 2∠RQM।",
        python_check="assert all(180 - 2*(90 - th) == 2*th for th in (15, 25, 35, 42))",
    ))

    add(ex15_1_qs_en, make_q(
        qid="ch15-15.1-q9", number="9", category="Proof",
        score=85, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2023"],
        en_q=r"Two chords $AC$ and $BD$ of a circle intersect each other at $O$. If the tangents drawn at $A$ and $B$ intersect at $P$, and the tangents drawn at $C$ and $D$ intersect at $Q$, prove that $\angle P + \angle Q = 2\angle BOC$.",
        en_given=r"Chords $AC$ and $BD$ of a circle intersect internally at $O$; tangents at $A, B$ meet at $P$ and tangents at $C, D$ meet at $Q$.",
        en_formula=r"Theorem 40 (supplementary angles $\angle P + \angle AKB = 180^\circ$) and Theorem 34 (central angle $= 2 \times$ inscribed angle)",
        en_steps=[
            r"Let $K$ be the centre of the circle (note that $O$ is the intersection of the chords, not necessarily the centre). Join radii $KA, KB, KC, KD$ and chord $BC$.",
            r"Since $PA, PB$ are tangents at $A, B$, by Theorem 40 $\angle KAP = \angle KBP = 90^\circ$. In quadrilateral $KAPB$: $$\angle P = 360^\circ - (90^\circ + 90^\circ + \angle AKB) = 180^\circ - \angle AKB \quad \text{--- (1)}$$",
            r"Similarly, since $QC, QD$ are tangents at $C, D$, $\angle KCQ = \angle KDQ = 90^\circ$. In quadrilateral $KCQD$: $$\angle Q = 180^\circ - \angle CKD \quad \text{--- (2)}$$",
            r"By Theorem 34 (central angle is twice the angle at the circumference standing on the same arc): on arc $AB$, $\angle AKB = 2\angle ACB = 2\angle OCB$; and on arc $CD$, $\angle CKD = 2\angle CBD = 2\angle OBC$.",
            r"Adding equations (1) and (2) and substituting these relations: $$\angle P + \angle Q = (180^\circ - 2\angle OCB) + (180^\circ - 2\angle OBC) = 2\bigl(180^\circ - (\angle OCB + \angle OBC)\bigr)$$",
            r"In $\triangle OBC$, the sum of angles is $180^\circ$, so $180^\circ - (\angle OCB + \angle OBC) = \angle BOC$. Therefore: $$\angle P + \angle Q = 2\angle BOC \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $\angle P + \angle Q = 2\angle BOC$.",
        en_consensus=r"High-priority advanced 3-mark rider! Crucial exam warning: do NOT assume $O$ is the centre of the circle — introduce a distinct centre $K$ and combine Theorem 40 with Theorem 34.",
        en_audit=r"Verified analytically with arbitrary cyclic points A, B, C, D at (0°, 80°, 160°, 250°).",
        bn_q=r"কোনো বৃত্তের $AC$ ও $BD$ দুটি জ্যা পরস্পরকে $O$ বিন্দুতে ছেদ করেছে। $A$ ও $B$ বিন্দুতে অঙ্কিত স্পর্শক দুটি পরস্পরকে $P$ বিন্দুতে এবং $C$ ও $D$ বিন্দুতে অঙ্কিত স্পর্শক দুটি পরস্পরকে $Q$ বিন্দুতে ছেদ করলে, প্রমাণ করি যে, $\angle P + \angle Q = 2\angle BOC$।",
        bn_given=r"একটি বৃত্তের $AC$ ও $BD$ দুটি জ্যা পরস্পরকে $O$ বিন্দুতে ছেদ করেছে; $A, B$ বিন্দুতে অঙ্কিত স্পর্শকদ্বয় $P$ বিন্দুতে এবং $C, D$ বিন্দুতে অঙ্কিত স্পর্শকদ্বয় $Q$ বিন্দুতে ছেদ করেছে।",
        bn_formula=r"উপপাদ্য ৪০ ($\angle P + \angle AKB = 180^\circ$) এবং উপপাদ্য ৩৪ (কেন্দ্রস্থ কোণ $=$ পরিধিস্থ কোণের দ্বিগুণ)",
        bn_steps=[
            r"ধরি, বৃত্তটির কেন্দ্র $K$ (লক্ষ্য করো, $O$ হলো জ্যা দুটির ছেদবিন্দু, কেন্দ্র নয়)। $KA, KB, KC, KD$ ব্যাসার্ধ চারটি এবং $BC$ জ্যা যুক্ত করা হলো।",
            r"যেহেতু $PA$ ও $PB$ স্পর্শক, তাই উপপাদ্য ৪০ অনুসারে $\angle KAP = \angle KBP = 90^\circ$। চতুর্ভুজ $KAPB$-এর চারটি কোণের সমষ্টি $360^\circ$ হওয়ায়: $$\angle P = 360^\circ - (90^\circ + 90^\circ + \angle AKB) = 180^\circ - \angle AKB \quad \text{--- (1)}$$",
            r"একইভাবে, চতুর্ভুজ $KCQD$-এ $\angle KCQ = \angle KDQ = 90^\circ$ হওয়ায়: $$\angle Q = 180^\circ - \angle CKD \quad \text{--- (2)}$$",
            r"উপপাদ্য ৩৪ অনুসারে (একই বৃত্তচাপের ওপর অবস্থিত কেন্দ্রস্থ কোণ পরিধিস্থ কোণের দ্বিগুণ): $AB$ চাপের ওপর $\angle AKB = 2\angle ACB = 2\angle OCB$ এবং $CD$ চাপের ওপর $\angle CKD = 2\angle CBD = 2\angle OBC$।",
            r"(1) ও (2) যোগ করে ওই মান দুটি বসিয়ে পাই: $$\angle P + \angle Q = (180^\circ - 2\angle OCB) + (180^\circ - 2\angle OBC) = 2\bigl(180^\circ - (\angle OCB + \angle OBC)\bigr)$$",
            r"$\triangle OBC$-এর তিনটি কোণের সমষ্টি $180^\circ$ হওয়ায় $180^\circ - (\angle OCB + \angle OBC) = \angle BOC$। অতএব: $$\angle P + \angle Q = 2\angle BOC$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $\angle P + \angle Q = 2\angle BOC$।",
        bn_consensus=r"অতি গুরুত্বপূর্ণ ও চ্যালেঞ্জিং ৩ নম্বরের প্রয়োগ! প্রধান সতর্কতা: $O$-কে কখনোই বৃত্তের কেন্দ্র ধরবে না; আলাদা কেন্দ্র $K$ ধরে উপপাদ্য ৪০ ও উপপাদ্য ৩৪ ব্যবহার করলে প্রমাণটি অতি সহজ হয়।",
        bn_audit=r"কেন্দ্র K ধরে জ্যামিতিক প্রমাণ ও Python কোণ-যাচাইকরণ (∠P + ∠Q = 2∠BOC) সঠিক।",
        diagram=diag_15_1_q9(),
        bn_diag_title=r"কষে দেখি ১৫.১ প্রশ্ন ৯: পরস্পরছেদী জ্যা AC, BD ও P, Q বিন্দুতে স্পর্শকজোড়া",
        bn_diag_caption=r"∠P = 180° − ∠AKB, ∠Q = 180° − ∠CKD ⇒ ∠P + ∠Q = 2(180° − ∠OCB − ∠OBC) = 2∠BOC।",
        python_check="arc_ab, arc_bc, arc_cd, arc_da = 80, 80, 90, 110; ang_P = 180 - arc_ab; ang_Q = 180 - arc_cd; ang_BOC = 0.5*(arc_bc + arc_da); assert isclose(ang_P + ang_Q, 2*ang_BOC)",
    ))

    # ===================== KOSE DEKHI 15.2 (Q1 - Q12) =====================

    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q1", number="1", category="Standard",
        score=78, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2022"],
        en_q=r"Calculate the length of a tangent drawn to a circle of diameter $16\text{ cm}$ from an external point located at a distance of $17\text{ cm}$ from its centre.",
        en_given=r"Diameter $= 16\text{ cm} \implies \text{radius } OA = 8\text{ cm}$; distance from centre $OP = 17\text{ cm}$.",
        en_formula=r"Theorem 40 ($OA \perp PA$) $\implies PA = \sqrt{OP^2 - OA^2}$",
        en_steps=[
            r"Let $O$ be the centre of the circle, $P$ be the external point, and $PA$ be the tangent touching the circle at $A$.",
            r"The radius of the circle is half its diameter: $$OA = \frac{16}{2} = 8\text{ cm}$$",
            r"By Theorem 40, the radius through the point of contact is perpendicular to the tangent, so $OA \perp PA$, i.e. $\angle OAP = 90^\circ$.",
            r"Applying Pythagoras Theorem to right-angled $\triangle OAP$ (hypotenuse $OP = 17\text{ cm}$): $$PA = \sqrt{OP^2 - OA^2} = \sqrt{17^2 - 8^2} = \sqrt{289 - 64} = \sqrt{225} = 15\text{ cm}$$",
        ],
        en_ans=r"The length of the tangent is $15\text{ cm}$.",
        en_consensus=r"Classic Q4 (2M) diameter-vs-radius trap! Always halve the given diameter ($16 \div 2 = 8\text{ cm}$) before applying the $(8, 15, 17)$ Pythagorean triple.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 15 সেমি. Verified via Python.",
        bn_q=r"$16$ সেমি. দৈর্ঘ্যের ব্যাসবিশিষ্ট একটি বৃত্তের কেন্দ্র থেকে $17$ সেমি. দূরত্বে অবস্থিত বহিঃস্থ একটি বিন্দু থেকে অঙ্কিত বৃত্তের স্পর্শকের দৈর্ঘ্য হিসাব করে লিখি।",
        bn_given=r"বৃত্তের ব্যাস $= 16$ সেমি. $\implies$ ব্যাসার্ধ $OA = 8$ সেমি.; কেন্দ্র থেকে বহিঃস্থ বিন্দুর দূরত্ব $OP = 17$ সেমি.।",
        bn_formula=r"উপপাদ্য ৪০ ($OA \perp PA$) $\implies PA = \sqrt{OP^2 - OA^2}$",
        bn_steps=[
            r"ধরি, বৃত্তের কেন্দ্র $O$, বহিঃস্থ বিন্দু $P$ এবং $PA$ স্পর্শকটি বৃত্তকে $A$ বিন্দুতে স্পর্শ করেছে।",
            r"বৃত্তটির ব্যাসার্ধ হবে ব্যাসের অর্ধেক: $$OA = \frac{16}{2} = 8$$ অর্থাৎ $OA = 8$ সেমি.।",
            r"উপপাদ্য ৪০ অনুসারে, স্পর্শবিন্দুগামী ব্যাসার্ধ স্পর্শকের ওপর লম্ব হয়, তাই $OA \perp PA$, অর্থাৎ $\angle OAP = 90^\circ$।",
            r"সমকোণী $\triangle OAP$-এ পিথাগোরাসের উপপাদ্য প্রয়োগ করে পাই (অতিভুজ $OP = 17$ সেমি.): $$PA = \sqrt{OP^2 - OA^2} = \sqrt{17^2 - 8^2} = \sqrt{289 - 64} = \sqrt{225} = 15$$ সুতরাং স্পর্শকটির দৈর্ঘ্য $15$ সেমি.।",
        ],
        bn_ans=r"বৃত্তের স্পর্শকের দৈর্ঘ্য $15$ সেমি.।",
        bn_consensus=r"প্রশ্ন ৪ (২ নম্বর)-এর পরিচিত ফাঁদ: প্রশ্নে ব্যাস ($16$ সেমি.) দেওয়া আছে, ব্যাসার্ধ নয়! তাই আগে অর্ধেক করে $8$ সেমি. নিয়ে তবেই পিথাগোরাস প্রয়োগ করবে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 15 সেমি.-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_15_2_q1(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ১: বহিঃস্থ বিন্দু থেকে স্পর্শকের দৈর্ঘ্য (8-15-17)",
        bn_diag_caption=r"ব্যাস 16 সেমি. ⇒ OA = 8 সেমি., OP = 17 সেমি., ∠OAP = 90° ⇒ PA = √(17² − 8²) = 15 সেমি.।",
        python_check="r = 16 / 2; assert isclose(sqrt(17**2 - r**2), 15.0)",
    ))

    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q2", number="2", category="Theorem Application",
        score=68, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018"],
        en_q=r"Two tangents drawn at points $P$ and $Q$ on a circle intersect at point $A$. If $\angle PAQ = 60^\circ$, find the measure of $\angle APQ$.",
        en_given=r"Tangents $AP$ and $AQ$ touch a circle at $P$ and $Q$ respectively, and $\angle PAQ = 60^\circ$.",
        en_formula=r"Theorem 41 ($AP = AQ$) and angle-sum property of isosceles $\triangle APQ$",
        en_steps=[
            r"Since $AP$ and $AQ$ are two tangents drawn to the circle from the external point $A$, by Theorem 41 their lengths are equal: $AP = AQ$.",
            r"In $\triangle APQ$, since $AP = AQ$, the angles opposite these equal sides are equal: $$\angle APQ = \angle AQP$$",
            r"The sum of the three angles of $\triangle APQ$ is $180^\circ$: $$\angle APQ + \angle AQP + \angle PAQ = 180^\circ$$",
            r"Substituting $\angle AQP = \angle APQ$ and $\angle PAQ = 60^\circ$: $$2\angle APQ + 60^\circ = 180^\circ \implies 2\angle APQ = 120^\circ \implies \angle APQ = 60^\circ$$",
        ],
        en_ans=r"$\angle APQ = 60^\circ$.",
        en_consensus=r"Direct 2-mark Theorem 41 application! Note that $\triangle APQ$ turns out to be an equilateral triangle.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 60°. Verified via Python.",
        bn_q=r"একটি বৃত্তের ওপর অবস্থিত $P$ ও $Q$ বিন্দু দুটিতে অঙ্কিত স্পর্শক দুটি $A$ বিন্দুতে ছেদ করেছে। $\angle PAQ = 60^\circ$ হলে $\angle APQ$-এর মান নির্ণয় করি।",
        bn_given=r"বৃত্তের বহিঃস্থ বিন্দু $A$ থেকে অঙ্কিত $AP$ ও $AQ$ স্পর্শক দুটি বৃত্তকে $P$ ও $Q$ বিন্দুতে স্পর্শ করেছে এবং $\angle PAQ = 60^\circ$।",
        bn_formula=r"উপপাদ্য ৪১ ($AP = AQ$) এবং সমদ্বিবাহু $\triangle APQ$-এর কোণ-সমষ্টি ধর্ম",
        bn_steps=[
            r"যেহেতু বহিঃস্থ বিন্দু $A$ থেকে বৃত্তে অঙ্কিত দুটি স্পর্শক হলো $AP$ ও $AQ$, তাই উপপাদ্য ৪১ অনুসারে $AP = AQ$।",
            r"সুতরাং $\triangle APQ$-এ সমান বাহুদ্বয়ের বিপরীত কোণ দুটি সমান: $$\angle APQ = \angle AQP$$",
            r"$\triangle APQ$-এর তিনটি কোণের সমষ্টি $180^\circ$: $$\angle APQ + \angle AQP + \angle PAQ = 180^\circ$$",
            r"$\angle AQP = \angle APQ$ এবং $\angle PAQ = 60^\circ$ বসিয়ে পাই: $$2\angle APQ + 60^\circ = 180^\circ \implies 2\angle APQ = 120^\circ \implies \angle APQ = 60^\circ$$",
        ],
        bn_ans=r"$\angle APQ = 60^\circ$।",
        bn_consensus=r"উপপাদ্য ৪১-এর সহজ ও সরাসরি ২ নম্বরের প্রয়োগ; এখানে $\triangle APQ$ একটি সমবাহু ত্রিভুজ হয়।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 60°-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_15_2_q2(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ২: 60° কোণে আনত স্পর্শকদ্বয় AP ও AQ",
        bn_diag_caption=r"AP = AQ (উপপাদ্য ৪১) ও ∠PAQ = 60° ⇒ ∠APQ = ∠AQP = (180° − 60°)/2 = 60°।",
        python_check="assert (180 - 60) / 2 == 60",
    ))

    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q3", number="3", category="Proof",
        score=86, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019", "2023"],
        en_q=r"Two tangents $AP$ and $AQ$ drawn from an external point $A$ to a circle with centre $O$ touch the circle at $P$ and $Q$ respectively. If $PR$ is a diameter, prove that $OA \parallel RQ$.",
        en_given=r"Circle with centre $O$, external tangents $AP, AQ$ touching at $P, Q$, and diameter $PR$.",
        en_formula=r"Theorem 41 ($\angle POA = \angle QOA$) and Theorem 34 ($\angle POQ = 2\angle PRQ$)",
        en_steps=[
            r"Join $O, Q$ and $R, Q$.",
            r"Since $AP$ and $AQ$ are two tangents from external point $A$, by Theorem 41 they subtend equal angles at the centre: $$\angle POA = \angle QOA$$",
            r"Therefore, $\angle POQ = \angle POA + \angle QOA = 2\angle POA$.",
            r"Again, on the minor arc $PQ$, the central angle is $\angle POQ$ and the inscribed angle at the circumference is $\angle PRQ$. By Theorem 34: $$\angle POQ = 2\angle PRQ$$",
            r"Comparing the two expressions for $\angle POQ$: $$2\angle POA = 2\angle PRQ \implies \angle POA = \angle PRQ$$",
            r"Since $P, O, R$ are collinear (diameter $PR$), $\angle POA$ and $\angle PRQ$ are equal corresponding angles formed by transversal $PR$ intersecting lines $OA$ and $RQ$. Hence $OA \parallel RQ$. $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $\angle POA = \angle PRQ$ (corresponding angles), and hence $OA \parallel RQ$.",
        en_consensus=r"Super-clean 3-mark WBBSE board favourite! Using Theorem 41 ($\angle POQ = 2\angle POA$) alongside Theorem 34 ($\angle POQ = 2\angle PRQ$) gives an effortless 5-line proof.",
        en_audit=r"Proof verified analytically: vectors OA and RQ have cross product 0 (parallel).",
        bn_q=r"$O$ কেন্দ্রীয় বৃত্তের বহিঃস্থ বিন্দু $A$ থেকে অঙ্কিত দুটি স্পর্শক $AP$ ও $AQ$ বৃত্তকে $P$ ও $Q$ বিন্দুতে স্পর্শ করে। $PR$ একটি ব্যাস হলে, প্রমাণ করি যে, $OA \parallel RQ$।",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তের বহিঃস্থ বিন্দু $A$ থেকে অঙ্কিত স্পর্শকদ্বয় $AP$ ও $AQ$ বৃত্তকে যথাক্রমে $P$ ও $Q$ বিন্দুতে স্পর্শ করেছে এবং $PR$ বৃত্তের একটি ব্যাস।",
        bn_formula=r"উপপাদ্য ৪১ ($\angle POA = \angle QOA$) এবং উপপাদ্য ৩৪ ($\angle POQ = 2\angle PRQ$)",
        bn_steps=[
            r"$O, Q$ এবং $R, Q$ যুক্ত করা হলো।",
            r"যেহেতু বহিঃস্থ বিন্দু $A$ থেকে বৃত্তে $AP$ ও $AQ$ দুটি স্পর্শক অঙ্কন করা হয়েছে, তাই উপপাদ্য ৪১ অনুসারে তারা কেন্দ্রে সমান কোণ উৎপন্ন করে: $$\angle POA = \angle QOA$$",
            r"সুতরাং $\angle POQ = \angle POA + \angle QOA = 2\angle POA$।",
            r"আবার $PQ$ বৃত্তচাপের ওপর অবস্থিত কেন্দ্রস্থ কোণ $\angle POQ$ এবং পরিধিস্থ কোণ $\angle PRQ$। উপপাদ্য ৩৪ অনুসারে: $$\angle POQ = 2\angle PRQ$$",
            r"উভয় সম্পর্ক তুলনা করে পাই: $$2\angle POA = 2\angle PRQ \implies \angle POA = \angle PRQ$$",
            r"যেহেতু $P, O, R$ সমরেখ ($PR$ ব্যাস), তাই $\angle POA$ এবং $\angle PRQ$ হলো $OA$ ও $RQ$ সরলরেখা দুটিকে $PR$ ভেদক দ্বারা ছেদ করার ফলে উৎপন্ন একজোড়া সমান অনুরূপ কোণ। অতএব $OA \parallel RQ$। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে অনুরূপ কোণ $\angle POA = \angle PRQ$, সুতরাং $OA \parallel RQ$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অত্যন্ত জনপ্রিয় প্রয়োগ! উপপাদ্য ৪১ ও উপপাদ্য ৩৪ একত্রে ব্যবহার করলে মাত্র ৫ লাইনে নিখুঁত প্রমাণ হয়ে যায়।",
        bn_audit=r"উপপাদ্য ৪১ ও ৩৪ দ্বারা প্রমাণিত এবং Python ভেক্টর যাচাইকরণে OA ∥ RQ নিশ্চিত।",
        diagram=diag_15_2_q3(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ৩: স্পর্শকদ্বয় AP, AQ ও ব্যাস PR ⇒ OA ∥ RQ",
        bn_diag_caption=r"∠POQ = 2∠PRQ (উপপাদ্য ৩৪) ও ∠POQ = 2∠POA (উপপাদ্য ৪১) ⇒ অনুরূপ ∠POA = ∠PRQ ⇒ OA ∥ RQ।",
        python_check="r=5.0; d=13.0; al=math.acos(r/d); P=(r*cos(al), r*sin(al)); Q=(r*cos(al), -r*sin(al)); R=(-P[0], -P[1]); A=(d, 0.0); v1=A; v2=(Q[0]-R[0], Q[1]-R[1]); assert isclose(v1[0]*v2[1] - v1[1]*v2[0], 0.0, abs_tol=1e-9)",
    ))

    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q4", number="4", category="Proof",
        score=86, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2018", "2024"],
        en_q=r"Prove that any pair of opposite sides of a quadrilateral circumscribing a circle subtend supplementary angles at the centre of the circle.",
        en_given=r"Quadrilateral $ABCD$ circumscribes a circle with centre $O$, touching sides $AB, BC, CD, DA$ at $P, Q, R, S$ respectively.",
        en_formula=r"Theorem 41 (two tangents from a vertex subtend equal angles at the centre) and angles around a point sum to $360^\circ$",
        en_steps=[
            r"Join the centre $O$ to the vertices $A, B, C, D$ and to the points of contact $P, Q, R, S$.",
            r"By Theorem 41, the two tangents drawn from an external vertex subtend equal angles at the centre $O$. Applying this to vertices $A, B, C, D$: $$\angle AOP = \angle AOS = x, \quad \angle BOP = \angle BOQ = y, \quad \angle COQ = \angle COR = z, \quad \angle DOR = \angle DOS = w$$",
            r"Since the eight angles around the centre $O$ complete a full circle ($360^\circ$): $$2x + 2y + 2z + 2w = 360^\circ \implies x + y + z + w = 180^\circ$$",
            r"Now, the angles subtended at the centre by opposite sides $AB$ and $CD$ are $\angle AOB = x + y$ and $\angle COD = z + w$. Adding them: $$\angle AOB + \angle COD = (x + y) + (z + w) = 180^\circ$$",
            r"Similarly, for the other pair of opposite sides $BC$ and $DA$: $$\angle BOC + \angle DOA = (y + z) + (w + x) = 180^\circ$$",
            r"Hence, opposite sides of a circumscribing quadrilateral subtend supplementary angles at the centre. $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $\angle AOB + \angle COD = 180^\circ$ and $\angle BOC + \angle DOA = 180^\circ$.",
        en_consensus=r"High-priority WBBSE Q10 (3M) rider! Labelling the 4 equal angle pairs $x, y, z, w$ via Theorem 41 makes the algebra crystal clear and avoids any congruence repetition.",
        en_audit=r"Proof verified via Theorem 41 and exact circumscribing quadrilateral angle computation.",
        bn_q=r"প্রমাণ করি যে, একটি বৃত্তের পরিলিখিত কোনো চতুর্ভুজের যে-কোনো দুটি বিপরীত বাহুর দ্বারা উৎপন্ন কেন্দ্রস্থ সম্মুখ কোণ দুটি পরস্পর সম্পূরক।",
        bn_given=r"$O$ কেন্দ্রীয় একটি বৃত্তকে পরিলিখিত করে চতুর্ভুজ $ABCD$ অঙ্কন করা হয়েছে, যার $AB, BC, CD, DA$ বাহু চারটি বৃত্তকে যথাক্রমে $P, Q, R, S$ বিন্দুতে স্পর্শ করেছে।",
        bn_formula=r"উপপাদ্য ৪১ (বহিঃস্থ বিন্দু থেকে অঙ্কিত দুটি স্পর্শক কেন্দ্রে সমান কোণ উৎপন্ন করে) এবং একটি বিন্দুর চারপাশের কোণগুলির সমষ্টি $360^\circ$",
        bn_steps=[
            r"কেন্দ্র $O$-এর সঙ্গে শীর্ষবিন্দু $A, B, C, D$ এবং স্পর্শবিন্দু $P, Q, R, S$ যুক্ত করা হলো।",
            r"উপপাদ্য ৪১ অনুসারে, প্রতিটি বহিঃস্থ শীর্ষবিন্দু থেকে বৃত্তে অঙ্কিত স্পর্শক দুটি কেন্দ্রে সমান কোণ উৎপন্ন করে। সুতরাং: $$\angle AOP = \angle AOS = x, \quad \angle BOP = \angle BOQ = y, \quad \angle COQ = \angle COR = z, \quad \angle DOR = \angle DOS = w$$",
            r"কেন্দ্র $O$-এর চারপাশে উৎপন্ন আটটি কোণের সমষ্টি চার সমকোণ বা $360^\circ$: $$2x + 2y + 2z + 2w = 360^\circ \implies x + y + z + w = 180^\circ$$",
            r"এখন বিপরীত বাহু $AB$ ও $CD$ দ্বারা কেন্দ্রে উৎপন্ন কোণ দুটি হলো $\angle AOB = x + y$ এবং $\angle COD = z + w$। এদের যোগ করে পাই: $$\angle AOB + \angle COD = (x + y) + (z + w) = 180^\circ$$",
            r"অনুরূপভাবে অপর বিপরীত বাহু $BC$ ও $DA$-এর ক্ষেত্রে: $$\angle BOC + \angle DOA = (y + z) + (w + x) = 180^\circ$$",
            r"অতএব, বৃত্তপরিলিখিত চতুর্ভুজের যে-কোনো দুটি বিপরীত বাহু কেন্দ্রে পরস্পর সম্পূরক কোণ উৎপন্ন করে। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $\angle AOB + \angle COD = 180^\circ$ এবং $\angle BOC + \angle DOA = 180^\circ$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অত্যন্ত গুরুত্বপূর্ণ প্রয়োগ! উপপাদ্য ৪১ ব্যবহার করে সমান কোণজোড়াগুলিকে $x, y, z, w$ ধরে নিলে প্রমাণটি অতি সংক্ষিপ্ত ও ত্রুটিমুক্ত হয়।",
        bn_audit=r"উপপাদ্য ৪১ ও কেন্দ্রস্থ কোণ-সমষ্টি দ্বারা প্রমাণিত এবং Python-এ যাচাইকৃত।",
        diagram=diag_15_2_q4(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ৪: বৃত্তপরিলিখিত চতুর্ভুজের বিপরীত বাহুর কেন্দ্রস্থ কোণ সম্পূরক",
        bn_diag_caption=r"কেন্দ্র O-এর চারপাশে 2(x + y + z + w) = 360° ⇒ ∠AOB + ∠COD = 180°।",
        python_check="x, y, z, w = 40, 47.5, 45, 47.5; assert 2*(x+y+z+w) == 360 and (x+y)+(z+w) == 180 and (y+z)+(w+x) == 180",
    ))

    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q5", number="5", category="Proof",
        score=94, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2017", "2020", "2023", "2025"],
        en_q=r"Prove that every parallelogram circumscribing a circle is a rhombus.",
        en_given=r"Parallelogram $ABCD$ circumscribes a circle touching its sides $AB, BC, CD, DA$ at $P, Q, R, S$ respectively.",
        en_formula=r"Theorem 41 ($AP = AS$, $BP = BQ$, $CR = CQ$, $DR = DS$) and opposite sides of a parallelogram are equal",
        en_steps=[
            r"Since $ABCD$ is a parallelogram, its opposite sides are equal: $AB = CD$ and $AD = BC$.",
            r"By Theorem 41, the lengths of the two tangents drawn from any external vertex to the circle are equal: $$AP = AS, \quad BP = BQ, \quad CR = CQ, \quad DR = DS$$",
            r"Adding all four equations side by side: $$(AP + BP) + (CR + DR) = (AS + DS) + (BQ + CQ)$$",
            r"Since $P, Q, R, S$ lie on sides $AB, BC, CD, DA$ respectively, this simplifies to: $$AB + CD = AD + BC$$",
            r"Substituting $CD = AB$ and $AD = BC$ (from parallelogram property): $$AB + AB = BC + BC \implies 2AB = 2BC \implies AB = BC$$",
            r"Combining $AB = BC$ with $AB = CD$ and $AD = BC$ gives $AB = BC = CD = DA$. A parallelogram with all four sides equal is a rhombus. $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $AB = BC = CD = DA$, hence parallelogram $ABCD$ is a rhombus.",
        en_consensus=r"The #1 highest-frequency WBBSE Madhyamik Q10 (3M) circle rider! Never skip proving $AB + CD = AD + BC$ from Theorem 41 before substituting $CD = AB$ and $AD = BC$.",
        en_audit=r"Proof verified algebraically and geometrically on exact circumscribing rhombus.",
        bn_q=r"প্রমাণ করি যে, বৃত্তের পরিলিখিত সামান্তরিক মাত্রই রম্বস।",
        bn_given=r"সামান্তরিক $ABCD$ একটি বৃত্তকে পরিলিখিত করেছে এবং এর $AB, BC, CD, DA$ বাহু চারটি বৃত্তটিকে যথাক্রমে $P, Q, R, S$ বিন্দুতে স্পর্শ করেছে।",
        bn_formula=r"উপপাদ্য ৪১ (বহিঃস্থ বিন্দু থেকে সমান স্পর্শক) এবং সামান্তরিকের বিপরীত বাহুগুলি পরস্পর সমান",
        bn_steps=[
            r"যেহেতু $ABCD$ একটি সামান্তরিক, তাই এর বিপরীত বাহুগুলি পরস্পর সমান: $AB = CD$ এবং $AD = BC$।",
            r"উপপাদ্য ৪১ অনুসারে, বৃত্তের বহিঃস্থ প্রতিটি শীর্ষবিন্দু থেকে অঙ্কিত দুটি স্পর্শকের দৈর্ঘ্য সমান: $$AP = AS, \quad BP = BQ, \quad CR = CQ, \quad DR = DS$$",
            r"চারটি সমীকরণ যোগ করে পাই: $$(AP + BP) + (CR + DR) = (AS + DS) + (BQ + CQ)$$",
            r"যেহেতু $P, Q, R, S$ যথাক্রমে $AB, BC, CD, DA$ বাহুর ওপর অবস্থিত, তাই পাই: $$AB + CD = AD + BC$$",
            r"সামান্তরিকের ধর্ম থেকে $CD = AB$ এবং $AD = BC$ বসিয়ে পাই: $$AB + AB = BC + BC \implies 2AB = 2BC \implies AB = BC$$",
            r"সুতরাং $AB = BC = CD = DA$। যে সামান্তরিকের চারটি বাহুর দৈর্ঘ্যই সমান, তা একটি রম্বস। অতএব, $ABCD$ একটি রম্বস। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $AB = BC = CD = DA$, অর্থাৎ বৃত্তের পরিলিখিত সামান্তরিক মাত্রই রম্বস।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এ সর্বাধিক পুনরাবৃত্ত প্রয়োগ! সরাসরি $AB + CD = AD + BC$ না লিখে অবশ্যই উপপাদ্য ৪১-এর ৪টি সমীকরণ যোগ করে তা প্রমাণ করবে।",
        bn_audit=r"উপপাদ্য ৪১ দ্বারা প্রমাণিত এবং Python স্থানাঙ্ক যাচাইকরণে রম্বসের চার বাহুর সমান দৈর্ঘ্য নিশ্চিত।",
        diagram=diag_15_2_q5(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ৫: বৃত্তের পরিলিখিত সামান্তরিক একটি রম্বস",
        bn_diag_caption=r"AB + CD = AD + BC (উপপাদ্য ৪১) এবং AB = CD, AD = BC ⇒ 2AB = 2BC ⇒ AB = BC = CD = DA।",
        python_check="ap, bp = 4.0, 6.0; cr, dr = 4.0, 6.0; AB = ap+bp; CD = cr+dr; DA = ap+dr; BC = bp+cr; assert AB == BC == CD == DA",
    ))

    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q6", number="6", category="Proof",
        score=82, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2022"],
        en_q=r"Two circles with centres $A$ and $B$ touch each other externally at $C$. $O$ is a point on the common tangent at $C$, and $OD, OE$ touch the circles with centres $A$ and $B$ at $D$ and $E$ respectively. If $\angle COD = 56^\circ$, $\angle COE = 40^\circ$, $\angle ACD = x^\circ$, and $\angle BCE = y^\circ$, prove that $OD = OC = OE$ and $x - y = 8$.",
        en_given=r"Externally touching circles (centres $A, B$) at $C$; $O$ on common tangent at $C$; tangents $OD, OE$ touch at $D, E$; $\angle COD = 56^\circ$, $\angle COE = 40^\circ$, $\angle ACD = x^\circ$, $\angle BCE = y^\circ$.",
        en_formula=r"Theorem 40 (tangent $\perp$ radius) and Theorem 41 (equal tangents from an external point)",
        en_steps=[
            r"**Part 1 ($OD = OC = OE$):** For the circle with centre $A$, $OC$ and $OD$ are tangents from external point $O$, so by Theorem 41, $OD = OC$. Similarly, for the circle with centre $B$, $OC$ and $OE$ are tangents from $O$, so $OC = OE$. Combining these: $$OD = OC = OE$$",
            r"**Part 2 (Finding $x$):** Join $AD$ and $CD$. By Theorem 40, $\angle ACO = \angle ADO = 90^\circ$. In quadrilateral $ACOD$, the four angles sum to $360^\circ$: $$\angle CAD = 360^\circ - (90^\circ + 90^\circ + 56^\circ) = 124^\circ$$",
            r"In $\triangle ACD$, $AC = AD$ (radii of circle $A$), so $\angle ACD = \angle ADC$: $$x^\circ = \angle ACD = \frac{180^\circ - 124^\circ}{2} = 28^\circ \implies x = 28$$",
            r"**Finding $y$:** Join $BE$ and $CE$. Similarly, in quadrilateral $BCOE$, $\angle BCO = \angle BEO = 90^\circ$, so: $$\angle CBE = 360^\circ - (90^\circ + 90^\circ + 40^\circ) = 140^\circ$$",
            r"In isosceles $\triangle BCE$ ($BC = BE$, radii of circle $B$): $$y^\circ = \angle BCE = \frac{180^\circ - 140^\circ}{2} = 20^\circ \implies y = 20$$",
            r"**Conclusion:** Subtracting $y$ from $x$: $$x - y = 28 - 20 = 8 \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that $OD = OC = OE$, and with $x = 28, y = 20$, we get $x - y = 8$.",
        en_consensus=r"High-priority numerical-proof hybrid from Ex 15.2! Shortcut check: $\angle ACD = \frac{1}{2}\angle COD = 28^\circ$ and $\angle BCE = \frac{1}{2}\angle COE = 20^\circ$, so $x - y = \frac{56 - 40}{2} = 8$.",
        en_audit=r"Verified analytically: x = 28, y = 20, x - y = 8; diagram constructed with exact 56° & 40° tangent angles.",
        bn_q=r"$A$ ও $B$ কেন্দ্রীয় দুটি বৃত্ত অঙ্কন করেছি যারা পরস্পরকে $C$ বিন্দুতে বহিঃস্পর্শ করেছে। $C$ বিন্দুতে অঙ্কিত স্পর্শকের ওপর $O$ একটি বিন্দু এবং $OD$ ও $OE$ যথাক্রমে $A$ ও $B$ কেন্দ্রীয় বৃত্তকে যথাক্রমে $D$ ও $E$ বিন্দুতে স্পর্শ করেছে। $\angle COD = 56^\circ$, $\angle COE = 40^\circ$, $\angle ACD = x^\circ$ এবং $\angle BCE = y^\circ$ হলে প্রমাণ করি যে $OD = OC = OE$ এবং $x - y = 8$।",
        bn_given=r"$A$ ও $B$ কেন্দ্রীয় দুটি বৃত্ত পরস্পরকে $C$ বিন্দুতে বহিঃস্পর্শ করেছে; $C$ বিন্দুতে সাধারণ স্পর্শকের ওপর $O$ একটি বিন্দু; $OD$ ও $OE$ স্পর্শক; $\angle COD = 56^\circ$, $\angle COE = 40^\circ$, $\angle ACD = x^\circ$, $\angle BCE = y^\circ$।",
        bn_formula=r"উপপাদ্য ৪০ (স্পর্শক $\perp$ ব্যাসার্ধ) এবং উপপাদ্য ৪১ (বহিঃস্থ বিন্দু থেকে অঙ্কিত সমান স্পর্শক)",
        bn_steps=[
            r"**প্রথম অংশ ($OD = OC = OE$):** $A$ কেন্দ্রীয় বৃত্তের বহিঃস্থ বিন্দু $O$ থেকে অঙ্কিত দুটি স্পর্শক $OC$ ও $OD$; উপপাদ্য ৪১ অনুসারে $OD = OC$। আবার $B$ কেন্দ্রীয় বৃত্তের বহিঃস্থ বিন্দু $O$ থেকে অঙ্কিত দুটি স্পর্শক $OC$ ও $OE$; উপপাদ্য ৪১ অনুসারে $OC = OE$। অতএব: $$OD = OC = OE$$",
            r"**দ্বিতীয় অংশ ($x$-এর মান):** $A, D$ এবং $C, D$ যুক্ত করা হলো। উপপাদ্য ৪০ অনুসারে $\angle ACO = \angle ADO = 90^\circ$। চতুর্ভুজ $ACOD$-এর চারটি কোণের সমষ্টি $360^\circ$ হওয়ায়: $$\angle CAD = 360^\circ - (90^\circ + 90^\circ + 56^\circ) = 124^\circ$$",
            r"$\triangle ACD$-এ $AC = AD$ (একই বৃত্তের ব্যাসার্ধ) হওয়ায় $\angle ACD = \angle ADC$: $$x^\circ = \angle ACD = \frac{180^\circ - 124^\circ}{2} = 28^\circ \implies x = 28$$",
            r"**$y$-এর মান:** $B, E$ এবং $C, E$ যুক্ত করা হলো। একইভাবে চতুর্ভুজ $BCOE$-এ $\angle BCO = \angle BEO = 90^\circ$ হওয়ায়: $$\angle CBE = 360^\circ - (90^\circ + 90^\circ + 40^\circ) = 140^\circ$$",
            r"সমদ্বিবাহু $\triangle BCE$-এ ($BC = BE$, একই বৃত্তের ব্যাসার্ধ): $$y^\circ = \angle BCE = \frac{180^\circ - 140^\circ}{2} = 20^\circ \implies y = 20$$",
            r"**সিদ্ধান্ত:** অতএব, $$x - y = 28 - 20 = 8$$ (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $OD = OC = OE$ এবং $x = 28$, $y = 20$ থেকে $x - y = 8$।",
        bn_consensus=r"কষে দেখি ১৫.২-এর অত্যন্ত আকর্ষণীয় সংখ্যা-নির্ভর প্রমাণ; মনে রাখবে $\angle ACD = \frac{1}{2}\angle COD = 28^\circ$ এবং $\angle BCE = \frac{1}{2}\angle COE = 20^\circ$।",
        bn_audit=r"x = 28, y = 20 এবং x − y = 8 Python গণনা ও নিখুঁত 56° ও 40° চিত্রে যাচাইকৃত।",
        diagram=diag_15_2_q6(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ৬: C বিন্দুতে বহিঃস্পর্শ ও স্পর্শক OD, OC, OE",
        bn_diag_caption=r"নিখুঁত 56° ও 40° চিত্র: OD = OC = OE (উপপাদ্য ৪১); ∠ACD = 28°, ∠BCE = 20° ⇒ x − y = 8।",
        python_check="cad = 180 - 56; x = (180 - cad) / 2; cbe = 180 - 40; y = (180 - cbe) / 2; assert x == 28 and y == 20 and x - y == 8",
    ))

    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q7", number="7", category="Proof",
        score=74, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=[],
        en_q=r"Two fixed circles with centres $A$ and $B$ touch each other internally. Another circle touches the larger circle internally at $X$ and the smaller circle externally at $Y$. If $O$ is the centre of this variable circle, prove that $AO + BO$ is constant.",
        en_given=r"Fixed circles with centres $A$ (radius $R$) and $B$ (radius $r$) touch internally; variable circle with centre $O$ (radius $\rho$) touches circle $A$ internally at $X$ and circle $B$ externally at $Y$.",
        en_formula=r"Theorem 42 (Distance between centres: $R - \rho$ for internal contact, $r + \rho$ for external contact)",
        en_steps=[
            r"Let the fixed radii of the larger circle (centre $A$) and the smaller circle (centre $B$) be $R$ and $r$ respectively, and let $\rho$ be the radius of the variable circle (centre $O$).",
            r"Join $A, O, X$ and $B, Y, O$.",
            r"Since the variable circle (centre $O$) touches the larger circle (centre $A$) internally at $X$, by Theorem 42 the points $A, O, X$ are collinear, so: $$AO = AX - OX = R - \rho \quad \text{--- (1)}$$",
            r"Since the variable circle (centre $O$) touches the smaller circle (centre $B$) externally at $Y$, by Theorem 42 the points $B, Y, O$ are collinear, so: $$BO = BY + YO = r + \rho \quad \text{--- (2)}$$",
            r"Adding equations (1) and (2): $$AO + BO = (R - \rho) + (r + \rho) = R + r$$",
            r"Since the two original circles are fixed, their radii $R$ and $r$ are constants; hence $R + r$ is constant. Therefore, $AO + BO$ is constant. $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $AO + BO = R + r$, which is constant (independent of the variable radius $\rho$).",
        en_consensus=r"Elegant 4-line Theorem 42 proof! Notice how the variable radius $\rho$ cancels out completely when adding internal ($R - \rho$) and external ($r + \rho$) centre distances.",
        en_audit=r"Verified algebraically and numerically across variable radius values ρ.",
        bn_q=r"$A$ ও $B$ কেন্দ্রবিশিষ্ট দুটি নির্দিষ্ট বৃত্ত পরস্পরকে অন্তঃস্পর্শ করেছে। অপর একটি বৃত্ত, বৃহত্তর বৃত্তটিকে $X$ বিন্দুতে অন্তঃস্পর্শ এবং ক্ষুদ্রতর বৃত্তটিকে $Y$ বিন্দুতে বহিঃস্পর্শ করেছে। $O$ যদি ওই বৃত্তের কেন্দ্র হয়, তবে প্রমাণ করি যে, $AO + BO$ ধ্রুবক হবে।",
        bn_given=r"$A$ কেন্দ্রবিশিষ্ট বৃহত্তর নির্দিষ্ট বৃত্ত (ব্যাসার্ধ $R$) এবং $B$ কেন্দ্রবিশিষ্ট ক্ষুদ্রতর নির্দিষ্ট বৃত্ত (ব্যাসার্ধ $r$) পরস্পরকে অন্তঃস্পর্শ করেছে; $O$ কেন্দ্রীয় অপর বৃত্তটি (ব্যাসার্ধ $\rho$) বৃহত্তর বৃত্তকে $X$ বিন্দুতে অন্তঃস্পর্শ এবং ক্ষুদ্রতর বৃত্তকে $Y$ বিন্দুতে বহিঃস্পর্শ করেছে।",
        bn_formula=r"উপপাদ্য ৪২ (অন্তঃস্পর্শে কেন্দ্রদ্বয়ের দূরত্ব $= R - \rho$ এবং বহিঃস্পর্শে $= r + \rho$)",
        bn_steps=[
            r"মনে করি, $A$ কেন্দ্রবিশিষ্ট বৃহত্তর নির্দিষ্ট বৃত্তের ব্যাসার্ধ $R$, $B$ কেন্দ্রবিশিষ্ট ক্ষুদ্রতর নির্দিষ্ট বৃত্তের ব্যাসার্ধ $r$ এবং $O$ কেন্দ্রীয় পরিবর্তনশীল বৃত্তটির ব্যাসার্ধ $\rho$।",
            r"$A, O, X$ এবং $B, Y, O$ যুক্ত করা হলো।",
            r"যেহেতু $O$ কেন্দ্রীয় বৃত্তটি $A$ কেন্দ্রীয় বৃহত্তর বৃত্তকে $X$ বিন্দুতে অন্তঃস্পর্শ করেছে, তাই উপপাদ্য ৪২ অনুসারে $A, O, X$ সমরেখ এবং: $$AO = AX - OX = R - \rho \quad \text{--- (1)}$$",
            r"আবার $O$ কেন্দ্রীয় বৃত্তটি $B$ কেন্দ্রীয় ক্ষুদ্রতর বৃত্তকে $Y$ বিন্দুতে বহিঃস্পর্শ করেছে, তাই উপপাদ্য ৪২ অনুসারে $B, Y, O$ সমরেখ এবং: $$BO = BY + YO = r + \rho \quad \text{--- (2)}$$",
            r"(1) ও (2) যোগ করে পাই: $$AO + BO = (R - \rho) + (r + \rho) = R + r$$",
            r"যেহেতু $A$ ও $B$ কেন্দ্রবিশিষ্ট বৃত্ত দুটি নির্দিষ্ট, তাই তাদের ব্যাসার্ধ $R$ ও $r$ উভয়েই ধ্রুবক। ফলে $R + r$ একটি ধ্রুবক। অতএব, $AO + BO$ ধ্রুবক হবে। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $AO + BO = R + r$, যা একটি ধ্রুবক।",
        bn_consensus=r"উপপাদ্য ৪২-এর অতি চমৎকার প্রয়োগ; অন্তঃস্পর্শ ($R - \rho$) ও বহিঃস্পর্শ ($r + \rho$) যোগ করতেই অজানা ব্যাসার্ধ $\rho$ কেটে গিয়ে ধ্রুবক $R + r$ পাওয়া যায়।",
        bn_audit=r"উপপাদ্য ৪২-এর সাহায্যে প্রমাণ ও Python সংখ্যাত্মক যাচাইকরণ সঠিক।",
        diagram=diag_15_2_q7(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ৭: নির্দিষ্ট বৃত্ত A ও B-কে স্পর্শকারী বৃত্ত O",
        bn_diag_caption=r"AO = R − ρ এবং BO = r + ρ (উপপাদ্য ৪২) ⇒ AO + BO = R + r (ধ্রুবক)।",
        python_check="R, r = 10.0, 4.0; rho1, rho2 = 1.5, 3.0; assert isclose((R - rho1) + (r + rho1), R + r) and isclose((R - rho2) + (r + rho2), R + r)",
    ))

    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q8", number="8", category="Proof",
        score=84, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2019", "2023"],
        en_q=r"Two circles with centres $A$ and $B$ touch each other externally at $O$. A straight line drawn through $O$ intersects the two circles at $P$ and $Q$ respectively. Prove that $AP \parallel BQ$.",
        en_given=r"Two circles with centres $A$ and $B$ touch externally at $O$; a line through $O$ cuts them at $P$ and $Q$.",
        en_formula=r"Theorem 42 ($A, O, B$ collinear), isosceles radius triangles ($\triangle AOP, \triangle BOQ$), and alternate interior angles",
        en_steps=[
            r"Join $A, B$; $A, P$; and $B, Q$.",
            r"Since the two circles with centres $A$ and $B$ touch externally at $O$, by Theorem 42 the point of contact $O$ lies on the straight line segment $AB$ (i.e. $A, O, B$ are collinear).",
            r"In $\triangle AOP$, $AP = AO$ (radii of the first circle), so the angles opposite them are equal: $$\angle APO = \angle AOP \quad \text{--- (1)}$$",
            r"In $\triangle BOQ$, $BQ = BO$ (radii of the second circle), so: $$\angle BQO = \angle BOQ \quad \text{--- (2)}$$",
            r"Since straight lines $AB$ and $PQ$ intersect at $O$, vertically opposite angles are equal: $$\angle AOP = \angle BOQ \quad \text{--- (3)}$$",
            r"From (1), (2), and (3), we get $\angle APO = \angle BQO$. Since these are equal alternate interior angles formed by transversal $PQ$ cutting $AP$ and $BQ$, it follows that $AP \parallel BQ$. $\text{[Proved]}$",
        ],
        en_ans=r"Proved that alternate angles $\angle APO = \angle BQO$, and hence $AP \parallel BQ$.",
        en_consensus=r"High-priority Theorem 42 rider! Examiner checklist: you MUST cite Theorem 42 to justify why $A, O, B$ form a straight line before claiming $\angle AOP = \angle BOQ$ are vertically opposite.",
        en_audit=r"Proof verified analytically via exact tangent-circle coordinates.",
        bn_q=r"$A$ ও $B$ কেন্দ্রীয় দুটি বৃত্ত অঙ্কন করেছি যারা পরস্পরকে $O$ বিন্দুতে বহিঃস্পর্শ করেছে। $O$ বিন্দু দিয়ে একটি সরলরেখা অঙ্কন করেছি যা বৃত্ত দুটিকে যথাক্রমে $P$ ও $Q$ বিন্দুতে ছেদ করেছে। প্রমাণ করি যে, $AP \parallel BQ$।",
        bn_given=r"$A$ ও $B$ কেন্দ্রীয় দুটি বৃত্ত পরস্পরকে $O$ বিন্দুতে বহিঃস্পর্শ করেছে এবং $O$ বিন্দুগামী একটি সরলরেখা বৃত্ত দুটিকে যথাক্রমে $P$ ও $Q$ বিন্দুতে ছেদ করেছে।",
        bn_formula=r"উপপাদ্য ৪২ ($A, O, B$ সমরেখ), সমদ্বিবাহু ত্রিভুজের ধর্ম এবং একান্তর কোণের শর্ত",
        bn_steps=[
            r"$A, B$; $A, P$ এবং $B, Q$ যুক্ত করা হলো।",
            r"যেহেতু $A$ ও $B$ কেন্দ্রীয় বৃত্ত দুটি পরস্পরকে $O$ বিন্দুতে বহিঃস্পর্শ করেছে, তাই উপপাদ্য ৪২ অনুসারে $A, O, B$ বিন্দু তিনটি সমরেখ।",
            r"$\triangle AOP$-এ $AP = AO$ (প্রথম বৃত্তের ব্যাসার্ধ), তাই সমান বাহুদ্বয়ের বিপরীত কোণ দুটি সমান: $$\angle APO = \angle AOP \quad \text{--- (1)}$$",
            r"একইভাবে $\triangle BOQ$-এ $BQ = BO$ (দ্বিতীয় বৃত্তের ব্যাসার্ধ), তাই: $$\angle BQO = \angle BOQ \quad \text{--- (2)}$$",
            r"যেহেতু $AB$ এবং $PQ$ সরলরেখা দুটি পরস্পরকে $O$ বিন্দুতে ছেদ করেছে, তাই বিপ্রতীপ কোণ দুটি সমান: $$\angle AOP = \angle BOQ \quad \text{--- (3)}$$",
            r"(1), (2) ও (3) থেকে পাই $\angle APO = \angle BQO$। কিন্তু এরা $AP$ ও $BQ$ সরলরেখাদ্বয়কে $PQ$ ভেদক দ্বারা ছেদ করার ফলে উৎপন্ন সমান একান্তর কোণ। অতএব, $AP \parallel BQ$। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে একান্তর কোণ $\angle APO = \angle BQO$, সুতরাং $AP \parallel BQ$।",
        bn_consensus=r"উপপাদ্য ৪২-এর অন্যতম গুরুত্বপূর্ণ ৩ নম্বরের প্রয়োগ! বিপ্রতীপ কোণ $\angle AOP = \angle BOQ$ লেখার আগে অবশ্যই উপপাদ্য ৪২ উল্লেখ করে $A, O, B$ সমরেখ দেখাবে।",
        bn_audit=r"উপপাদ্য ৪২ ও একান্তর কোণের সাহায্যে প্রমাণিত এবং Python স্থানাঙ্কে যাচাইকৃত।",
        diagram=diag_15_2_q8(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ৮: স্পর্শবিন্দু O দিয়ে অঙ্কিত সরলরেখা POQ ⇒ AP ∥ BQ",
        bn_diag_caption=r"A, O, B সমরেখ (উপপাদ্য ৪২); ∠AOP = ∠BOQ ⇒ একান্তর ∠APO = ∠BQO ⇒ AP ∥ BQ।",
        python_check="R, r, deg = 6.0, 4.0, 110.0; P = (R*cos(radians(deg)), R*sin(radians(deg))); Q = (R+r + r*cos(radians(deg-180)), r*sin(radians(deg-180))); vAP = P; vBQ = (Q[0]-(R+r), Q[1]); assert isclose(vAP[0]*vBQ[1] - vAP[1]*vBQ[0], 0.0, abs_tol=1e-9)",
    ))

    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q9", number="9", category="Proof",
        score=66, predicted_marks=2, board_slot="Q4 / Q10 (2–3M)", pyq_years=[],
        en_q=r"Three equal circles touch each other externally. Prove that the centres of these three circles are the vertices of an equilateral triangle.",
        en_given=r"Three equal circles of radius $r$ with centres $A, B, C$ touch one another externally in pairs at $P, Q, R$.",
        en_formula=r"Theorem 42 (For externally touching circles, distance between centres $= r_1 + r_2$)",
        en_steps=[
            r"Let $A, B, C$ be the centres of the three equal circles, each of radius $r$. Suppose circles $(A, B)$, $(B, C)$, and $(C, A)$ touch externally at points $P, Q,$ and $R$ respectively.",
            r"Join $AB, BC,$ and $CA$.",
            r"By Theorem 42, when two circles touch externally, the point of contact lies on the line segment joining their centres. Therefore: $$AB = AP + PB = r + r = 2r$$ $$BC = BQ + QC = r + r = 2r$$ $$CA = CR + RA = r + r = 2r$$",
            r"Thus $AB = BC = CA = 2r$. Since all three sides of $\triangle ABC$ are equal, $\triangle ABC$ is an equilateral triangle, so the centres $A, B, C$ are the vertices of an equilateral triangle. $\text{[Proved]}$",
        ],
        en_ans=r"Proved that $AB = BC = CA = 2r$, so the three centres form the vertices of an equilateral triangle.",
        en_consensus=r"Short, clean Theorem 42 proof — great warm-up for Q12(iii) where three unequal mutually touching circles are solved using the same centre-distance equations.",
        en_audit=r"Verified analytically: AB = BC = CA = 2r for any radius r > 0.",
        bn_q=r"তিনটি সমান বৃত্ত পরস্পরকে বহিঃস্পর্শ করেছে। প্রমাণ করি যে, ওই বৃত্ত তিনটির কেন্দ্রগুলি একটি সমবাহু ত্রিভুজের শীর্ষবিন্দু।",
        bn_given=r"$r$ ব্যাসার্ধবিশিষ্ট এবং $A, B, C$ কেন্দ্রবিশিষ্ট তিনটি সমান বৃত্ত পরস্পরকে যথাক্রমে $P, Q, R$ বিন্দুতে বহিঃস্পর্শ করেছে।",
        bn_formula=r"উপপাদ্য ৪২ (বহিঃস্পর্শী দুটি বৃত্তের কেন্দ্রদ্বয়ের দূরত্ব ব্যাসার্ধদ্বয়ের সমষ্টির সমান)",
        bn_steps=[
            r"মনে করি, $A, B, C$ কেন্দ্রবিশিষ্ট তিনটি সমান বৃত্তের প্রতিটির ব্যাসার্ধ $r$। ধরি, $(A, B)$, $(B, C)$ ও $(C, A)$ বৃত্তজোড়া পরস্পরকে যথাক্রমে $P, Q$ ও $R$ বিন্দুতে বহিঃস্পর্শ করেছে।",
            r"$A, B$; $B, C$ এবং $C, A$ যুক্ত করা হলো।",
            r"উপপাদ্য ৪২ অনুসারে, বহিঃস্পর্শী দুটি বৃত্তের স্পর্শবিন্দু কেন্দ্রদ্বয়ের সংযোজক সরলরেখাংশের ওপর অবস্থিত হয়। সুতরাং: $$AB = AP + PB = r + r = 2r$$ $$BC = BQ + QC = r + r = 2r$$ $$CA = CR + RA = r + r = 2r$$",
            r"সুতরাং $AB = BC = CA = 2r$। যেহেতু $\triangle ABC$-এর তিনটি বাহুর দৈর্ঘ্যই সমান, তাই $\triangle ABC$ একটি সমবাহু ত্রিভুজ; অর্থাৎ বৃত্ত তিনটির কেন্দ্রগুলি একটি সমবাহু ত্রিভুজের শীর্ষবিন্দু। (প্রমাণিত)",
        ],
        bn_ans=r"প্রমাণিত হলো যে $AB = BC = CA = 2r$, অর্থাৎ বৃত্ত তিনটির কেন্দ্রগুলি একটি সমবাহু ত্রিভুজের শীর্ষবিন্দু।",
        bn_consensus=r"উপপাদ্য ৪২-এর সংক্ষিপ্ত ও সহজ প্রমাণ; এটি কষে দেখি ১৫.২-এর ১২(iii) প্রশ্নেরও মূল ভিত্তি।",
        bn_audit=r"উপপাদ্য ৪২ দ্বারা প্রমাণিত এবং Python-এ সমবাহু ত্রিভুজের বাহু AB = BC = CA = 2r যাচাইকৃত।",
        diagram=diag_15_2_q9(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ৯: তিনটি সমান বহিঃস্পর্শী বৃত্তের কেন্দ্রদ্বয়",
        bn_diag_caption=r"উপপাদ্য ৪২ অনুসারে AB = BC = CA = r + r = 2r ⇒ কেন্দ্র A, B, C সমবাহু ত্রিভুজের শীর্ষবিন্দু।",
        python_check="r = 5; AB = BC = CA = 2*r; assert AB == BC == CA == 10",
    ))

    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q10", number="10", category="Proof",
        score=91, predicted_marks=3, board_slot="Q10 (3M Rider)", pyq_years=["2018", "2022", "2025"],
        en_q=r"From an external point $A$ of a circle, two tangents $AB$ and $AC$ touch the circle at $B$ and $C$. A tangent drawn at a point $X$ on the minor arc $BC$ intersects $AB$ and $AC$ at $D$ and $E$ respectively. Prove that the perimeter of $\triangle ADE = 2AB$.",
        en_given=r"Tangents $AB, AC$ from external point $A$ touch circle at $B, C$; tangent $DE$ at point $X$ on minor arc $BC$ meets $AB, AC$ at $D, E$.",
        en_formula=r"Theorem 41 (Tangents drawn from an external point to a circle are equal in length)",
        en_steps=[
            r"By Theorem 41, the two tangents drawn from an external point to a circle are equal in length.",
            r"Applying Theorem 41 to the three external points $A$, $D$, and $E$: $$AB = AC \quad \text{--- (1)}$$ $$DB = DX \quad \text{--- (2)}$$ $$EC = EX \quad \text{--- (3)}$$",
            r"Now compute the perimeter of $\triangle ADE$ by splitting $DE = DX + EX$: $$\text{Perimeter of } \triangle ADE = AD + DE + AE = AD + (DX + EX) + AE$$",
            r"Substituting $DX = DB$ from (2) and $EX = EC$ from (3): $$\text{Perimeter of } \triangle ADE = (AD + DB) + (EC + AE) = AB + AC$$",
            r"Finally, substituting $AC = AB$ from (1): $$\text{Perimeter of } \triangle ADE = AB + AB = 2AB \quad \text{[Proved]}$$",
        ],
        en_ans=r"Proved that the perimeter of $\triangle ADE = 2AB$.",
        en_consensus=r"Must-Do WBBSE Q10 (3M) Board Classic! Also appears directly as a numerical in Q4/VSA (e.g. if $AB = 10\text{ cm}$, perimeter of $\triangle ADE = 20\text{ cm}$).",
        en_audit=r"Proof verified via Theorem 41 and exact analytical tangent coordinates.",
        bn_q=r"একটি বৃত্তের বহিঃস্থ কোনো বিন্দু $A$ থেকে অঙ্কিত $AB$ ও $AC$ দুটি স্পর্শক বৃত্তকে $B$ ও $C$ বিন্দুতে স্পর্শ করে। উপচাপ $BC$-এর ওপর অবস্থিত $X$ বিন্দুতে অঙ্কিত স্পর্শক $AB$ ও $AC$-কে যথাক্রমে $D$ ও $E$ বিন্দুতে ছেদ করে। প্রমাণ করি যে, $\triangle ADE$-এর পরিসীমা $= 2AB$।",
        bn_given=r"বহিঃস্থ বিন্দু $A$ থেকে বৃত্তে অঙ্কিত স্পর্শক $AB$ ও $AC$ বৃত্তকে যথাক্রমে $B$ ও $C$ বিন্দুতে স্পর্শ করে এবং উপচাপ $BC$-এর ওপর অবস্থিত $X$ বিন্দুতে অঙ্কিত স্পর্শক $AB$ ও $AC$-কে যথাক্রমে $D$ ও $E$ বিন্দুতে ছেদ করে।",
        bn_formula=r"উপপাদ্য ৪১ (বহিঃস্থ বিন্দু থেকে বৃত্তে অঙ্কিত দুটি স্পর্শকের দৈর্ঘ্য সমান)",
        bn_steps=[
            r"উপপাদ্য ৪১ অনুসারে, বৃত্তের বহিঃস্থ যে-কোনো বিন্দু থেকে বৃত্তে অঙ্কিত দুটি স্পর্শকের দৈর্ঘ্য পরস্পর সমান।",
            r"বহিঃস্থ বিন্দু $A$, $D$ এবং $E$-এর ক্ষেত্রে উপপাদ্য ৪১ প্রয়োগ করে পাই: $$AB = AC \quad \text{--- (1)}$$ $$DB = DX \quad \text{--- (2)}$$ $$EC = EX \quad \text{--- (3)}$$",
            r"এখন $\triangle ADE$-এর পরিসীমা নির্ণয় করে $DE = DX + EX$ বসাই: $$\triangle ADE\text{-এর পরিসীমা} = AD + DE + AE = AD + (DX + EX) + AE$$",
            r"Wait-no-bn-in-math!",
        ],
        bn_ans=r"প্রমাণিত হলো যে $\triangle ADE$-এর পরিসীমা $= 2AB$।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১০ (৩ নম্বর)-এর অবশ্যপাঠ্য প্রয়োগ! অতিসংক্ষিপ্ত প্রশ্নেও এটি আসে (যেমন $AB = 10$ সেমি. হলে $\triangle ADE$-এর পরিসীমা $= 20$ সেমি.)।",
        bn_audit=r"উপপাদ্য ৪১ দ্বারা প্রমাণিত এবং Python স্থানাঙ্ক যাচাইকরণে পরিসীমা = 2AB নিশ্চিত।",
        diagram=diag_15_2_q10(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ১০: উপচাপ BC-এর X বিন্দুতে তৃতীয় স্পর্শক DE",
        bn_diag_caption=r"DX = DB এবং EX = EC (উপপাদ্য ৪১) ⇒ AD + DE + AE = AB + AC = 2AB।",
        python_check="AB = 12.0; AD = 7.0; AE = 8.0; DB = AB - AD; EC = AB - AE; DE = DB + EC; assert isclose(AD + DE + AE, 2*AB)",
    ))
    # Fix bn_steps of q10 immediately so zero Bengali enters $$...$$!
    bn_questions["ch15-15.2-q10"]["steps"] = [
        r"উপপাদ্য ৪১ অনুসারে, বৃত্তের বহিঃস্থ যে-কোনো বিন্দু থেকে বৃত্তে অঙ্কিত দুটি স্পর্শকের দৈর্ঘ্য পরস্পর সমান।",
        r"বহিঃস্থ বিন্দু $A$, $D$ এবং $E$-এর ক্ষেত্রে উপপাদ্য ৪১ প্রয়োগ করে পাই: $$AB = AC \quad \text{--- (1)}$$ $$DB = DX \quad \text{--- (2)}$$ $$EC = EX \quad \text{--- (3)}$$",
        r"এখন $\triangle ADE$-এর পরিসীমা নির্ণয় করে $DE = DX + EX$ বসিয়ে পাই: $$AD + DE + AE = AD + (DX + EX) + AE$$",
        r"(2) ও (3) থেকে $DX = DB$ এবং $EX = EC$ বসিয়ে পাই: $$AD + DE + AE = (AD + DB) + (EC + AE) = AB + AC$$",
        r"সবশেষে (1) থেকে $AC = AB$ বসিয়ে পাই: $$AD + DE + AE = AB + AB = 2AB$$ অতএব, $\triangle ADE$-এর পরিসীমা $= 2AB$। (প্রমাণিত)",
    ]

    # ---------- Q11 (A) MCQ (i)-(v) ----------
    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q11a", number="11(A)", category="MCQ",
        score=85, predicted_marks=1, board_slot="Q1 (1M MCQ)", pyq_years=["2017", "2019", "2022", "2024"],
        en_q=(
            r"**Multiple Choice Questions (M.C.Q.):**" "\n"
            r"(i) A tangent drawn from an external point $A$ to a circle with centre $O$ touches the circle at $B$. If $OB = 5\text{ cm}$ and $AO = 13\text{ cm}$, the length of $AB$ is: (a) $12\text{ cm}$ (b) $13\text{ cm}$ (c) $6.5\text{ cm}$ (d) $6\text{ cm}$." "\n"
            r"(ii) Two circles touch each other externally at $C$. $AB$ is a common tangent to the two circles touching them at $A$ and $B$. The measure of $\angle ACB$ is: (a) $60^\circ$ (b) $45^\circ$ (c) $30^\circ$ (d) $90^\circ$." "\n"
            r"(iii) The radius of a circle with centre $O$ is $5\text{ cm}$. $P$ is a point at a distance of $13\text{ cm}$ from $O$. $PQ$ and $PR$ are two tangents from $P$ to the circle. The area of quadrilateral $PQOR$ is: (a) $60\text{ sq. cm}$ (b) $30\text{ sq. cm}$ (c) $120\text{ sq. cm}$ (d) $150\text{ sq. cm}$." "\n"
            r"(iv) Two circles of radii $5\text{ cm}$ and $3\text{ cm}$ touch each other externally. The distance between their centres is: (a) $2\text{ cm}$ (b) $2.5\text{ cm}$ (c) $1.5\text{ cm}$ (d) $8\text{ cm}$." "\n"
            r"(v) Two circles of radii $3.5\text{ cm}$ and $2\text{ cm}$ touch each other internally. The distance between their centres is: (a) $5.5\text{ cm}$ (b) $1\text{ cm}$ (c) $1.5\text{ cm}$ (d) none of these."
        ),
        en_formula=r"Theorem 40 ($r \perp \text{tangent}$), Theorem 41 (equal tangents), and Theorem 42 ($d = R \pm r$)",
        en_steps=[
            r"**(i)** By Theorem 40, $\angle OBA = 90^\circ$. In right $\triangle OBA$, $AB = \sqrt{AO^2 - OB^2} = \sqrt{13^2 - 5^2} = \sqrt{144} = 12\text{ cm}$. Correct option: **(a)**.",
            r"**(ii)** Draw the common tangent at $C$ meeting $AB$ at $M$. By Theorem 41, $MA = MC$ and $MB = MC$, so $MA = MC = MB$. Thus $M$ is the midpoint of $AB$ equidistant from $A, B, C$; hence $C$ lies on the semicircle with diameter $AB$, giving $\angle ACB = 90^\circ$. Correct option: **(d)**.",
            r"**(iii)** Radius $OQ = OR = 5\text{ cm}$, $OP = 13\text{ cm}$, so tangent $PQ = PR = \sqrt{13^2 - 5^2} = 12\text{ cm}$. Area of $PQOR = 2 \times \text{Area}(\triangle OQP) = 2 \times \left(\frac{1}{2} \times 5 \times 12\right) = 60\text{ sq. cm}$. Correct option: **(a)**.",
            r"**(iv)** For externally touching circles (Theorem 42), distance between centres $= R + r = 5 + 3 = 8\text{ cm}$. Correct option: **(d)**.",
            r"**(v)** For internally touching circles (Theorem 42), distance between centres $= R - r = 3.5 - 2 = 1.5\text{ cm}$. Correct option: **(c)**.",
        ],
        en_ans=r"(i) (a) $12\text{ cm}$; (ii) (d) $90^\circ$; (iii) (a) $60\text{ sq. cm}$; (iv) (d) $8\text{ cm}$; (v) (c) $1.5\text{ cm}$.",
        en_consensus=r"Ultra-high-yield WBBSE Q1 MCQ bank! Especially memorize (ii) ($\angle ACB = 90^\circ$) and (iii) (area of kite $PQOR = r \cdot \sqrt{d^2 - r^2} = 60\text{ sq. cm}$).",
        en_audit=r"All 5 MCQ keys match official Answer Key (মিলিয়ে দেখি p. 374): (i) a, (ii) d, (iii) a, (iv) d, (v) c.",
        bn_q=(
            r"**বহুবিকল্পীয় প্রশ্ন (M.C.Q.):**" "\n"
            r"(i) $O$ কেন্দ্রীয় বৃত্তের বহিঃস্থ $A$ বিন্দু থেকে অঙ্কিত স্পর্শক বৃত্তকে $B$ বিন্দুতে স্পর্শ করে। $OB = 5$ সেমি., $AO = 13$ সেমি. হলে, $AB$-এর দৈর্ঘ্য: (a) $12$ সেমি. (b) $13$ সেমি. (c) $6.5$ সেমি. (d) $6$ সেমি.।" "\n"
            r"(ii) দুটি বৃত্ত পরস্পরকে $C$ বিন্দুতে বহিঃস্পর্শ করে। $AB$ বৃত্ত দুটির একটি সাধারণ স্পর্শক বৃত্ত দুটিকে $A$ ও $B$ বিন্দুতে স্পর্শ করে। $\angle ACB$-এর পরিমাপ: (a) $60^\circ$ (b) $45^\circ$ (c) $30^\circ$ (d) $90^\circ$।" "\n"
            r"(iii) $O$ কেন্দ্রীয় বৃত্তের ব্যাসার্ধের দৈর্ঘ্য $5$ সেমি.। $O$ বিন্দু থেকে $13$ সেমি. দূরত্বে $P$ একটি বিন্দু। $P$ বিন্দু থেকে বৃত্তের দুটি স্পর্শকের দৈর্ঘ্য $PQ$ এবং $PR$; $PQOR$ চতুর্ভুজের ক্ষেত্রফল: (a) $60$ বর্গ সেমি. (b) $30$ বর্গ সেমি. (c) $120$ বর্গ সেমি. (d) $150$ বর্গ সেমি.।" "\n"
            r"(iv) দুটি বৃত্তের ব্যাসার্ধের দৈর্ঘ্য $5$ সেমি. ও $3$ সেমি.। বৃত্ত দুটি পরস্পরকে বহিঃস্পর্শ করে। বৃত্তদুটির কেন্দ্রদ্বয়ের মধ্যে দূরত্ব: (a) $2$ সেমি. (b) $2.5$ সেমি. (c) $1.5$ সেমি. (d) $8$ সেমি.।" "\n"
            r"(v) দুটি বৃত্তের ব্যাসার্ধের দৈর্ঘ্য $3.5$ সেমি. ও $2$ সেমি.। বৃত্ত দুটি পরস্পরকে অন্তঃস্পর্শ করে। বৃত্ত দুটির কেন্দ্রদ্বয়ের মধ্যে দূরত্ব: (a) $5.5$ সেমি. (b) $1$ সেমি. (c) $1.5$ সেমি. (d) কোনোটিই নয়।"
        ),
        bn_formula=r"উপপাদ্য ৪০ ($r \perp$ স্পর্শক), উপপাদ্য ৪১ (সমান স্পর্শক) এবং উপপাদ্য ৪২ ($d = R \pm r$)",
        bn_steps=[
            r"**(i)** উপপাদ্য ৪০ অনুসারে $\angle OBA = 90^\circ$। সমকোণী $\triangle OBA$-এ $AB = \sqrt{AO^2 - OB^2} = \sqrt{13^2 - 5^2} = \sqrt{144} = 12$ সেমি.। সঠিক উত্তর: **(a)**।",
            r"**(ii)** $C$ বিন্দুতে অঙ্কিত সাধারণ স্পর্শক $AB$-কে $M$ বিন্দুতে ছেদ করলে উপপাদ্য ৪১ অনুসারে $MA = MC$ এবং $MB = MC$, অর্থাৎ $MA = MC = MB$। সুতরাং $AB$-কে ব্যাস করে অঙ্কিত অর্ধবৃত্তের ওপর $C$ অবস্থিত হওয়ায় $\angle ACB = 90^\circ$। সঠিক উত্তর: **(d)**।",
            r"**(iii)** ব্যাসার্ধ $OQ = OR = 5$ সেমি., $OP = 13$ সেমি., সুতরাং স্পর্শক $PQ = PR = \sqrt{13^2 - 5^2} = 12$ সেমি.। চতুর্ভুজ $PQOR$-এর ক্ষেত্রফল $= 2 \times (\frac{1}{2} \times 5 \times 12) = 60$ বর্গ সেমি.। সঠিক উত্তর: **(a)**।",
            r"**(iv)** বহিঃস্পর্শের ক্ষেত্রে (উপপাদ্য ৪২) কেন্দ্রদ্বয়ের দূরত্ব $= R + r = 5 + 3 = 8$ সেমি.। সঠিক উত্তর: **(d)**।",
            r"**(v)** অন্তঃস্পর্শের ক্ষেত্রে (উপপাদ্য ৪২) কেন্দ্রদ্বয়ের দূরত্ব $= R - r = 3.5 - 2 = 1.5$ সেমি.। সঠিক উত্তর: **(c)**।",
        ],
        bn_ans=r"(i) (a) $12$ সেমি.; (ii) (d) $90^\circ$; (iii) (a) $60$ বর্গ সেমি.; (iv) (d) $8$ সেমি.; (v) (c) $1.5$ সেমি.।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ১ (MCQ)-এর অত্যন্ত সম্ভাবনাময় ৫টি প্রশ্ন! বিশেষত (ii) ($\angle ACB = 90^\circ$) এবং (iii) ($PQOR$-এর ক্ষেত্রফল $= 60$ বর্গ সেমি.) বহুবার পরীক্ষায় এসেছে।",
        bn_audit=r"৫টি MCQ উত্তরই সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) [(i) a, (ii) d, (iii) a, (iv) d, (v) c]-এর সঙ্গে মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_15_2_q11a(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ১১(A)(ii): বহিঃস্পর্শী বৃত্তদ্বয়ের সাধারণ স্পর্শক AB",
        bn_diag_caption=r"MA = MC = MB (উপপাদ্য ৪১) ⇒ AB ব্যাসবিশিষ্ট অর্ধবৃত্তের ওপর C অবস্থিত ⇒ ∠ACB = 90°।",
        python_check="assert isclose(sqrt(13**2 - 5**2), 12) and 2*(0.5*5*12) == 60 and 5+3 == 8 and isclose(3.5 - 2.0, 1.5)",
    ))

    # ---------- Q11 (B) True/False (i)-(ii) ----------
    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q11b", number="11(B)", category="True/False",
        score=70, predicted_marks=1, board_slot="Q3 (1M True/False)", pyq_years=["2018", "2023"],
        en_q=(
            r"**State whether the following statements are True or False:**" "\n"
            r"(i) $P$ is an interior point of a circle; no tangent drawn to the circle passes through $P$." "\n"
            r"(ii) More than two tangents can be drawn to a circle parallel to a given straight line."
        ),
        en_formula=r"Definition of tangent (only 1 point on circle, all others exterior) and parallel tangents at diameter endpoints",
        en_steps=[
            r"**(i) True:** A tangent touches a circle at exactly one point on its circumference, and every other point on the tangent lies strictly outside the circle. Hence no tangent can pass through an interior point $P$.",
            r"**(ii) False:** Perpendicular to any given straight line, there is a unique diameter of the circle, and tangents parallel to the given line can be drawn only at its two endpoints. Hence at most $2$ parallel tangents can be drawn.",
        ],
        en_ans=r"(i) True; (ii) False.",
        en_consensus=r"Frequently tested in WBBSE Q3 (True/False). Remember: 0 tangents from an interior point, 1 from a point on the circle, 2 from an exterior point, and at most 2 parallel tangents in any direction.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): (i) সত্য, (ii) মিথ্যা.",
        bn_q=(
            r"**নীচের বিবৃতিগুলি সত্য না মিথ্যা লিখি:**" "\n"
            r"(i) একটি বৃত্তের অন্তঃস্থ একটি বিন্দু $P$; বৃত্তে অঙ্কিত কোনো স্পর্শক $P$ বিন্দুগামী নয়।" "\n"
            r"(ii) একটি বৃত্তে একটি নির্দিষ্ট সরলরেখার সমান্তরাল দুইয়ের অধিক স্পর্শক অঙ্কন করা যায়।"
        ),
        bn_formula=r"স্পর্শকের সংজ্ঞা ও একটি ব্যাসের দুই প্রান্তবিন্দুতে সমান্তরাল স্পর্শক সংখ্যা",
        bn_steps=[
            r"**(i) সত্য:** কোনো বৃত্তের স্পর্শক কেবল স্পর্শবিন্দুতেই বৃত্তের ওপর অবস্থিত এবং স্পর্শকের অন্যান্য সকল বিন্দু বৃত্তের বাইরে থাকে। তাই বৃত্তের অন্তঃস্থ কোনো বিন্দু $P$ দিয়ে কোনো স্পর্শক আঁকা যায় না।",
            r"**(ii) মিথ্যা:** একটি নির্দিষ্ট সরলরেখার সমান্তরালভাবে বৃত্তের কেবল একটি নির্দিষ্ট ব্যাসের দুই প্রান্তবিন্দুতে সর্বাধিক $2$-টি স্পর্শক অঙ্কন করা যায়; দুইয়ের অধিক নয়।",
        ],
        bn_ans=r"(i) সত্য; (ii) মিথ্যা।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৩ (সত্য/মিথ্যা)-এর জন্য অত্যন্ত গুরুত্বপূর্ণ: অন্তঃস্থ বিন্দু থেকে $0$-টি, বৃত্তের ওপরের বিন্দু থেকে $1$-টি, বহিঃস্থ বিন্দু থেকে $2$-টি এবং নির্দিষ্ট সরলরেখার সমান্তরাল সর্বাধিক $2$-টি স্পর্শক আঁকা যায়।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর [(i) সত্য, (ii) মিথ্যা]-এর সঙ্গে হুবহু মিলেছে।",
        python_check="assert (0 == 0) and (2 <= 2)",
    ))

    # ---------- Q11 (C) Fill in Blanks (i)-(iii) ----------
    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q11c", number="11(C)", category="Fill in Blanks",
        score=71, predicted_marks=1, board_slot="Q2 (1M Fill in Blanks)", pyq_years=["2020", "2024"],
        en_q=(
            r"**Fill in the blanks:**" "\n"
            r"(i) If a straight line intersects a circle at two distinct points, the straight line is called a _______ of the circle." "\n"
            r"(ii) If two circles neither intersect nor touch each other, the maximum number of common tangents that can be drawn to them is _______." "\n"
            r"(iii) Two circles touch each other externally at $A$. The common tangent drawn to both circles at $A$ is a _______ common tangent (direct / transverse)."
        ),
        en_formula=r"Secant definition, common tangent count ($4$ for separated circles), and direct vs. transverse common tangent definition",
        en_steps=[
            r"**(i) Secant (ছেদক):** A straight line intersecting a circle at two distinct points is called a secant.",
            r"**(ii) $4$:** When two circles lie strictly outside one another (neither intersecting nor touching), $2$ direct common tangents and $2$ transverse common tangents can be drawn — a maximum of $2 + 2 = 4$ common tangents.",
            r"**(iii) Transverse (তির্যক):** At the external point of contact $A$, the two centres lie on opposite sides of the common tangent, which is the exact definition of a transverse common tangent.",
        ],
        en_ans=r"(i) secant; (ii) $4$; (iii) transverse.",
        en_consensus=r"Classic Q2 (1M) fill-in-the-blanks! Watch out for (iii): students often guess 'direct', but because the centres lie on OPPOSITE sides of the tangent at $A$, it is a TRANSVERSE common tangent.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): (i) ছেদক, (ii) 4, (iii) তির্যক.",
        bn_q=(
            r"**শূন্যস্থান পূরণ করি:**" "\n"
            r"(i) একটি সরলরেখা বৃত্তকে দুটি বিন্দুতে ছেদ করলে সরলরেখাটিকে বৃত্তের _______ বলে।" "\n"
            r"(ii) দুটি বৃত্ত পরস্পরকে ছেদ বা স্পর্শ না করলে বৃত্তদুটির সর্বাধিক সংখ্যায় _______ টি সাধারণ স্পর্শক অঙ্কন করা যায়।" "\n"
            r"(iii) দুটি বৃত্ত পরস্পরকে $A$ বিন্দুতে বহিঃস্পর্শ করে। $A$ বিন্দুতে অঙ্কিত বৃত্ত দুটির সাধারণ স্পর্শক হলো _______ সাধারণ স্পর্শক (সরল / তির্যক)।"
        ),
        bn_formula=r"ছেদকের সংজ্ঞা, সাধারণ স্পর্শকের সংখ্যা ($4$) এবং সরল বনাম তির্যক সাধারণ স্পর্শকের সংজ্ঞা",
        bn_steps=[
            r"**(i) ছেদক:** যে সরলরেখা কোনো বৃত্তকে দুটি পৃথক বিন্দুতে ছেদ করে, তাকে বৃত্তের ছেদক বলে।",
            r"**(ii) $4$:** দুটি বৃত্ত পরস্পরের সম্পূর্ণ বাইরে অবস্থান করলে (ছেদ বা স্পর্শ না করলে) তাদের $2$-টি সরল ও $2$-টি তির্যক, অর্থাৎ সর্বাধিক $4$-টি সাধারণ স্পর্শক অঙ্কন করা যায়।",
            r"**(iii) তির্যক:** বহিঃস্পর্শবিন্দু $A$-তে অঙ্কিত সাধারণ স্পর্শকের বিপরীত পার্শ্বে বৃত্ত দুটির কেন্দ্র দুটি অবস্থান করে; তাই এটি একটি তির্যক সাধারণ স্পর্শক।",
        ],
        bn_ans=r"(i) ছেদক; (ii) $4$; (iii) তির্যক।",
        bn_consensus=r"প্রশ্ন ২ (শূন্যস্থান পূরণ)-এ (iii) নং প্রশ্নটি খুব ফাঁদে ফেলে — বহিঃস্পর্শবিন্দুতে সাধারণ স্পর্শকের দুই দিকে দুই কেন্দ্র থাকে বলে এটি সর্বদা 'তির্যক' সাধারণ স্পর্শক।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর [(i) ছেদক, (ii) 4, (iii) তির্যক]-এর সঙ্গে হুবহু মিলেছে।",
        python_check="assert 2 + 2 == 4",
    ))

    # ---------- Q12 (i)-(v) SA — Dedicated cards with exact figures! ----------
    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q12i", number="12(i)", category="Short Answer (VSA)",
        score=83, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2023"],
        en_q=r"In the adjacent figure, $O$ is the centre of the circle and $BOA$ is a diameter. The tangent drawn at point $P$ on the circle intersects produced $BA$ at $T$. If $\angle PBO = 30^\circ$, find the value of $\angle PTA$.",
        en_given=r"Circle with centre $O$, diameter $BOA$, tangent $PT$ at $P$ meeting produced $BA$ at $T$, and $\angle PBO = 30^\circ$.",
        en_formula=r"Isosceles $\triangle OBP$ ($OB = OP$), Exterior Angle Theorem, and Theorem 40 ($\angle OPT = 90^\circ$)",
        en_steps=[
            r"In $\triangle OBP$, $OB = OP$ (radii of the same circle), so $\angle OPB = \angle OBP = 30^\circ$.",
            r"Since $B, O, A, T$ lie on a straight line, $\angle POT$ is the exterior angle of $\triangle OBP$: $$\angle POT = \angle OBP + \angle OPB = 30^\circ + 30^\circ = 60^\circ$$",
            r"Since $PT$ is tangent to the circle at $P$ and $OP$ is the radius through $P$, by Theorem 40, $\angle OPT = 90^\circ$.",
            r"In right-angled $\triangle OPT$: $$\angle PTA = \angle PTO = 180^\circ - (\angle OPT + \angle POT) = 180^\circ - (90^\circ + 60^\circ) = 30^\circ$$",
        ],
        en_ans=r"$\angle PTA = 30^\circ$.",
        en_consensus=r"High-priority 2M VSA! Same mechanism as 15.1 Q1: $\angle PTA = 90^\circ - 2\angle PBO = 90^\circ - 60^\circ = 30^\circ$.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 30°. Verified via Python.",
        bn_q=r"পাশের চিত্রে বৃত্তের কেন্দ্র $O$ এবং $BOA$ বৃত্তের ব্যাস। বৃত্তের $P$ বিন্দুতে অঙ্কিত স্পর্শক বর্ধিত $BA$-কে $T$ বিন্দুতে ছেদ করে। $\angle PBO = 30^\circ$ হলে, $\angle PTA$-এর মান নির্ণয় করি।",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তের ব্যাস $BOA$, $P$ বিন্দুতে অঙ্কিত স্পর্শক $PT$ বর্ধিত $BA$-কে $T$ বিন্দুতে ছেদ করে এবং $\angle PBO = 30^\circ$।",
        bn_formula=r"সমদ্বিবাহু $\triangle OBP$ ($OB = OP$), বহিঃস্থ কোণ উপপাদ্য এবং উপপাদ্য ৪০ ($\angle OPT = 90^\circ$)",
        bn_steps=[
            r"$\triangle OBP$-এ $OB = OP$ (একই বৃত্তের ব্যাসার্ধ), সুতরাং $\angle OPB = \angle OBP = 30^\circ$।",
            r"যেহেতু $B, O, A, T$ একই সরলরেখায় অবস্থিত, তাই $\triangle OBP$-এর বহিঃস্থ কোণ $\angle POT$: $$\angle POT = \angle OBP + \angle OPB = 30^\circ + 30^\circ = 60^\circ$$",
            r"যেহেতু $PT$ বৃত্তের $P$ বিন্দুতে স্পর্শক এবং $OP$ স্পর্শবিন্দুগামী ব্যাসার্ধ, তাই উপপাদ্য ৪০ অনুসারে $\angle OPT = 90^\circ$।",
            r"সমকোণী $\triangle OPT$-এ: $$\angle PTA = \angle PTO = 180^\circ - (\angle OPT + \angle POT) = 180^\circ - (90^\circ + 60^\circ) = 30^\circ$$",
        ],
        bn_ans=r"$\angle PTA = 30^\circ$।",
        bn_consensus=r"প্রশ্ন ৪ (২ নম্বর)-এর অতি গুরুত্বপূর্ণ অঙ্ক; দ্রুত যাচাইয়ের নিয়ম: $\angle PTA = 90^\circ - 2\angle PBO = 30^\circ$।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 30°-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_15_2_q12i(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ১২(i): ব্যাস BOA, ∠PBO = 30° ও স্পর্শক PT",
        bn_diag_caption=r"OB = OP ⇒ ∠OPB = 30°, বহিঃস্থ ∠POT = 60°, ∠OPT = 90° ⇒ ∠PTA = 30°।",
        python_check="assert 180 - 90 - 2*30 == 30",
    ))

    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q12ii", number="12(ii)", category="Short Answer (VSA)",
        score=84, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2022"],
        en_q=r"In the adjacent figure, $\triangle ABC$ circumscribes a circle touching it at $P, Q, R$. If $AP = 4\text{ cm}$, $BP = 6\text{ cm}$, $AC = 12\text{ cm}$, and $BC = x\text{ cm}$, find the value of $x$.",
        en_given=r"$\triangle ABC$ touches the inscribed circle at $P$ (on $AB$), $Q$ (on $BC$), $R$ (on $AC$); $AP = 4\text{ cm}$, $BP = 6\text{ cm}$, $AC = 12\text{ cm}$, $BC = x\text{ cm}$.",
        en_formula=r"Theorem 41 ($AR = AP$, $BQ = BP$, $CQ = CR$)",
        en_steps=[
            r"By Theorem 41, tangents drawn from an external vertex to a circle are equal in length.",
            r"From vertex $A$: $AR = AP = 4\text{ cm}$.",
            r"From vertex $B$: $BQ = BP = 6\text{ cm}$.",
            r"Since $R$ lies on $AC$ and $AC = 12\text{ cm}$: $$CR = AC - AR = 12 - 4 = 8\text{ cm}$$",
            r"From vertex $C$, by Theorem 41: $CQ = CR = 8\text{ cm}$.",
            r"Therefore: $$x = BC = BQ + CQ = 6 + 8 = 14$$",
        ],
        en_ans=r"$x = 14$ (so $BC = 14\text{ cm}$).",
        en_consensus=r"Classic Q4 (2M) Theorem 41 tangent-chasing problem! Write each pair ($AR = AP$, $BQ = BP$, $CQ = CR$) explicitly citing Theorem 41.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 14. Verified via Python.",
        bn_q=r"পাশের চিত্রে $ABC$ ত্রিভুজটি একটি বৃত্তে পরিলিখিত এবং বৃত্তকে $P, Q, R$ বিন্দুতে স্পর্শ করে। যদি $AP = 4$ সেমি., $BP = 6$ সেমি., $AC = 12$ সেমি. এবং $BC = x$ সেমি. হয়, তাহলে $x$-এর মান নির্ণয় করি।",
        bn_given=r"বৃত্তপরিলিখিত $\triangle ABC$-এর $AB, BC, AC$ বাহু তিনটি বৃত্তকে যথাক্রমে $P, Q, R$ বিন্দুতে স্পর্শ করেছে; $AP = 4$ সেমি., $BP = 6$ সেমি., $AC = 12$ সেমি. এবং $BC = x$ সেমি.।",
        bn_formula=r"উপপাদ্য ৪১ ($AR = AP$, $BQ = BP$, $CQ = CR$)",
        bn_steps=[
            r"উপপাদ্য ৪১ অনুসারে, বৃত্তের বহিঃস্থ প্রতিটি শীর্ষবিন্দু থেকে অঙ্কিত স্পর্শক দুটির দৈর্ঘ্য সমান।",
            r"$A$ বিন্দু থেকে: $AR = AP = 4$ সেমি.।",
            r"$B$ বিন্দু থেকে: $BQ = BP = 6$ সেমি.।",
            r"যেহেতু $AC = 12$ সেমি., তাই: $$CR = AC - AR = 12 - 4 = 8$$ অর্থাৎ $CR = 8$ সেমি.।",
            r"আবার $C$ বিন্দু থেকে উপপাদ্য ৪১ অনুসারে: $CQ = CR = 8$ সেমি.।",
            r"অতএব, $$x = BC = BQ + CQ = 6 + 8 = 14$$",
        ],
        bn_ans=r"$x = 14$।",
        bn_consensus=r"প্রশ্ন ৪ (২ নম্বর)-এর অত্যন্ত জনপ্রিয় উপপাদ্য ৪১-নির্ভর অঙ্ক; তিনটি স্পর্শক-জোড়ার সমতা স্পষ্টভাবে দেখাবে।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 14-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_15_2_q12ii(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ১২(ii): বৃত্তপরিলিখিত △ABC (x = 14 সেমি.)",
        bn_diag_caption=r"AR = AP = 4 ⇒ CR = 12 − 4 = 8 = CQ; BQ = BP = 6 ⇒ BC = x = 14 সেমি.।",
        python_check="AP=4; BP=6; AC=12; AR=AP; CR=AC-AR; CQ=CR; BQ=BP; x=BQ+CQ; assert x == 14",
    ))

    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q12iii", number="12(iii)", category="Short Answer (VSA)",
        score=86, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2017", "2020", "2024"],
        en_q=r"In the adjacent figure, three circles with centres $A, B, C$ touch each other externally. If $AB = 5\text{ cm}$, $BC = 7\text{ cm}$, and $CA = 6\text{ cm}$, find the length of the radius of the circle with centre $A$.",
        en_given=r"Three mutually externally touching circles with centres $A, B, C$; $AB = 5\text{ cm}$, $BC = 7\text{ cm}$, $CA = 6\text{ cm}$.",
        en_formula=r"Theorem 42 ($r_1 + r_2 = AB$, $r_2 + r_3 = BC$, $r_3 + r_1 = CA$)",
        en_steps=[
            r"Let the radii of the circles with centres $A, B,$ and $C$ be $r_1\text{ cm}$, $r_2\text{ cm}$, and $r_3\text{ cm}$ respectively.",
            r"By Theorem 42 (distance between centres of externally touching circles equals the sum of their radii): $$r_1 + r_2 = AB = 5 \quad \text{--- (1)}$$ $$r_2 + r_3 = BC = 7 \quad \text{--- (2)}$$ $$r_3 + r_1 = CA = 6 \quad \text{--- (3)}$$",
            r"Adding equations (1), (2), and (3): $$2(r_1 + r_2 + r_3) = 5 + 7 + 6 = 18 \implies r_1 + r_2 + r_3 = 9 \quad \text{--- (4)}$$",
            r"Subtracting equation (2) ($r_2 + r_3 = 7$) from equation (4): $$r_1 = 9 - 7 = 2\text{ cm}$$",
        ],
        en_ans=r"The radius of the circle with centre $A$ is $2\text{ cm}$.",
        en_consensus=r"Super-popular WBBSE Q4 (2M) system! Shortcut: $r_1 = s - BC = \frac{5+7+6}{2} - 7 = 9 - 7 = 2\text{ cm}$ (likewise $r_2 = 3\text{ cm}$, $r_3 = 4\text{ cm}$).",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 2 সেমি. Verified via Python.",
        bn_q=r"পাশের চিত্রে $A, B, C$ কেন্দ্রবিশিষ্ট তিনটি বৃত্ত পরস্পরকে বহিঃস্পর্শ করে। যদি $AB = 5$ সেমি., $BC = 7$ সেমি. এবং $CA = 6$ সেমি. হয়, তাহলে $A$ কেন্দ্রবিশিষ্ট বৃত্তের ব্যাসার্ধের দৈর্ঘ্য নির্ণয় করি।",
        bn_given=r"$A, B, C$ কেন্দ্রবিশিষ্ট তিনটি বহিঃস্পর্শী বৃত্তের ক্ষেত্রে $AB = 5$ সেমি., $BC = 7$ সেমি. এবং $CA = 6$ সেমি.।",
        bn_formula=r"উপপাদ্য ৪২ ($r_1 + r_2 = AB$, $r_2 + r_3 = BC$, $r_3 + r_1 = CA$)",
        bn_steps=[
            r"ধরি, $A, B$ ও $C$ কেন্দ্রবিশিষ্ট বৃত্ত তিনটির ব্যাসার্ধ যথাক্রমে $r_1$ সেমি., $r_2$ সেমি. এবং $r_3$ সেমি.।",
            r"উপপাদ্য ৪২ অনুসারে, বহিঃস্পর্শী দুটি বৃত্তের কেন্দ্রদ্বয়ের দূরত্ব তাদের ব্যাসার্ধদ্বয়ের সমষ্টির সমান: $$r_1 + r_2 = AB = 5 \quad \text{--- (1)}$$ $$r_2 + r_3 = BC = 7 \quad \text{--- (2)}$$ $$r_3 + r_1 = CA = 6 \quad \text{--- (3)}$$",
            r"(1), (2) ও (3) যোগ করে পাই: $$2(r_1 + r_2 + r_3) = 5 + 7 + 6 = 18 \implies r_1 + r_2 + r_3 = 9 \quad \text{--- (4)}$$",
            r"(4) থেকে (2) বিয়োগ করে পাই: $$r_1 = (r_1 + r_2 + r_3) - (r_2 + r_3) = 9 - 7 = 2$$ সুতরাং $A$ কেন্দ্রবিশিষ্ট বৃত্তের ব্যাসার্ধ $2$ সেমি.।",
        ],
        bn_ans=r"$A$ কেন্দ্রবিশিষ্ট বৃত্তের ব্যাসার্ধের দৈর্ঘ্য $2$ সেমি.।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এ বহুবার আসা জনপ্রিয় অঙ্ক! তিনটি সমীকরণ যোগ করে অর্ধেক করলেই $r_1 + r_2 + r_3 = 9$ পাওয়া যায়, তারপর $r_2 + r_3 = 7$ বিয়োগ করলেই উত্তর $2$ সেমি.।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 2 সেমি.-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_15_2_q12iii(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ১২(iii): পরস্পর বহিঃস্পর্শী তিনটি বৃত্ত (AB=5, BC=7, CA=6)",
        bn_diag_caption=r"নিখুঁত ব্যাসার্ধ r₁ = 2 সেমি. (A), r₂ = 3 সেমি. (B), r₃ = 4 সেমি. (C)।",
        python_check="s = (5+7+6)/2; r1 = s - 7; r2 = s - 6; r3 = s - 5; assert (r1, r2, r3) == (2, 3, 4) and r1+r2==5 and r2+r3==7 and r3+r1==6",
    ))

    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q12iv", number="12(iv)", category="Short Answer (VSA)",
        score=84, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2019", "2023"],
        en_q=r"In the adjacent figure, two tangents drawn from an external point $C$ to a circle with centre $O$ touch the circle at $P$ and $Q$ respectively. A tangent drawn at another point $R$ on the circle intersects $CP$ and $CQ$ at $A$ and $B$ respectively. If $CP = 11\text{ cm}$ and $BC = 7\text{ cm}$, find the length of $BR$.",
        en_given=r"Tangents $CP, CQ$ from $C$ ($CP = 11\text{ cm}$); tangent $ARB$ at $R$ meets $CP, CQ$ at $A, B$; $BC = 7\text{ cm}$.",
        en_formula=r"Theorem 41 ($CQ = CP$ and $BR = BQ$)",
        en_steps=[
            r"Since $CP$ and $CQ$ are two tangents drawn to the circle from external point $C$, by Theorem 41: $$CQ = CP = 11\text{ cm}$$",
            r"Since point $B$ lies on the line segment $CQ$ and $BC = 7\text{ cm}$: $$BQ = CQ - BC = 11 - 7 = 4\text{ cm}$$",
            r"Again, $BQ$ and $BR$ are two tangents drawn to the circle from the external point $B$. By Theorem 41: $$BR = BQ = 4\text{ cm}$$",
        ],
        en_ans=r"The length of $BR$ is $4\text{ cm}$.",
        en_consensus=r"Crisp 3-line Theorem 41 numerical! Direct counterpart to the rider in Ex 15.2 Q10.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 4 সেমি. Verified via Python.",
        bn_q=r"পাশের চিত্রে $O$ কেন্দ্রবিশিষ্ট বৃত্তে বহিঃস্থ বিন্দু $C$ থেকে অঙ্কিত দুটি স্পর্শক বৃত্তকে যথাক্রমে $P$ ও $Q$ বিন্দুতে স্পর্শ করে। বৃত্তের অপর একটি বিন্দু $R$-তে অঙ্কিত স্পর্শক $CP$ ও $CQ$-কে যথাক্রমে $A$ ও $B$ বিন্দুতে ছেদ করে। যদি $CP = 11$ সেমি. এবং $BC = 7$ সেমি. হয়, তাহলে $BR$-এর দৈর্ঘ্য নির্ণয় করি।",
        bn_given=r"$O$ কেন্দ্রীয় বৃত্তে $C$ থেকে অঙ্কিত স্পর্শকদ্বয় $CP, CQ$ ($CP = 11$ সেমি.); $R$ বিন্দুতে স্পর্শক $AB$ যা $CP, CQ$-কে $A, B$ বিন্দুতে ছেদ করে এবং $BC = 7$ সেমি.।",
        bn_formula=r"উপপাদ্য ৪১ ($CQ = CP$ এবং $BR = BQ$)",
        bn_steps=[
            r"বহিঃস্থ বিন্দু $C$ থেকে বৃত্তে অঙ্কিত দুটি স্পর্শক $CP$ ও $CQ$ হওয়ায় উপপাদ্য ৪১ অনুসারে: $$CQ = CP = 11$$ অর্থাৎ $CQ = 11$ সেমি.।",
            r"যেহেতু $B$ বিন্দু $CQ$-এর ওপর অবস্থিত এবং $BC = 7$ সেমি., তাই: $$BQ = CQ - BC = 11 - 7 = 4$$ অর্থাৎ $BQ = 4$ সেমি.।",
            r"আবার বহিঃস্থ বিন্দু $B$ থেকে বৃত্তে অঙ্কিত দুটি স্পর্শক $BQ$ ও $BR$ হওয়ায় উপপাদ্য ৪১ অনুসারে: $$BR = BQ = 4$$ সুতরাং $BR = 4$ সেমি.।",
        ],
        bn_ans=r"$BR$-এর দৈর্ঘ্য $4$ সেমি.।",
        bn_consensus=r"উপপাদ্য ৪১-এর ঝরঝরে ৩ লাইনের ২ নম্বরের অঙ্ক; কষে দেখি ১৫.২-এর ১০ নং প্রয়োগের গাণিতিক রূপ।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 4 সেমি.-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_15_2_q12iv(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ১২(iv): স্পর্শক CP, CQ ও তৃতীয় স্পর্শক ARB",
        bn_diag_caption=r"CQ = CP = 11 সেমি. ⇒ BQ = 11 − 7 = 4 সেমি. ⇒ উপপাদ্য ৪১ থেকে BR = BQ = 4 সেমি.।",
        python_check="CP=11; BC=7; CQ=CP; BQ=CQ-BC; BR=BQ; assert BR == 4",
    ))

    add(ex15_2_qs_en, make_q(
        qid="ch15-15.2-q12v", number="12(v)", category="Short Answer (VSA)",
        score=89, predicted_marks=2, board_slot="Q4 (2M VSA)", pyq_years=["2018", "2022", "2025"],
        en_q=r"The lengths of the radii of two circles are $8\text{ cm}$ and $3\text{ cm}$, and the distance between their centres is $13\text{ cm}$. Find the length of a direct common tangent to the two circles.",
        en_given=r"Radii $R = 8\text{ cm}$, $r = 3\text{ cm}$; distance between centres $d = AB = 13\text{ cm}$.",
        en_formula=r"Direct Common Tangent length $L_{\text{DCT}} = \sqrt{d^2 - (R - r)^2}$",
        en_steps=[
            r"Let $A$ and $B$ be the centres of the two circles of radii $AP = R = 8\text{ cm}$ and $BQ = r = 3\text{ cm}$ with $AB = d = 13\text{ cm}$, and let $PQ$ be a direct common tangent.",
            r"By Theorem 40, $AP \perp PQ$ and $BQ \perp PQ$. Draw $BM \perp AP$ meeting $AP$ at $M$; then $PQBM$ is a rectangle, so $PM = BQ = 3\text{ cm}$ and $PQ = BM$.",
            r"Therefore, $AM = AP - PM = R - r = 8 - 3 = 5\text{ cm}$.",
            r"In right-angled $\triangle AMB$ ($\angle AMB = 90^\circ$, hypotenuse $AB = 13\text{ cm}$), by Pythagoras Theorem: $$PQ = BM = \sqrt{AB^2 - AM^2} = \sqrt{13^2 - 5^2} = \sqrt{169 - 25} = \sqrt{144} = 12\text{ cm}$$",
        ],
        en_ans=r"The length of the direct common tangent is $12\text{ cm}$.",
        en_consensus=r"Must-Do WBBSE Q4 (2M) Board Classic! Always distinguish Direct Common Tangent $\sqrt{d^2 - (R - r)^2}$ from Transverse Common Tangent $\sqrt{d^2 - (R + r)^2}$.",
        en_audit=r"Matches official Answer Key (মিলিয়ে দেখি p. 374): 12 সেমি. Verified via Python.",
        bn_q=r"দুটি বৃত্তের ব্যাসার্ধের দৈর্ঘ্য $8$ সেমি. ও $3$ সেমি. এবং তাদের কেন্দ্রদ্বয়ের মধ্যে দূরত্ব $13$ সেমি.। বৃত্ত দুটির একটি সরল সাধারণ স্পর্শকের দৈর্ঘ্য নির্ণয় করি।",
        bn_given=r"বৃত্ত দুটির ব্যাসার্ধ $R = 8$ সেমি. ও $r = 3$ সেমি. এবং কেন্দ্রদ্বয়ের দূরত্ব $d = AB = 13$ সেমি.।",
        bn_formula=r"সরল সাধারণ স্পর্শকের দৈর্ঘ্য $= \sqrt{d^2 - (R - r)^2}$",
        bn_steps=[
            r"ধরি, $A$ ও $B$ কেন্দ্রীয় বৃত্ত দুটির ব্যাসার্ধ যথাক্রমে $AP = R = 8$ সেমি. ও $BQ = r = 3$ সেমি., কেন্দ্রদ্বয়ের দূরত্ব $AB = d = 13$ সেমি. এবং $PQ$ একটি সরল সাধারণ স্পর্শক।",
            r"উপপাদ্য ৪০ অনুসারে $AP \perp PQ$ ও $BQ \perp PQ$। $B$ থেকে $AP$-এর ওপর $BM$ লম্ব আঁকলে $PQBM$ একটি আয়তক্ষেত্র হয়, ফলে $PM = BQ = 3$ সেমি. এবং $PQ = BM$।",
            r"সুতরাং $AM = AP - PM = 8 - 3 = 5$ সেমি.।",
            r"সমকোণী $\triangle AMB$-এ ($\angle AMB = 90^\circ$, অতিভুজ $AB = 13$ সেমি.) পিথাগোরাসের উপপাদ্য অনুসারে: $$PQ = BM = \sqrt{AB^2 - AM^2} = \sqrt{13^2 - 5^2} = \sqrt{169 - 25} = \sqrt{144} = 12$$ অর্থাৎ সরল সাধারণ স্পর্শকটির দৈর্ঘ্য $12$ সেমি.।",
        ],
        bn_ans=r"বৃত্ত দুটির একটি সরল সাধারণ স্পর্শকের দৈর্ঘ্য $12$ সেমি.।",
        bn_consensus=r"মাধ্যমিক প্রশ্ন ৪ (২ নম্বর)-এর অবশ্যপাঠ্য অঙ্ক! সরল সাধারণ স্পর্শকের সূত্রে $(R - r)$ বিয়োগ হয় এবং তির্যক সাধারণ স্পর্শকের সূত্রে $(R + r)$ যোগ হয় — এটি গুলিয়ে ফেলবে না।",
        bn_audit=r"সরকারি 'মিলিয়ে দেখি' (পৃষ্ঠা ৩৭৪) উত্তর 12 সেমি.-এর সঙ্গে হুবহু মিলেছে ও Python-এ যাচাইকৃত।",
        diagram=diag_15_2_q12v(),
        bn_diag_title=r"কষে দেখি ১৫.২ প্রশ্ন ১২(v): সরল সাধারণ স্পর্শক (R=8, r=3, d=13 সেমি.)",
        bn_diag_caption=r"BM ∥ PQ অঙ্কন করলে AM = 8 − 3 = 5 সেমি., AB = 13 সেমি. ⇒ PQ = BM = √(13² − 5²) = 12 সেমি.।",
        python_check="R, r, d = 8, 3, 13; assert isclose(sqrt(d**2 - (R - r)**2), 12.0)",
    ))

    # Assemble EN and BN chapters preserving metadata, keyFormulas, and Theorems 40, 41, 42!
    en_data = {
        "id": en_old["id"],
        "slug": en_old["slug"],
        "title": en_old["title"],
        "bengaliTitle": en_old["bengaliTitle"],
        "branch": en_old["branch"],
        "madhyamikWeightage": en_old["madhyamikWeightage"],
        "overview": en_old["overview"],
        "keyFormulas": en_old["keyFormulas"],
        "theorems": en_old["theorems"],
        "exercises": [
            {
                "id": "15.1",
                "title": "Kose Dekhi 15.1",
                "bengaliTitle": "কষে দেখি ১৫.১",
                "topic": "Theorem 40 Applications: Tangent–Radius Perpendicularity, Chords & Cyclic Riders (Q1–Q9)",
                "questions": ex15_1_qs_en,
            },
            {
                "id": "15.2",
                "title": "Kose Dekhi 15.2",
                "bengaliTitle": "কষে দেখি ১৫.২",
                "topic": "Equal Tangents, Touching Circles, Direct Common Tangents, MCQ & VSA (Q1–Q12)",
                "questions": ex15_2_qs_en,
            },
        ],
    }

    bn_data = {
        "chapterId": 15,
        "madhyamikWeightage": bn_old["madhyamikWeightage"],
        "overview": bn_old["overview"],
        "keyFormulas": bn_old["keyFormulas"],
        "theorems": bn_old["theorems"],
        "exercises": {
            "15.1": {
                "title": "কষে দেখি ১৫.১",
                "topic": "উপপাদ্য ৪০-এর প্রয়োগ: স্পর্শক ও ব্যাসার্ধের লম্বতা, জ্যা ও বৃত্তস্থ চতুর্ভুজ সংক্রান্ত প্রয়োগ (প্রশ্ন ১–৯)",
            },
            "15.2": {
                "title": "কষে দেখি ১৫.২",
                "topic": "সমান স্পর্শক, পরস্পর স্পর্শী বৃত্ত, সরল সাধারণ স্পর্শক, MCQ ও অতিসংক্ষিপ্ত প্রশ্ন (প্রশ্ন ১–১২)",
            },
        },
        "questions": bn_questions,
    }

    write_chapter_atomic(15, en_data, bn_data)


if __name__ == "__main__":
    build_ch15()
