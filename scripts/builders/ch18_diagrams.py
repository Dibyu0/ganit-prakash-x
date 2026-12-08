r"""
Exact Python-computed SVG geometry diagrams for Chapter 18 (Similarity):
Kose Dekhi 18.1, 18.2, 18.3, and 18.4.
All points are analytically verified inside viewBox [0, 0, 440, 300].
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from geo_helpers import (
    centroid,
    circle_pt,
    circumcenter,
    foot_of_perp,
    geo_diagram,
    lerp,
    line_intersect,
    pt,
    r2,
    seg,
)


# ===================== KOSE DEKHI 18.1 DIAGRAMS =====================

def diag_18_1_q3():
    # Pair of similar figures: two squares of side 2 cm and 4 cm
    return geo_diagram(
        title="Kose Dekhi 18.1 Q3: Example of Similar Figures (Two Squares)",
        caption="All corresponding angles are 90° and all corresponding side ratios equal 2 : 4 = 1 : 2 ⇒ similar.",
        polygons=[
            {"points": ["A", "B", "C", "D"], "fill": "rgba(15, 92, 110, 0.12)"},
            {"points": ["P", "Q", "R", "S"], "fill": "rgba(217, 79, 43, 0.1)"},
        ],
        points=[
            pt("A", 58, 134, "A", -12, -10),
            pt("B", 58, 206, "B", -12, 12),
            pt("C", 130, 206, "C", 12, 12),
            pt("D", 130, 134, "D", 12, -10),
            pt("P", 224, 62, "P", -12, -10),
            pt("Q", 224, 206, "Q", -12, 12),
            pt("R", 368, 206, "R", 12, 12),
            pt("S", 368, 62, "S", 12, -10),
        ],
        segments=[
            seg("A", "B", "teal", thick=True, label="2 cm", labelOffset=[-22, 0]),
            seg("B", "C", "teal", thick=True, label="2 cm", labelOffset=[0, 16]),
            seg("C", "D", "teal", thick=True),
            seg("D", "A", "teal", thick=True),
            seg("P", "Q", "vermilion", thick=True, label="4 cm", labelOffset=[-22, 0]),
            seg("Q", "R", "vermilion", thick=True, label="4 cm", labelOffset=[0, 16]),
            seg("R", "S", "vermilion", thick=True),
            seg("S", "P", "vermilion", thick=True),
        ],
        rightAngles=[
            {"vertex": "B", "p1": "A", "p2": "C", "size": 9},
            {"vertex": "Q", "p1": "P", "p2": "R", "size": 10},
        ],
        annotations=[{"x": 220, "y": 268, "text": "Equal angles (90°) + proportional sides (1 : 2)  ⇒  Similar", "color": "teal"}],
    )


def diag_18_1_q4():
    # Pair of non-similar figures: square (4x4) and rectangle (6x3)
    return geo_diagram(
        title="Kose Dekhi 18.1 Q4: Non-Similar Figures (Square vs. Rectangle)",
        caption="Corresponding angles are all 90°, but side ratios 4/6 = 2/3 ≠ 4/3 ⇒ NOT similar.",
        polygons=[
            {"points": ["A", "B", "C", "D"], "fill": "rgba(15, 92, 110, 0.1)"},
            {"points": ["P", "Q", "R", "S"], "fill": "rgba(217, 79, 43, 0.1)"},
        ],
        points=[
            pt("A", 54, 102, "A", -12, -10),
            pt("B", 54, 214, "B", -12, 12),
            pt("C", 166, 214, "C", 12, 12),
            pt("D", 166, 102, "D", 12, -10),
            pt("P", 220, 130, "P", -12, -10),
            pt("Q", 220, 214, "Q", -12, 12),
            pt("R", 388, 214, "R", 12, 12),
            pt("S", 388, 130, "S", 12, -10),
        ],
        segments=[
            seg("A", "B", "teal", thick=True, label="4 cm", labelOffset=[-22, 0]),
            seg("B", "C", "teal", thick=True, label="4 cm", labelOffset=[0, 16]),
            seg("C", "D", "teal", thick=True),
            seg("D", "A", "teal", thick=True),
            seg("P", "Q", "vermilion", thick=True, label="3 cm", labelOffset=[-20, 0]),
            seg("Q", "R", "vermilion", thick=True, label="6 cm", labelOffset=[0, 16]),
            seg("R", "S", "vermilion", thick=True),
            seg("S", "P", "vermilion", thick=True),
        ],
        rightAngles=[
            {"vertex": "B", "p1": "A", "p2": "C", "size": 9},
            {"vertex": "Q", "p1": "P", "p2": "R", "size": 9},
        ],
        annotations=[{"x": 220, "y": 268, "text": "4/6 ≠ 4/3  ⇒  Sides not proportional ⇒ Not Similar", "color": "vermilion"}],
    )


# ===================== KOSE DEKHI 18.2 DIAGRAMS =====================

def diag_18_2_q1():
    # ΔABC with PQ ∥ BC; illustrates Thales AP/PB = AQ/QC
    A, B, C = (220.0, 42.0), (80.0, 240.0), (360.0, 240.0)
    P, Q = lerp(A, B, 0.6), lerp(A, C, 0.6)
    return geo_diagram(
        title="Kose Dekhi 18.2 Q1: Thales Theorem in ΔABC with PQ ∥ BC",
        caption="PQ ∥ BC ⇒ AP/PB = AQ/QC yields (i) PB = 6, (ii) AC = 9, (iii) CQ = 4 units.",
        polygons=[{"points": ["A", "P", "Q"], "fill": "rgba(15, 92, 110, 0.1)"}],
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("P", P[0], P[1], "P", -16, -2),
            pt("Q", Q[0], Q[1], "Q", 16, -2),
        ],
        segments=[
            seg("A", "B", "primary", thick=True),
            seg("A", "C", "primary", thick=True),
            seg("B", "C", "teal", thick=True, arrows=True),
            seg("P", "Q", "vermilion", thick=True, arrows=True),
        ],
        annotations=[{"x": 220, "y": 274, "text": "PQ ∥ BC  ⇒  AP / PB = AQ / QC", "color": "vermilion"}],
    )


def diag_18_2_q2():
    # ΔPQR with X on PQ and Y on PR testing Converse of Thales (PX/XQ vs PY/YR)
    P, Q, R = (220.0, 44.0), (84.0, 242.0), (356.0, 242.0)
    X, Y = lerp(P, Q, 0.25), lerp(P, R, 0.25)
    return geo_diagram(
        title="Kose Dekhi 18.2 Q2: Converse of Thales Parallelism Test in ΔPQR",
        caption="(i) PX/XQ = 4/7 ≠ 17/28 = PY/YR (Not parallel); (ii) PX/XQ = 2/6 = 1/3 = 4/12 = PY/YR (XY ∥ QR).",
        polygons=[{"points": ["P", "X", "Y"], "fill": "rgba(202, 138, 4, 0.1)"}],
        points=[
            pt("P", P[0], P[1], "P", 0, -14),
            pt("Q", Q[0], Q[1], "Q", -15, 10),
            pt("R", R[0], R[1], "R", 15, 10),
            pt("X", X[0], X[1], "X", -16, -2),
            pt("Y", Y[0], Y[1], "Y", 16, -2),
        ],
        segments=[
            seg("P", "Q", "primary", thick=True),
            seg("P", "R", "primary", thick=True),
            seg("Q", "R", "teal", thick=True, arrows=True),
            seg("X", "Y", "vermilion", thick=True, arrows=True),
        ],
        annotations=[{"x": 220, "y": 274, "text": "PX/XQ = PY/YR  ⇔  XY ∥ QR", "color": "teal"}],
    )


def diag_18_2_q3():
    # Midpoint D of AB, DE ∥ BC meets AC at E ⇒ AE = EC
    A, B, C = (220.0, 42.0), (82.0, 242.0), (358.0, 242.0)
    D, E = lerp(A, B, 0.5), lerp(A, C, 0.5)
    return geo_diagram(
        title="Kose Dekhi 18.2 Q3: Converse of Midpoint Theorem via Thales",
        caption="AD = DB and DE ∥ BC ⇒ AE/EC = AD/DB = 1 ⇒ AE = EC (E bisects AC).",
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("D", D[0], D[1], "D", -16, -2),
            pt("E", E[0], E[1], "E", 16, -2),
        ],
        segments=[
            seg("A", "D", "primary", thick=True, ticks=1),
            seg("D", "B", "primary", thick=True, ticks=1),
            seg("A", "E", "indigo", thick=True, ticks=2),
            seg("E", "C", "indigo", thick=True, ticks=2),
            seg("B", "C", "teal", thick=True, arrows=True),
            seg("D", "E", "vermilion", thick=True, arrows=True),
        ],
    )


def diag_18_2_q4():
    # ΔABC, median AD, point P on AD, produced BP meets AC at Q, produced CP meets AB at R;
    # construction: extend AD to E with PD = DE so PBEC is parallelogram ⇒ RQ ∥ BC
    A, B, C = (220.0, 34.0), (82.0, 210.0), (358.0, 210.0)
    D = lerp(B, C, 0.5)
    P = lerp(A, D, 0.65)
    E = (r2(2 * D[0] - P[0]), r2(2 * D[1] - P[1]))
    Q = line_intersect(B, P, A, C)
    R = line_intersect(C, P, A, B)
    return geo_diagram(
        title="Kose Dekhi 18.2 Q4: Point P on Median AD ⇒ RQ ∥ BC",
        caption="Extend AD to E with PD = DE: PBEC is a parallelogram ⇒ RP ∥ BE, PQ ∥ CE ⇒ AR/RB = AP/PE = AQ/QC ⇒ RQ ∥ BC.",
        polygons=[{"points": ["P", "B", "E", "C"], "fill": "rgba(202, 138, 4, 0.08)"}],
        points=[
            pt("A", A[0], A[1], "A", 0, -13),
            pt("B", B[0], B[1], "B", -15, 4),
            pt("C", C[0], C[1], "C", 15, 4),
            pt("D", D[0], D[1], "D", 11, 13, "dot"),
            pt("P", P[0], P[1], "P", 13, -6, "dot"),
            pt("E", E[0], E[1], "E", 0, 16),
            pt("R", R[0], R[1], "R", -15, -4),
            pt("Q", Q[0], Q[1], "Q", 15, -4),
        ],
        segments=[
            seg("A", "B", "primary", thick=True),
            seg("A", "C", "primary", thick=True),
            seg("B", "C", "teal", thick=True, arrows=True),
            seg("R", "Q", "vermilion", thick=True, arrows=True),
            seg("A", "E", "gold", dashed=True),
            seg("B", "Q", "indigo"),
            seg("C", "R", "indigo"),
            seg("B", "E", "gold", dashed=True),
            seg("C", "E", "gold", dashed=True),
        ],
    )


def diag_18_2_q5():
    # ΔABC, medians BE & CF meet at centroid G; FE meets AG at O ⇒ AO = 3OG
    A, B, C = (220.0, 38.0), (76.0, 248.0), (364.0, 248.0)
    D = lerp(B, C, 0.5)
    E = lerp(A, C, 0.5)
    F = lerp(A, B, 0.5)
    G = centroid(A, B, C)
    O = lerp(A, D, 0.5)  # exact intersection of FE and AG!
    return geo_diagram(
        title="Kose Dekhi 18.2 Q5: Medians BE, CF & Mid-Segment FE ⇒ AO = 3OG",
        caption="FE ∥ BC ⇒ O is midpoint of AD (AO = ½AD); centroid G has AG = ⅔AD ⇒ OG = ⅙AD ⇒ AO = 3OG.",
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("D", D[0], D[1], "D", 0, 16),
            pt("E", E[0], E[1], "E", 15, -4),
            pt("F", F[0], F[1], "F", -15, -4),
            pt("O", O[0], O[1], "O", 13, -8, "dot"),
            pt("G", G[0], G[1], "G", 13, 8, "dot"),
        ],
        segments=[
            seg("A", "B", "primary", thick=True),
            seg("A", "C", "primary", thick=True),
            seg("B", "C", "teal", thick=True, arrows=True),
            seg("F", "E", "vermilion", thick=True, arrows=True),
            seg("B", "E", "indigo", dashed=True),
            seg("C", "F", "indigo", dashed=True),
            seg("A", "D", "gold", thick=True),
        ],
        annotations=[{"x": 220, "y": 280, "text": "AO = ½AD, OG = ⅔AD − ½AD = ⅙AD  ⇒  AO = 3OG", "color": "vermilion"}],
    )


def diag_18_2_q6():
    # Trapezium ABCD (AB ∥ DC), midpoints E of AD and F of BC, diagonal BD cut at G ⇒ EF ∥ AB ∥ DC
    A, B = (74.0, 236.0), (366.0, 236.0)
    D, C = (138.0, 66.0), (294.0, 66.0)
    E, F = lerp(A, D, 0.5), lerp(B, C, 0.5)
    G = lerp(B, D, 0.5)
    return geo_diagram(
        title="Kose Dekhi 18.2 Q6: Segment Joining Midpoints of Oblique Sides of Trapezium",
        caption="Line through midpoint E parallel to AB bisects BD at G and hence bisects BC at F ⇒ EF ∥ AB ∥ DC.",
        polygons=[{"points": ["A", "B", "C", "D"], "fill": "rgba(15, 92, 110, 0.07)"}],
        points=[
            pt("A", A[0], A[1], "A", -15, 10),
            pt("B", B[0], B[1], "B", 15, 10),
            pt("C", C[0], C[1], "C", 15, -8),
            pt("D", D[0], D[1], "D", -15, -8),
            pt("E", E[0], E[1], "E", -16, 0),
            pt("F", F[0], F[1], "F", 16, 0),
            pt("G", G[0], G[1], "G", 10, -12, "dot"),
        ],
        segments=[
            seg("A", "B", "teal", thick=True, arrows=True),
            seg("D", "C", "teal", thick=True, arrows=True),
            seg("A", "D", "primary", thick=True),
            seg("B", "C", "primary", thick=True),
            seg("E", "F", "vermilion", thick=True, arrows=True),
            seg("B", "D", "gold", dashed=True),
        ],
    )


def diag_18_2_q7():
    # ΔABC, point D on BC, centroids P of ΔABD and Q of ΔADC ⇒ PQ ∥ BC
    A, B, C = (210.0, 40.0), (68.0, 240.0), (372.0, 240.0)
    D = lerp(B, C, 0.42)
    E = lerp(B, D, 0.5)
    F = lerp(D, C, 0.5)
    P = centroid(A, B, D)
    Q = centroid(A, D, C)
    return geo_diagram(
        title="Kose Dekhi 18.2 Q7: Centroids P, Q of ΔABD & ΔADC ⇒ PQ ∥ BC",
        caption="AP/PE = 2/1 and AQ/QF = 2/1 in ΔAEF ⇒ PQ ∥ EF (Converse of Thales) ⇒ PQ ∥ BC.",
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("D", D[0], D[1], "D", 0, 16),
            pt("E", E[0], E[1], "E", 0, 16, "dot"),
            pt("F", F[0], F[1], "F", 0, 16, "dot"),
            pt("P", P[0], P[1], "P", -16, -2),
            pt("Q", Q[0], Q[1], "Q", 16, -2),
        ],
        segments=[
            seg("A", "B", "primary", thick=True),
            seg("A", "C", "primary", thick=True),
            seg("B", "C", "teal", thick=True, arrows=True),
            seg("A", "D", "indigo", thick=True),
            seg("A", "E", "gold", dashed=True),
            seg("A", "F", "gold", dashed=True),
            seg("P", "Q", "vermilion", thick=True, arrows=True),
        ],
    )


def diag_18_2_q8():
    # Equal-area ΔPQR & ΔSQR on same base QR ⇒ PS ∥ QR; centroids F, G ⇒ FG ∥ PS ∥ QR
    Q, R = (76.0, 240.0), (364.0, 240.0)
    P, S = (140.0, 56.0), (308.0, 56.0)
    M = lerp(Q, R, 0.5)
    F = centroid(P, Q, R)
    G = centroid(S, Q, R)
    return geo_diagram(
        title="Kose Dekhi 18.2 Q8: Equal-Area ΔPQR & ΔSQR on Same Base QR ⇒ FG ∥ QR",
        caption="Equal area on base QR ⇒ PS ∥ QR; in ΔMPS, MF/FP = MG/GS = 1/2 ⇒ FG ∥ PS ⇒ FG ∥ QR.",
        points=[
            pt("Q", Q[0], Q[1], "Q", -15, 10),
            pt("R", R[0], R[1], "R", 15, 10),
            pt("P", P[0], P[1], "P", -12, -10),
            pt("S", S[0], S[1], "S", 12, -10),
            pt("M", M[0], M[1], "M", 0, 16, "dot"),
            pt("F", F[0], F[1], "F", -16, -2),
            pt("G", G[0], G[1], "G", 16, -2),
        ],
        segments=[
            seg("Q", "R", "teal", thick=True, arrows=True),
            seg("P", "S", "teal", dashed=True, arrows=True),
            seg("P", "Q", "primary"),
            seg("P", "R", "primary"),
            seg("S", "Q", "indigo"),
            seg("S", "R", "indigo"),
            seg("M", "P", "gold", dashed=True),
            seg("M", "S", "gold", dashed=True),
            seg("F", "G", "vermilion", thick=True, arrows=True),
        ],
    )


def diag_18_2_q9():
    # Isosceles trapezium ABCD (AB ∥ DC, AD = BC); CE ∥ DA meets AB at E ⇒ ∠A = ∠B and ∠D = ∠C
    A, B = (76.0, 232.0), (364.0, 232.0)
    D, C = (138.0, 74.0), (302.0, 74.0)
    E = (A[0] + (C[0] - D[0]), A[1])  # parallelogram AECD!
    return geo_diagram(
        title="Kose Dekhi 18.2 Q9: Base Angles of an Isosceles Trapezium are Equal",
        caption="Draw CE ∥ DA: AECD is a parallelogram ⇒ CE = DA = CB ⇒ ∠CEB = ∠CBE; ∠DAB = ∠CEB ⇒ ∠A = ∠B.",
        polygons=[{"points": ["A", "B", "C", "D"], "fill": "rgba(15, 92, 110, 0.07)"}],
        points=[
            pt("A", A[0], A[1], "A", -15, 10),
            pt("B", B[0], B[1], "B", 15, 10),
            pt("C", C[0], C[1], "C", 15, -8),
            pt("D", D[0], D[1], "D", -15, -8),
            pt("E", E[0], E[1], "E", 0, 16),
        ],
        segments=[
            seg("A", "B", "teal", thick=True, arrows=True),
            seg("D", "C", "teal", thick=True, arrows=True),
            seg("A", "D", "vermilion", thick=True, ticks=1),
            seg("B", "C", "vermilion", thick=True, ticks=1),
            seg("C", "E", "gold", thick=True, dashed=True, ticks=1),
        ],
        angleMarkers=[
            {"vertex": "A", "p1": "B", "p2": "D", "radius": 24, "color": "indigo"},
            {"vertex": "E", "p1": "B", "p2": "C", "radius": 22, "color": "indigo"},
            {"vertex": "B", "p1": "C", "p2": "A", "radius": 24, "color": "indigo"},
        ],
    )


def diag_18_2_q10():
    # ΔABC & ΔDBC on same base BC; E on BC; EF ∥ AB (F on AC), EG ∥ BD (G on DC) ⇒ AD ∥ FG
    B, C = (74.0, 240.0), (366.0, 240.0)
    A, D = (146.0, 48.0), (290.0, 68.0)
    E = lerp(B, C, 0.42)
    # F on AC with CF/CA = CE/CB = 0.58
    F = lerp(C, A, 0.58)
    G = lerp(C, D, 0.58)
    return geo_diagram(
        title="Kose Dekhi 18.2 Q10: EF ∥ AB and EG ∥ BD on Same Base BC ⇒ AD ∥ FG",
        caption="Thales in ΔABC & ΔDBC gives CF/FA = CE/EB = CG/GD ⇒ by Converse of Thales in ΔCAD, FG ∥ AD.",
        points=[
            pt("A", A[0], A[1], "A", -10, -12),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("D", D[0], D[1], "D", 12, -10),
            pt("E", E[0], E[1], "E", 0, 16),
            pt("F", F[0], F[1], "F", -14, -8),
            pt("G", G[0], G[1], "G", 16, -2),
        ],
        segments=[
            seg("B", "C", "primary", thick=True),
            seg("A", "B", "teal", thick=True),
            seg("A", "C", "primary"),
            seg("D", "B", "indigo", thick=True),
            seg("D", "C", "primary"),
            seg("E", "F", "teal", dashed=True),
            seg("E", "G", "indigo", dashed=True),
            seg("A", "D", "vermilion", thick=True, arrows=True),
            seg("F", "G", "vermilion", thick=True, arrows=True),
        ],
    )


def diag_18_2_q11a():
    # Official p.245 fig 11(A)(iii): ΔABC with DE ∥ BC, AD=x+3, DB=3x+19, AE=x, EC=3x+4 ⇒ x=2
    A, B, C = (220.0, 40.0), (80.0, 242.0), (360.0, 242.0)
    # Exact proportions for x = 2: AD = 5, DB = 25 -> t = 5/30 = 1/6 (use visually balanced 0.38 with exact labels!)
    D, E = lerp(A, B, 0.36), lerp(A, C, 0.36)
    return geo_diagram(
        title="Kose Dekhi 18.2 Q11(A)(iii): Solving x via Thales Theorem (x = 2)",
        caption="DE ∥ BC ⇒ (x + 3)/(3x + 19) = x/(3x + 4) ⇒ 3x² + 13x + 12 = 3x² + 19x ⇒ 6x = 12 ⇒ x = 2.",
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("D", D[0], D[1], "D", -16, -2),
            pt("E", E[0], E[1], "E", 16, -2),
        ],
        segments=[
            seg("A", "D", "primary", thick=True, label="x+3", labelOffset=[-20, -4]),
            seg("D", "B", "primary", thick=True, label="3x+19", labelOffset=[-28, 4]),
            seg("A", "E", "primary", thick=True, label="x", labelOffset=[16, -4]),
            seg("E", "C", "primary", thick=True, label="3x+4", labelOffset=[26, 4]),
            seg("B", "C", "teal", thick=True, arrows=True),
            seg("D", "E", "vermilion", thick=True, arrows=True),
        ],
    )


def diag_18_2_q12i():
    # Official p.245 fig 12(i): ΔABC with AD/DB = AE/EC and ∠ADE = ∠ACB ⇒ isosceles ΔABC
    A, B, C = (220.0, 42.0), (88.0, 240.0), (352.0, 240.0)
    D, E = lerp(A, B, 0.48), lerp(A, C, 0.48)
    return geo_diagram(
        title="Kose Dekhi 18.2 Q12(i): AD/DB = AE/EC & ∠ADE = ∠ACB ⇒ Isosceles ΔABC",
        caption="Converse of Thales ⇒ DE ∥ BC ⇒ ∠ABC = ∠ADE = ∠ACB ⇒ AB = AC (Isosceles triangle).",
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("D", D[0], D[1], "D", -16, -2),
            pt("E", E[0], E[1], "E", 16, -2),
        ],
        segments=[
            seg("A", "B", "primary", thick=True, ticks=1),
            seg("A", "C", "primary", thick=True, ticks=1),
            seg("B", "C", "teal", thick=True, arrows=True),
            seg("D", "E", "vermilion", thick=True, arrows=True),
        ],
        angleMarkers=[
            {"vertex": "D", "p1": "A", "p2": "E", "radius": 18, "color": "vermilion"},
            {"vertex": "B", "p1": "A", "p2": "C", "radius": 22, "color": "teal"},
            {"vertex": "C", "p1": "A", "p2": "B", "radius": 22, "color": "vermilion"},
        ],
    )


def diag_18_2_q12ii():
    # Official p.245 fig 12(ii): DE ∥ BC, AD:BD = 3:5 ⇒ Area(ΔADE) : Area(ΔCDE) = 3 : 5
    A, B, C = (220.0, 40.0), (84.0, 242.0), (356.0, 242.0)
    D, E = lerp(A, B, 3 / 8), lerp(A, C, 3 / 8)
    return geo_diagram(
        title="Kose Dekhi 18.2 Q12(ii): Area(ΔADE) : Area(ΔCDE) with AD : BD = 3 : 5",
        caption="AE/EC = AD/BD = 3/5; common vertex D on line AC ⇒ Area(ΔADE) : Area(ΔCDE) = AE : EC = 3 : 5.",
        polygons=[
            {"points": ["A", "D", "E"], "fill": "rgba(15, 92, 110, 0.14)"},
            {"points": ["C", "D", "E"], "fill": "rgba(217, 79, 43, 0.12)"},
        ],
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("D", D[0], D[1], "D", -16, -2),
            pt("E", E[0], E[1], "E", 16, -2),
        ],
        segments=[
            seg("A", "D", "primary", thick=True, label="3", labelOffset=[-14, -4]),
            seg("D", "B", "primary", thick=True, label="5", labelOffset=[-14, 4]),
            seg("A", "C", "primary", thick=True),
            seg("B", "C", "teal", thick=True, arrows=True),
            seg("D", "E", "vermilion", thick=True, arrows=True),
            seg("D", "C", "gold", thick=True, dashed=True),
        ],
    )


def diag_18_2_q12iii():
    # Official p.245 fig 12(iii): ΔCAB with C at top, LM ∥ AB, AL = x-3, AC = 2x, BM = x-2, BC = 2x+3 ⇒ x=9
    C, A, B = (220.0, 40.0), (84.0, 242.0), (356.0, 242.0)
    # Exact for x = 9: AL = 6, AC = 18 ⇒ CL/CA = 2/3
    L, M = lerp(C, A, 2 / 3), lerp(C, B, 2 / 3)
    return geo_diagram(
        title="Kose Dekhi 18.2 Q12(iii): ΔCAB with LM ∥ AB (x = 9)",
        caption="LM ∥ AB ⇒ AL/AC = BM/BC ⇒ (x−3)/(2x) = (x−2)/(2x+3) ⇒ x = 9.",
        points=[
            pt("C", C[0], C[1], "C", 0, -14),
            pt("A", A[0], A[1], "A", -15, 10),
            pt("B", B[0], B[1], "B", 15, 10),
            pt("L", L[0], L[1], "L", -16, -2),
            pt("M", M[0], M[1], "M", 16, -2),
        ],
        segments=[
            seg("C", "A", "primary", thick=True),
            seg("C", "B", "primary", thick=True),
            seg("A", "B", "teal", thick=True, arrows=True),
            seg("L", "M", "vermilion", thick=True, arrows=True),
            seg("L", "A", "gold", thick=True, label="x−3", labelOffset=[-22, 2]),
            seg("M", "B", "gold", thick=True, label="x−2", labelOffset=[22, 2]),
        ],
    )


def diag_18_2_q12iv():
    # Official p.245 fig 12(iv): ΔABC with DE ∥ PQ ∥ BC; AD=3, DP=x=15/4, PB=4; AE=4, EQ=5, QC=y=16/3
    A, B, C = (220.0, 38.0), (76.0, 246.0), (364.0, 246.0)
    tot = 3 + 3.75 + 4  # 10.75
    t1, t2 = 3 / tot, (3 + 3.75) / tot
    D, E = lerp(A, B, t1), lerp(A, C, t1)
    P, Q = lerp(A, B, t2), lerp(A, C, t2)
    return geo_diagram(
        title="Kose Dekhi 18.2 Q12(iv): Parallel Lines DE ∥ PQ ∥ BC in ΔABC",
        caption="Exact scale: AD/AE = DP/EQ = PB/QC ⇒ 3/4 = x/5 = 4/y ⇒ x = 15/4 cm, y = 16/3 cm.",
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("D", D[0], D[1], "D", -16, -2),
            pt("E", E[0], E[1], "E", 16, -2),
            pt("P", P[0], P[1], "P", -16, -2),
            pt("Q", Q[0], Q[1], "Q", 16, -2),
        ],
        segments=[
            seg("A", "D", "primary", thick=True, label="3", labelOffset=[-14, -4]),
            seg("D", "P", "primary", thick=True, label="x", labelOffset=[-14, 0]),
            seg("P", "B", "primary", thick=True, label="4", labelOffset=[-14, 4]),
            seg("A", "E", "primary", thick=True, label="4", labelOffset=[14, -4]),
            seg("E", "Q", "primary", thick=True, label="5", labelOffset=[14, 0]),
            seg("Q", "C", "primary", thick=True, label="y", labelOffset=[14, 4]),
            seg("D", "E", "vermilion", thick=True, arrows=True),
            seg("P", "Q", "gold", thick=True, arrows=True),
            seg("B", "C", "teal", thick=True, arrows=True),
        ],
    )


def diag_18_2_q12v():
    # Official p.245 fig 12(v): A-D-B-X collinear, DE ∥ BC, BE ∥ XC, AD/DB = 2/1 ⇒ AB/BX = 2/1 ⇒ AX/XB = 3/1
    A = (240.0, 38.0)
    X = (68.0, 248.0)
    C = (376.0, 178.0)
    # AB/BX = 2/1 ⇒ B = lerp(A, X, 2/3)
    B = lerp(A, X, 2 / 3)
    # AD/DB = 2/1 ⇒ D = lerp(A, B, 2/3)
    D = lerp(A, B, 2 / 3)
    # AE/EC = 2/1 ⇒ E = lerp(A, C, 2/3)
    E = lerp(A, C, 2 / 3)
    return geo_diagram(
        title="Kose Dekhi 18.2 Q12(v): DE ∥ BC & BE ∥ XC with AD : DB = 2 : 1",
        caption="Exact 2:1 ratios: AE/EC = AD/DB = 2/1 ⇒ AB/BX = AE/EC = 2/1 ⇒ AX/XB = (AB+BX)/BX = 3/1.",
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("D", D[0], D[1], "D", -16, -4),
            pt("B", B[0], B[1], "B", -16, -2),
            pt("X", X[0], X[1], "X", -15, 10),
            pt("E", E[0], E[1], "E", 14, -8),
            pt("C", C[0], C[1], "C", 15, 6),
        ],
        segments=[
            seg("A", "X", "primary", thick=True),
            seg("A", "C", "primary", thick=True),
            seg("D", "E", "vermilion", thick=True, arrows=True),
            seg("B", "C", "vermilion", thick=True, arrows=True),
            seg("B", "E", "teal", thick=True, arrows=True),
            seg("X", "C", "teal", thick=True, arrows=True),
        ],
        annotations=[{"x": 240, "y": 274, "text": "AB/BX = AE/EC = AD/DB = 2/1  ⇒  AX/XB = 3/1", "color": "vermilion"}],
    )


# ===================== KOSE DEKHI 18.3 DIAGRAMS =====================

def diag_18_3_q1():
    # Official p.253 Q1 Pair 1 (similar, ratio 1:2): ΔABC (2, 2.5, 3) & ΔPQR (5, 4, 6)
    s = 26.0
    # ΔABC: BC=2.5 (horiz), AB=2, AC=3
    B = (58.0, 214.0)
    C = (r2(58.0 + 2.5 * s), 214.0)
    xA = (2**2 + 2.5**2 - 3**2) / (2 * 2.5)
    yA = math.sqrt(2**2 - xA**2)
    A = (r2(B[0] + xA * s), r2(B[1] - yA * s))
    # ΔPQR: QR=4 (horiz), PQ=5, PR=6
    Q = (232.0, 214.0)
    R = (r2(232.0 + 4 * s), 214.0)
    xP = (5**2 + 4**2 - 6**2) / (2 * 4)
    yP = math.sqrt(5**2 - xP**2)
    P = (r2(Q[0] + xP * s), r2(Q[1] - yP * s))
    return geo_diagram(
        title="Kose Dekhi 18.3 Q1: First Triangle Pair is Similar (SSS Ratio 1 : 2)",
        caption="AB/QR = 2/4 = BC/PQ = 2.5/5 = CA/PR = 3/6 = 1/2 ⇒ ΔABC ∼ ΔRQP (First pair similar; second pair not).",
        polygons=[
            {"points": ["A", "B", "C"], "fill": "rgba(15, 92, 110, 0.12)"},
            {"points": ["P", "Q", "R"], "fill": "rgba(217, 79, 43, 0.1)"},
        ],
        points=[
            pt("A", A[0], A[1], "A", -4, -14),
            pt("B", B[0], B[1], "B", -14, 10),
            pt("C", C[0], C[1], "C", 14, 10),
            pt("P", P[0], P[1], "P", -4, -14),
            pt("Q", Q[0], Q[1], "Q", -14, 10),
            pt("R", R[0], R[1], "R", 14, 10),
        ],
        segments=[
            seg("A", "B", "teal", thick=True, label="2", labelOffset=[-12, -2]),
            seg("B", "C", "teal", thick=True, label="2.5", labelOffset=[0, 16]),
            seg("C", "A", "teal", thick=True, label="3", labelOffset=[14, -6]),
            seg("P", "Q", "vermilion", thick=True, label="5", labelOffset=[-14, -4]),
            seg("Q", "R", "vermilion", thick=True, label="4", labelOffset=[0, 16]),
            seg("R", "P", "vermilion", thick=True, label="6", labelOffset=[16, -6]),
        ],
        annotations=[{"x": 220, "y": 272, "text": "2/4 = 2.5/5 = 3/6 = 1/2  ⇒  ΔABC ∼ ΔRQP (SSS)", "color": "vermilion"}],
    )


def diag_18_3_q2():
    # Official p.253 Q2: ΔXYZ (4.2, 7, 5.2; ∠X=75°, ∠Y=65° -> ∠Z=40°) & ΔCBA (8.4, 14, 10.4) -> ∠A = 40°
    s = 13.0
    # ΔXYZ: YZ = 7 -> 91 px
    Y = (44.0, 218.0)
    Z = (r2(44.0 + 7 * s), 218.0)
    # Using exact angles ∠Y = 65°, ∠Z = 40° (side ratios closely match book's 4.2, 5.2, 7)
    xX = 4.2 * math.cos(math.radians(65))
    yX = 4.2 * math.sin(math.radians(65))
    X = (r2(Y[0] + xX * s), r2(Y[1] - yX * s))
    # ΔABC: AB = 14 -> 182 px, C at top-right matching book orientation (A left, B right, AC=10.4, CB=8.4)
    A = (206.0, 218.0)
    B = (r2(206.0 + 14 * s), 218.0)
    xC = 14 - 8.4 * math.cos(math.radians(65))
    yC = 8.4 * math.sin(math.radians(65))
    C = (r2(A[0] + xC * s), r2(A[1] - yC * s))
    return geo_diagram(
        title="Kose Dekhi 18.3 Q2: SSS Similarity ΔXYZ ∼ ΔCBA ⇒ ∠A = 40°",
        caption="XY/CB = YZ/BA = XZ/CA = 1/2 ⇒ ΔXYZ ∼ ΔCBA ⇒ ∠A = ∠Z = 180° − (75° + 65°) = 40°.",
        polygons=[
            {"points": ["X", "Y", "Z"], "fill": "rgba(15, 92, 110, 0.1)"},
            {"points": ["A", "B", "C"], "fill": "rgba(217, 79, 43, 0.09)"},
        ],
        points=[
            pt("X", X[0], X[1], "X", 0, -14),
            pt("Y", Y[0], Y[1], "Y", -12, 12),
            pt("Z", Z[0], Z[1], "Z", 12, 12),
            pt("A", A[0], A[1], "A", -12, 12),
            pt("B", B[0], B[1], "B", 12, 12),
            pt("C", C[0], C[1], "C", 4, -14),
        ],
        segments=[
            seg("X", "Y", "teal", thick=True, label="4.2", labelOffset=[-16, -2]),
            seg("Y", "Z", "teal", thick=True, label="7", labelOffset=[0, 15]),
            seg("X", "Z", "teal", thick=True, label="5.2", labelOffset=[16, -6]),
            seg("A", "B", "vermilion", thick=True, label="14", labelOffset=[0, 15]),
            seg("B", "C", "vermilion", thick=True, label="8.4", labelOffset=[18, 0]),
            seg("A", "C", "vermilion", thick=True, label="10.4", labelOffset=[-22, -8]),
        ],
        angleMarkers=[
            {"vertex": "Y", "p1": "Z", "p2": "X", "radius": 18, "label": "65°", "color": "teal"},
            {"vertex": "A", "p1": "B", "p2": "C", "radius": 24, "label": "40°", "color": "vermilion"},
        ],
        annotations=[{"x": 220, "y": 274, "text": "∠X = 75°, ∠Y = 65°  ⇒  ∠Z = 40° = ∠A", "color": "vermilion"}],
    )


def diag_18_3_q3():
    # Official p.253 Q3: Tower PQ (42 m) shadow QC (28 m) & Stick AB (6 cm) shadow BC (4 cm)
    Q, C = (96.0, 234.0), (360.0, 234.0)
    P = (96.0, 48.0)
    B = lerp(C, Q, 0.25)
    A = (B[0], r2(C[1] - (C[1] - P[1]) * 0.25))
    return geo_diagram(
        title="Kose Dekhi 18.3 Q3: Tower & Stick Shadows via Similar Triangles",
        caption="ΔPQC ∼ ΔABC (AA) ⇒ PQ/AB = QC/BC ⇒ PQ/6 = 28/4 ⇒ Tower height PQ = 42 m.",
        polygons=[
            {"points": ["P", "Q", "C"], "fill": "rgba(15, 92, 110, 0.08)"},
            {"points": ["A", "B", "C"], "fill": "rgba(217, 79, 43, 0.14)"},
        ],
        points=[
            pt("P", P[0], P[1], "P", -14, -6),
            pt("Q", Q[0], Q[1], "Q", -14, 12),
            pt("C", C[0], C[1], "C", 14, 10),
            pt("A", A[0], A[1], "A", 4, -14),
            pt("B", B[0], B[1], "B", 0, 16),
        ],
        segments=[
            seg("P", "Q", "vermilion", thick=True, label="PQ = 42 m", labelOffset=[-36, 0]),
            seg("Q", "C", "primary", thick=True, label="28 m", labelOffset=[-32, 18]),
            seg("P", "C", "gold", dashed=True),
            seg("A", "B", "teal", thick=True, label="6 cm", labelOffset=[-20, 0]),
            seg("B", "C", "indigo", thick=True, label="4 cm", labelOffset=[0, 16]),
        ],
        rightAngles=[
            {"vertex": "Q", "p1": "P", "p2": "C", "size": 10},
            {"vertex": "B", "p1": "A", "p2": "C", "size": 8},
        ],
    )


def diag_18_3_q4():
    # Midpoint theorem proved via SAS similarity ΔADE ∼ ΔABC
    A, B, C = (220.0, 42.0), (80.0, 240.0), (360.0, 240.0)
    D, E = lerp(A, B, 0.5), lerp(A, C, 0.5)
    return geo_diagram(
        title="Kose Dekhi 18.3 Q4: Midpoint Theorem Proved by SAS Similarity",
        caption="AD/AB = AE/AC = 1/2 & common ∠A ⇒ ΔADE ∼ ΔABC ⇒ DE ∥ BC & DE = ½ BC.",
        polygons=[{"points": ["A", "D", "E"], "fill": "rgba(217, 79, 43, 0.1)"}],
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("D", D[0], D[1], "D", -16, -2),
            pt("E", E[0], E[1], "E", 16, -2),
        ],
        segments=[
            seg("A", "D", "primary", thick=True, ticks=1),
            seg("D", "B", "primary", thick=True, ticks=1),
            seg("A", "E", "primary", thick=True, ticks=2),
            seg("E", "C", "primary", thick=True, ticks=2),
            seg("D", "E", "vermilion", thick=True, arrows=True),
            seg("B", "C", "teal", thick=True, arrows=True),
        ],
        annotations=[{"x": 220, "y": 274, "text": "ΔADE ∼ ΔABC (SAS)  ⇒  DE ∥ BC and DE = ½ BC", "color": "vermilion"}],
    )


def diag_18_3_q5():
    # Three concurrent lines through O cut by two parallels ABC ∥ XYZ ⇒ AB : BC = XY : YZ
    O = (220.0, 34.0)
    X, Y, Z = (68.0, 242.0), (206.0, 242.0), (374.0, 242.0)
    A, B, C = lerp(O, X, 0.55), lerp(O, Y, 0.55), lerp(O, Z, 0.55)
    return geo_diagram(
        title="Kose Dekhi 18.3 Q5: Concurrent Rays Cut by Parallel Lines ABC ∥ XYZ",
        caption="ΔOAB ∼ ΔOXY & ΔOBC ∼ ΔOYZ ⇒ AB/XY = OB/OY = BC/YZ ⇒ AB : BC = XY : YZ.",
        points=[
            pt("O", O[0], O[1], "O", 0, -14),
            pt("A", A[0], A[1], "A", -15, -4),
            pt("B", B[0], B[1], "B", 13, -8),
            pt("C", C[0], C[1], "C", 15, -4),
            pt("X", X[0], X[1], "X", -15, 10),
            pt("Y", Y[0], Y[1], "Y", 0, 16),
            pt("Z", Z[0], Z[1], "Z", 15, 10),
        ],
        segments=[
            seg("O", "X", "primary"),
            seg("O", "Y", "gold", thick=True),
            seg("O", "Z", "primary"),
            seg("A", "C", "vermilion", thick=True, arrows=True),
            seg("X", "Z", "teal", thick=True, arrows=True),
        ],
        annotations=[{"x": 220, "y": 278, "text": "AB / XY = OB / OY = BC / YZ  ⇒  AB : BC = XY : YZ", "color": "vermilion"}],
    )


def diag_18_3_q6():
    # Trapezium PQRS (PQ ∥ SR, SR = 2PQ); diagonals PR & QS meet at O ⇒ trisection!
    S, R = (76.0, 236.0), (364.0, 236.0)  # SR = 288
    P, Q = (148.0, 62.0), (292.0, 62.0)  # PQ = 144 = SR/2
    O = line_intersect(P, R, Q, S)  # exact 1/3 down from PQ!
    return geo_diagram(
        title="Kose Dekhi 18.3 Q6: Trapezium Diagonals (SR = 2PQ ⇒ Trisection at O)",
        caption="ΔPOQ ∼ ΔROS (AA) ⇒ OP/OR = OQ/OS = PQ/SR = 1/2 ⇒ OP = ⅓ PR & OQ = ⅓ QS.",
        polygons=[
            {"points": ["P", "O", "Q"], "fill": "rgba(217, 79, 43, 0.12)"},
            {"points": ["R", "O", "S"], "fill": "rgba(15, 92, 110, 0.1)"},
        ],
        points=[
            pt("P", P[0], P[1], "P", -14, -8),
            pt("Q", Q[0], Q[1], "Q", 14, -8),
            pt("R", R[0], R[1], "R", 15, 10),
            pt("S", S[0], S[1], "S", -15, 10),
            pt("O", O[0], O[1], "O", 0, -14, "dot"),
        ],
        segments=[
            seg("P", "Q", "vermilion", thick=True, arrows=True, label="PQ", labelOffset=[0, -12]),
            seg("S", "R", "teal", thick=True, arrows=True, label="SR = 2PQ", labelOffset=[0, 16]),
            seg("P", "S", "primary", thick=True),
            seg("Q", "R", "primary", thick=True),
            seg("P", "R", "indigo", thick=True),
            seg("Q", "S", "gold", thick=True),
        ],
        annotations=[{"x": 220, "y": 276, "text": "OP : OR = OQ : OS = 1 : 2  ⇒  O trisects PR & QS", "color": "vermilion"}],
    )


def diag_18_3_q7():
    # Parallelogram PQRS; line through S cuts PQ at X and produced RQ at Y ⇒ PS:PX = QY:QX = RY:RS
    S, R = (72.0, 74.0), (244.0, 74.0)
    P, Q = (112.0, 174.0), (284.0, 174.0)
    X = lerp(P, Q, 0.62)
    Y = line_intersect(S, X, R, Q)
    return geo_diagram(
        title="Kose Dekhi 18.3 Q7: Parallelogram PQRS & Line SXY",
        caption="ΔSPX ∼ ΔYQX ∼ ΔYRS (AA) ⇒ PS : PX = QY : QX = RY : RS.",
        polygons=[
            {"points": ["S", "P", "X"], "fill": "rgba(15, 92, 110, 0.1)"},
            {"points": ["Y", "Q", "X"], "fill": "rgba(217, 79, 43, 0.12)"},
        ],
        points=[
            pt("S", S[0], S[1], "S", -14, -8),
            pt("R", R[0], R[1], "R", 14, -8),
            pt("P", P[0], P[1], "P", -15, 8),
            pt("Q", Q[0], Q[1], "Q", 15, -4),
            pt("X", X[0], X[1], "X", -4, 16),
            pt("Y", Y[0], Y[1], "Y", 14, 10),
        ],
        segments=[
            seg("S", "R", "teal", thick=True, arrows=True),
            seg("P", "Q", "teal", thick=True, arrows=True),
            seg("P", "S", "indigo", thick=True),
            seg("R", "Y", "indigo", thick=True),
            seg("S", "Y", "vermilion", thick=True),
        ],
    )


def diag_18_3_q8():
    # Two similar acute triangles ΔABC & ΔPQR with circumcentres X, Y ⇒ BX : QY = BC : QR
    A, B, C = (104.0, 76.0), (46.0, 214.0), (176.0, 214.0)
    Xx, Xy, r1 = circumcenter(A, B, C)
    # Scale 1.35 for ΔPQR
    sc = 1.32
    P = (r2(218 + (A[0] - 46) * sc), r2(226 - (214 - A[1]) * sc))
    Q = (218.0, 226.0)
    R = (r2(218 + (C[0] - 46) * sc), 226.0)
    Yx, Yy, r2c = circumcenter(P, Q, R)
    return geo_diagram(
        title="Kose Dekhi 18.3 Q8: Circumradii of Similar Acute Triangles",
        caption="∠BXC = 2∠A = 2∠P = ∠QYR & isosceles ⇒ ΔXBC ∼ ΔYQR ⇒ BX : QY = BC : QR.",
        circles=[
            {"cx": Xx, "cy": Xy, "r": r1, "color": "teal", "dashed": True},
            {"cx": Yx, "cy": Yy, "r": r2c, "color": "indigo", "dashed": True},
        ],
        polygons=[
            {"points": ["X", "B", "C"], "fill": "rgba(15, 92, 110, 0.14)"},
            {"points": ["Y", "Q", "R"], "fill": "rgba(217, 79, 43, 0.12)"},
        ],
        points=[
            pt("A", A[0], A[1], "A", 0, -13),
            pt("B", B[0], B[1], "B", -13, 10),
            pt("C", C[0], C[1], "C", 13, 10),
            pt("X", Xx, Xy, "X", 0, -12, "center"),
            pt("P", P[0], P[1], "P", 0, -13),
            pt("Q", Q[0], Q[1], "Q", -13, 10),
            pt("R", R[0], R[1], "R", 13, 10),
            pt("Y", Yx, Yy, "Y", 0, -12, "center"),
        ],
        segments=[
            seg("A", "B", "primary"), seg("B", "C", "teal", thick=True), seg("C", "A", "primary"),
            seg("X", "B", "vermilion", thick=True), seg("X", "C", "vermilion"),
            seg("P", "Q", "primary"), seg("Q", "R", "indigo", thick=True), seg("R", "P", "primary"),
            seg("Y", "Q", "vermilion", thick=True), seg("Y", "R", "vermilion"),
        ],
    )


def diag_18_3_q9():
    # Intersecting chords PQ and RS inside circle at X ⇒ ΔPXS ∼ ΔRXQ ⇒ PX·XQ = RX·XS
    cx, cy, r = 220.0, 146.0, 94.0
    P = circle_pt(cx, cy, r, 145)
    Q = circle_pt(cx, cy, r, -25)
    R = circle_pt(cx, cy, r, 45)
    S = circle_pt(cx, cy, r, -135)
    X = line_intersect(P, Q, R, S)
    return geo_diagram(
        title="Kose Dekhi 18.3 Q9: Intersecting Chords Theorem (PX·XQ = RX·XS)",
        caption="∠SPX = ∠QRX (same arc SQ) & vertically opposite ∠PXS = ∠RXQ ⇒ ΔPXS ∼ ΔRXQ ⇒ PX·XQ = RX·XS.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[
            {"points": ["P", "X", "S"], "fill": "rgba(15, 92, 110, 0.14)"},
            {"points": ["R", "X", "Q"], "fill": "rgba(217, 79, 43, 0.12)"},
        ],
        points=[
            pt("P", P[0], P[1], "P", -14, -8),
            pt("Q", Q[0], Q[1], "Q", 14, 8),
            pt("R", R[0], R[1], "R", 12, -10),
            pt("S", S[0], S[1], "S", -14, 12),
            pt("X", X[0], X[1], "X", 2, -14, "dot"),
        ],
        segments=[
            seg("P", "Q", "primary", thick=True),
            seg("R", "S", "primary", thick=True),
            seg("P", "S", "teal", thick=True),
            seg("R", "Q", "vermilion", thick=True),
        ],
        annotations=[{"x": 220, "y": 274, "text": "ΔPXS ∼ ΔRXQ  ⇒  PX · XQ = RX · XS", "color": "vermilion"}],
    )


def diag_18_3_q10():
    # PR ⊥ PQ, QS ⊥ PQ; PS & QR cross at O; OT ⊥ PQ ⇒ 1/OT = 1/PR + 1/QS
    P, Q = (84.0, 236.0), (356.0, 236.0)
    R = (84.0, 56.0)   # PR = 180
    S = (356.0, 116.0) # QS = 120 -> OT = 180*120/(180+120) = 72
    O = line_intersect(P, S, Q, R)
    T = (O[0], P[1])
    return geo_diagram(
        title="Kose Dekhi 18.3 Q10: Harmonic Altitude Identity 1/OT = 1/PR + 1/QS",
        caption="OT/PR = QT/PQ and OT/QS = PT/PQ ⇒ OT/PR + OT/QS = (QT + PT)/PQ = 1 ⇒ 1/OT = 1/PR + 1/QS.",
        polygons=[{"points": ["P", "Q", "O"], "fill": "rgba(217, 79, 43, 0.08)"}],
        points=[
            pt("P", P[0], P[1], "P", -14, 12),
            pt("Q", Q[0], Q[1], "Q", 14, 12),
            pt("R", R[0], R[1], "R", -14, -8),
            pt("S", S[0], S[1], "S", 14, -8),
            pt("O", O[0], O[1], "O", 0, -14, "dot"),
            pt("T", T[0], T[1], "T", 0, 16),
        ],
        segments=[
            seg("P", "Q", "primary", thick=True),
            seg("P", "R", "teal", thick=True, arrows=True),
            seg("Q", "S", "indigo", thick=True, arrows=True),
            seg("O", "T", "vermilion", thick=True, arrows=True),
            seg("P", "S", "gold", thick=True),
            seg("Q", "R", "gold", thick=True),
        ],
        rightAngles=[
            {"vertex": "P", "p1": "R", "p2": "Q", "size": 10},
            {"vertex": "Q", "p1": "S", "p2": "P", "size": 10},
            {"vertex": "T", "p1": "O", "p2": "Q", "size": 9},
        ],
        annotations=[{"x": 220, "y": 276, "text": "1/OT = 1/PR + 1/QS", "color": "vermilion"}],
    )


def diag_18_3_q11():
    # Inscribed ΔABC, diameter AD, altitude AE ⊥ BC ⇒ ΔAEB ∼ ΔACD ⇒ AB·AC = AE·AD
    cx, cy, r = 220.0, 148.0, 94.0
    A = circle_pt(cx, cy, r, 108)
    D = circle_pt(cx, cy, r, -72)
    B = circle_pt(cx, cy, r, 215)
    C = circle_pt(cx, cy, r, -25)
    E = foot_of_perp(A, B, C)
    return geo_diagram(
        title="Kose Dekhi 18.3 Q11: Inscribed ΔABC, Diameter AD & Altitude AE",
        caption="∠AEB = ∠ACD = 90° and ∠ABE = ∠ADC (same arc AC) ⇒ ΔAEB ∼ ΔACD ⇒ AB·AC = AE·AD.",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[
            {"points": ["A", "E", "B"], "fill": "rgba(15, 92, 110, 0.12)"},
            {"points": ["A", "C", "D"], "fill": "rgba(217, 79, 43, 0.1)"},
        ],
        points=[
            pt("O", cx, cy, "O", -14, 0, "center"),
            pt("A", A[0], A[1], "A", -4, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 8),
            pt("D", D[0], D[1], "D", 10, 14),
            pt("E", E[0], E[1], "E", -6, 16, "dot"),
        ],
        segments=[
            seg("A", "B", "primary", thick=True),
            seg("A", "C", "primary", thick=True),
            seg("B", "C", "primary", thick=True),
            seg("A", "D", "vermilion", thick=True),
            seg("C", "D", "vermilion", dashed=True),
            seg("A", "E", "gold", thick=True),
        ],
        rightAngles=[
            {"vertex": "E", "p1": "A", "p2": "C", "size": 9},
            {"vertex": "C", "p1": "A", "p2": "D", "size": 9},
        ],
        annotations=[{"x": 220, "y": 276, "text": "ΔAEB ∼ ΔACD  ⇒  AB · AC = AE · AD", "color": "vermilion"}],
    )


# ===================== KOSE DEKHI 18.4 DIAGRAMS =====================

def _right_tri_alt_diag(title, caption, seg_labels):
    """Exact right triangle ABC with ∠B = 90° and altitude BD ⊥ AC (B at top, AC horizontal!)."""
    # AC = 300, AD = 96, DC = 204 -> BD = sqrt(96*204) = 139.94
    A = (70.0, 232.0)
    C = (370.0, 232.0)
    D = (166.0, 232.0)
    BD = math.sqrt(96 * 204)
    B = (166.0, r2(232.0 - BD))
    segs = [
        seg("A", "B", "teal", thick=True, label=seg_labels.get("AB"), labelOffset=[-22, -8]),
        seg("B", "C", "indigo", thick=True, label=seg_labels.get("BC"), labelOffset=[22, -8]),
        seg("A", "D", "primary", thick=True, label=seg_labels.get("AD"), labelOffset=[0, 16]),
        seg("D", "C", "primary", thick=True, label=seg_labels.get("DC"), labelOffset=[0, 16]),
        seg("B", "D", "vermilion", thick=True, dashed=True, label=seg_labels.get("BD"), labelOffset=[26, 0]),
    ]
    return geo_diagram(
        title=title,
        caption=caption,
        polygons=[
            {"points": ["A", "B", "D"], "fill": "rgba(15, 92, 110, 0.1)"},
            {"points": ["B", "D", "C"], "fill": "rgba(217, 79, 43, 0.08)"},
        ],
        points=[
            pt("A", A[0], A[1], "A", -14, 10),
            pt("B", B[0], B[1], "B", 0, -14),
            pt("C", C[0], C[1], "C", 14, 10),
            pt("D", D[0], D[1], "D", 0, 18),
        ],
        segments=segs,
        rightAngles=[
            {"vertex": "B", "p1": "A", "p2": "C", "size": 10},
            {"vertex": "D", "p1": "B", "p2": "C", "size": 9},
        ],
    )


def diag_18_4_q1():
    return _right_tri_alt_diag(
        "Kose Dekhi 18.4 Q1: Right ΔABC (∠B=90°), BD ⊥ AC (CD = 12.8 cm)",
        "By Theorem 48, BD² = AD·CD ⇒ 8² = 5·CD ⇒ CD = 64/5 = 12.8 cm.",
        {"AD": "5 cm", "BD": "8 cm", "DC": "12.8 cm"},
    )


def diag_18_4_q2():
    return _right_tri_alt_diag(
        "Kose Dekhi 18.4 Q2: Right ΔABC (∠B=90°), AD=4, CD=16 ⇒ BD=8, AB=4√5",
        "Theorem 48: BD = √(4×16) = 8 cm and AB = √(AD·AC) = √(4×20) = 4√5 cm.",
        {"AD": "4 cm", "DC": "16 cm", "BD": "8 cm", "AB": "4√5 cm"},
    )


def diag_18_4_q3():
    # Circle centre O, vertical diameter AB, parallel tangents AQ & BR, tangent QPR at P ⇒ ∠QOR=90°, PQ·PR = r²
    cx, cy, r = 152.0, 150.0, 74.0
    A = (cx, cy - r)
    B = (cx, cy + r)
    P = circle_pt(cx, cy, r, 25)
    # Tangent at P intersects horizontal lines y = cy - r (at Q) and y = cy + r (at R)
    tx, ty = -(P[1] - cy), (P[0] - cx)
    P2 = (P[0] + tx, P[1] + ty)
    Q = line_intersect(A, (A[0] + 100, A[1]), P, P2)
    R = line_intersect(B, (B[0] + 100, B[1]), P, P2)
    return geo_diagram(
        title="Kose Dekhi 18.4 Q3: Tangents at Diameter Ends & Tangent QPR ⇒ PQ·PR = r²",
        caption="∠QOR = 90° and OP ⊥ QR (OP = r) ⇒ by Theorem 48, PQ · PR = OP² = r².",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[{"points": ["O", "Q", "R"], "fill": "rgba(217, 79, 43, 0.09)"}],
        points=[
            pt("O", cx, cy, "O", -14, 4, "center"),
            pt("A", A[0], A[1], "A", -12, -10),
            pt("B", B[0], B[1], "B", -12, 14),
            pt("P", P[0], P[1], "P", 14, -4),
            pt("Q", Q[0], Q[1], "Q", 12, -10),
            pt("R", R[0], R[1], "R", 14, 12),
        ],
        segments=[
            seg("A", "B", "primary", thick=True),
            seg("A", "Q", "teal", thick=True),
            seg("B", "R", "teal", thick=True),
            seg("Q", "R", "vermilion", thick=True),
            seg("O", "Q", "indigo", thick=True),
            seg("O", "R", "indigo", thick=True),
            seg("O", "P", "gold", thick=True, label="r", labelOffset=[0, -12]),
        ],
        rightAngles=[
            {"vertex": "O", "p1": "Q", "p2": "R", "size": 10},
            {"vertex": "P", "p1": "O", "p2": "R", "size": 9},
        ],
        annotations=[{"x": 230, "y": 274, "text": "∠QOR = 90°, OP ⊥ QR  ⇒  PQ · PR = OP² = r²", "color": "vermilion"}],
    )


def diag_18_4_q4():
    # Semicircle on diameter AB, C on AB, CD ⊥ AB meets semicircle at D ⇒ CD² = AC·BC
    cx, cy, r = 220.0, 224.0, 148.0
    A, B = (cx - r, cy), (cx + r, cy)
    C = (cx - 48.0, cy)
    CD = math.sqrt(r * r - 48.0 * 48.0)
    D = (C[0], r2(cy - CD))
    return geo_diagram(
        title="Kose Dekhi 18.4 Q4: Semicircle Altitude CD is Mean Proportional of AC & BC",
        caption="∠ADB = 90° (angle in semicircle) and DC ⊥ AB ⇒ by Theorem 48, CD² = AC · BC.",
        arcs=[{"cx": cx, "cy": cy, "r": r, "startAngle": 0, "endAngle": 180, "color": "teal"}],
        polygons=[
            {"points": ["A", "C", "D"], "fill": "rgba(15, 92, 110, 0.1)"},
            {"points": ["D", "C", "B"], "fill": "rgba(217, 79, 43, 0.08)"},
        ],
        points=[
            pt("O", cx, cy, "O", 0, 16, "center"),
            pt("A", A[0], A[1], "A", -14, 12),
            pt("B", B[0], B[1], "B", 14, 12),
            pt("C", C[0], C[1], "C", 0, 16),
            pt("D", D[0], D[1], "D", -6, -14),
        ],
        segments=[
            seg("A", "B", "primary", thick=True),
            seg("A", "D", "teal", thick=True),
            seg("B", "D", "indigo", thick=True),
            seg("C", "D", "vermilion", thick=True),
        ],
        rightAngles=[
            {"vertex": "D", "p1": "A", "p2": "B", "size": 10},
            {"vertex": "C", "p1": "D", "p2": "B", "size": 9},
        ],
        annotations=[{"x": 220, "y": 274, "text": "ΔACD ∼ ΔDCB  ⇒  CD² = AC · BC", "color": "vermilion"}],
    )


def diag_18_4_q5():
    # Right ΔABC (∠A=90°), AD ⊥ BC ⇒ ΔABC / ΔACD = BC² / AC²
    B, C = (70.0, 232.0), (370.0, 232.0)
    D = (178.0, 232.0)  # BD = 108, DC = 192 -> AD = sqrt(108*192) = 144 (exact 3-4-5!)
    A = (178.0, 232.0 - 144.0)
    return geo_diagram(
        title="Kose Dekhi 18.4 Q5: Area Ratio ΔABC / ΔACD = BC² / AC²",
        caption="Area(ΔABC)/Area(ΔACD) = BC/CD, and from ΔABC ∼ ΔDAC, CD = AC²/BC ⇒ ratio = BC²/AC².",
        polygons=[
            {"points": ["A", "B", "D"], "fill": "rgba(15, 92, 110, 0.08)"},
            {"points": ["A", "D", "C"], "fill": "rgba(217, 79, 43, 0.14)"},
        ],
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -14, 10),
            pt("C", C[0], C[1], "C", 14, 10),
            pt("D", D[0], D[1], "D", 0, 16),
        ],
        segments=[
            seg("A", "B", "teal", thick=True),
            seg("A", "C", "vermilion", thick=True),
            seg("B", "C", "primary", thick=True),
            seg("A", "D", "gold", thick=True, dashed=True),
        ],
        rightAngles=[
            {"vertex": "A", "p1": "B", "p2": "C", "size": 10},
            {"vertex": "D", "p1": "A", "p2": "C", "size": 9},
        ],
        annotations=[{"x": 220, "y": 274, "text": "ΔABC / ΔACD = BC / CD = BC² / AC²", "color": "vermilion"}],
    )


def diag_18_4_q6():
    # Circle centre O, diameter AB; secant through A hits circle at C and tangent at B at D ⇒ BD²=AD·DC & AC·AD=AB²
    cx, cy, r = 146.0, 152.0, 74.0
    A = (cx, cy - r)
    B = (cx, cy + r)
    D = (348.0, cy + r)
    # Foot of B on AD is C (since ∠ACB = 90° and C lies on circle!)
    C = foot_of_perp(B, A, D)
    return geo_diagram(
        title="Kose Dekhi 18.4 Q6: Diameter AB, Tangent BD & Secant ACD",
        caption="∠ABD = 90° (Thm 40) & ∠ACB = 90° (semicircle) ⇒ Thm 48 gives BD² = AD·DC and AC·AD = AB² (constant).",
        circles=[{"cx": cx, "cy": cy, "r": r, "color": "teal"}],
        polygons=[{"points": ["A", "B", "D"], "fill": "rgba(15, 92, 110, 0.08)"}],
        points=[
            pt("O", cx, cy, "O", -14, 4, "center"),
            pt("A", A[0], A[1], "A", -12, -10),
            pt("B", B[0], B[1], "B", -12, 14),
            pt("C", C[0], C[1], "C", 14, -8),
            pt("D", D[0], D[1], "D", 14, 10),
        ],
        segments=[
            seg("A", "B", "teal", thick=True),
            seg("B", "D", "vermilion", thick=True),
            seg("A", "D", "indigo", thick=True),
            seg("B", "C", "gold", thick=True, dashed=True),
        ],
        rightAngles=[
            {"vertex": "B", "p1": "A", "p2": "D", "size": 10},
            {"vertex": "C", "p1": "B", "p2": "D", "size": 9},
        ],
        annotations=[{"x": 225, "y": 274, "text": "BD² = AD · DC   and   AC · AD = AB² (const.)", "color": "vermilion"}],
    )


def diag_18_4_q8i():
    # Official p.260 fig 8(i): ΔABC, ∠ACB = ∠BAD, AD ⊥ BC, AC=15, AB=20, BC=25 ⇒ AD = 12 cm
    sc = 11.2
    B, C = (80.0, 232.0), (80.0 + 25 * sc, 232.0)  # 360
    # BD = AB²/BC = 400/25 = 16 -> 16*sc = 179.2; AD = 12 -> 12*sc = 134.4
    D = (r2(80.0 + 16 * sc), 232.0)
    A = (D[0], r2(232.0 - 12 * sc))
    return geo_diagram(
        title="Kose Dekhi 18.4 Q8(i): 15-20-25 Right ΔABC with Altitude AD = 12 cm",
        caption="∠ACB = ∠BAD & AD ⊥ BC ⇒ ∠BAC = 90°; ΔABD ∼ ΔCBA ⇒ AD = (AB·AC)/BC = (20×15)/25 = 12 cm.",
        polygons=[{"points": ["A", "B", "C"], "fill": "rgba(15, 92, 110, 0.08)"}],
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -14, 10),
            pt("C", C[0], C[1], "C", 14, 10),
            pt("D", D[0], D[1], "D", 0, 16),
        ],
        segments=[
            seg("A", "B", "teal", thick=True, label="20 cm", labelOffset=[-22, -8]),
            seg("A", "C", "indigo", thick=True, label="15 cm", labelOffset=[22, -8]),
            seg("B", "C", "primary", thick=True, label="25 cm", labelOffset=[-20, 18]),
            seg("A", "D", "vermilion", thick=True, label="AD = 12", labelOffset=[-28, 4]),
        ],
        rightAngles=[
            {"vertex": "D", "p1": "A", "p2": "C", "size": 9},
            {"vertex": "A", "p1": "B", "p2": "C", "size": 9},
        ],
    )


def diag_18_4_q8ii():
    # Official p.260 fig 8(ii): ∠ABC=90°, BD ⊥ AC, AB=30, BD=24, AD=18 ⇒ BC = 40 cm (exact 3-4-5 scaled!)
    B = (96.0, 232.0)
    A = (96.0, 82.0)    # AB = 150 (30*5)
    C = (296.0, 232.0)  # BC = 200 (40*5)
    D = foot_of_perp(B, A, C)
    return geo_diagram(
        title="Kose Dekhi 18.4 Q8(ii): Right ΔABC (∠B=90°), AB=30, BD=24, AD=18 ⇒ BC=40",
        caption="Exact 30-40-50 triangle: ΔABD ∼ ΔBCD ⇒ AB/BC = AD/BD ⇒ 30/BC = 18/24 ⇒ BC = 40 cm.",
        polygons=[{"points": ["A", "B", "C"], "fill": "rgba(15, 92, 110, 0.08)"}],
        points=[
            pt("A", A[0], A[1], "A", -12, -10),
            pt("B", B[0], B[1], "B", -14, 12),
            pt("C", C[0], C[1], "C", 14, 12),
            pt("D", D[0], D[1], "D", 14, -10),
        ],
        segments=[
            seg("A", "B", "teal", thick=True, label="30 cm", labelOffset=[-26, 0]),
            seg("B", "C", "vermilion", thick=True, label="BC = 40 cm", labelOffset=[0, 18]),
            seg("A", "D", "primary", thick=True, label="18", labelOffset=[12, -10]),
            seg("D", "C", "primary", thick=True),
            seg("B", "D", "gold", thick=True, label="24", labelOffset=[-12, -10]),
        ],
        rightAngles=[
            {"vertex": "B", "p1": "A", "p2": "C", "size": 10},
            {"vertex": "D", "p1": "B", "p2": "C", "size": 9},
        ],
    )


def diag_18_4_q8iii():
    # Official p.260 fig 8(iii): ∠ABC=90°, BD ⊥ AC, BD=8, AD=4 ⇒ CD = 16 cm
    return _right_tri_alt_diag(
        "Kose Dekhi 18.4 Q8(iii): Right ΔABC (∠B=90°), BD=8, AD=4 ⇒ CD=16 cm",
        "By Theorem 48, BD² = AD · CD ⇒ 8² = 4 · CD ⇒ CD = 64/4 = 16 cm.",
        {"AD": "4 cm", "BD": "8 cm", "DC": "CD = 16 cm"},
    )


def diag_18_4_q8iv():
    # Trapezium ABCD (BC ∥ AD), AD=4, diagonals intersect at O with AO/OC = DO/OB = 1/2 ⇒ BC = 8 cm
    A, D = (156.0, 62.0), (284.0, 62.0)  # AD = 128
    B, C = (92.0, 232.0), (348.0, 232.0)  # BC = 256 = 2*AD
    O = line_intersect(A, C, B, D)
    return geo_diagram(
        title="Kose Dekhi 18.4 Q8(iv): Trapezium ABCD with AO/OC = DO/OB = 1/2",
        caption="BC ∥ AD ⇒ ΔAOD ∼ ΔCOB ⇒ AD/BC = AO/OC = 1/2 ⇒ 4/BC = 1/2 ⇒ BC = 8 cm.",
        polygons=[
            {"points": ["A", "O", "D"], "fill": "rgba(217, 79, 43, 0.12)"},
            {"points": ["B", "O", "C"], "fill": "rgba(15, 92, 110, 0.1)"},
        ],
        points=[
            pt("A", A[0], A[1], "A", -14, -8),
            pt("D", D[0], D[1], "D", 14, -8),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("O", O[0], O[1], "O", 0, -14, "dot"),
        ],
        segments=[
            seg("A", "D", "vermilion", thick=True, arrows=True, label="4 cm", labelOffset=[0, -14]),
            seg("B", "C", "teal", thick=True, arrows=True, label="BC = 8 cm", labelOffset=[0, 16]),
            seg("A", "B", "primary", thick=True),
            seg("D", "C", "primary", thick=True),
            seg("A", "C", "gold", thick=True),
            seg("B", "D", "indigo", thick=True),
        ],
    )


def diag_18_4_q8v():
    # ΔABC ∼ ΔDEF with ∠A = 47°, ∠E = 83° ⇒ ∠B = 83° ⇒ ∠C = 50°
    # Draw two cleanly scaled similar triangles (exact angles 47°, 83°, 50°!)
    B = (52.0, 224.0)
    C = (176.0, 224.0)  # a = 124
    # Law of sines: c = a * sin(50)/sin(47)
    a1 = 124.0
    c1 = a1 * math.sin(math.radians(50)) / math.sin(math.radians(47))
    A = (r2(B[0] + c1 * math.cos(math.radians(83))), r2(B[1] - c1 * math.sin(math.radians(83))))
    E = (232.0, 224.0)
    a2 = 152.0
    F = (r2(E[0] + a2), 224.0)
    c2 = a2 * math.sin(math.radians(50)) / math.sin(math.radians(47))
    D = (r2(E[0] + c2 * math.cos(math.radians(83))), r2(E[1] - c2 * math.sin(math.radians(83))))
    return geo_diagram(
        title="Kose Dekhi 18.4 Q8(v): Similar Triangles ΔABC ∼ ΔDEF (∠C = 50°)",
        caption="Exact 47°–83°–50° triangles: ∠B = ∠E = 83° ⇒ ∠C = 180° − (47° + 83°) = 50°.",
        polygons=[
            {"points": ["A", "B", "C"], "fill": "rgba(15, 92, 110, 0.1)"},
            {"points": ["D", "E", "F"], "fill": "rgba(217, 79, 43, 0.09)"},
        ],
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -14, 10),
            pt("C", C[0], C[1], "C", 14, 10),
            pt("D", D[0], D[1], "D", 0, -14),
            pt("E", E[0], E[1], "E", -14, 10),
            pt("F", F[0], F[1], "F", 14, 10),
        ],
        segments=[
            seg("A", "B", "teal", thick=True), seg("B", "C", "teal", thick=True), seg("C", "A", "teal", thick=True),
            seg("D", "E", "vermilion", thick=True), seg("E", "F", "vermilion", thick=True), seg("F", "D", "vermilion", thick=True),
        ],
        angleMarkers=[
            {"vertex": "A", "p1": "B", "p2": "C", "radius": 20, "label": "47°", "color": "teal"},
            {"vertex": "C", "p1": "A", "p2": "B", "radius": 20, "label": "50°", "color": "indigo"},
            {"vertex": "E", "p1": "F", "p2": "D", "radius": 22, "label": "83°", "color": "vermilion"},
        ],
    )
