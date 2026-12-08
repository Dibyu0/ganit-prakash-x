r"""
Exact Python-computed SVG geometry diagrams for Chapter 22 (Pythagoras Theorem):
Kose Dekhi 22 (Q1–Q16). All points verified inside viewBox [0, 0, 440, 300].
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from geo_helpers import (
    foot_of_perp,
    geo_diagram,
    lerp,
    line_intersect,
    pt,
    r2,
    seg,
)


def diag_22_q1():
    # 8-15-17 exact right triangle
    sc = 15.0
    B = (96.0, 232.0)
    C = (r2(96.0 + 15 * sc), 232.0)
    A = (96.0, r2(232.0 - 8 * sc))
    return geo_diagram(
        title="Kose Dekhi 22 Q1(i): Exact 8–15–17 Right-Angled Triangle",
        caption="8² + 15² = 64 + 225 = 289 = 17² ⇒ right-angled (Thm 50); whereas 6² + 9² = 117 ≠ 121 = 11².",
        polygons=[{"points": ["A", "B", "C"], "fill": "rgba(15, 92, 110, 0.1)"}],
        points=[
            pt("A", A[0], A[1], "A", -14, -8),
            pt("B", B[0], B[1], "B", -14, 12),
            pt("C", C[0], C[1], "C", 14, 12),
        ],
        segments=[
            seg("A", "B", "teal", thick=True, label="8 cm", labelOffset=[-24, 0]),
            seg("B", "C", "indigo", thick=True, label="15 cm", labelOffset=[0, 18]),
            seg("A", "C", "vermilion", thick=True, label="17 cm", labelOffset=[16, -12]),
        ],
        rightAngles=[{"vertex": "B", "p1": "A", "p2": "C", "size": 11}],
    )


def diag_22_q2():
    # Street ladder problem: 15m ladder reaches 9m window on left (base 12m) and 12m window on right (base 9m) -> street = 21m
    sc = 13.0
    B = (84.0, 234.0)
    D = (r2(84.0 + 21 * sc), 234.0)  # 357
    O = (r2(84.0 + 12 * sc), 234.0)  # 240
    A = (B[0], r2(234.0 - 9 * sc))   # 117
    C = (D[0], r2(234.0 - 12 * sc))  # 78
    return geo_diagram(
        title="Kose Dekhi 22 Q2: 15 m Ladder Reaching Windows Across a Street (Width = 21 m)",
        caption="OB = √(15² − 9²) = 12 m and OD = √(15² − 12²) = 9 m ⇒ Street width BD = 12 + 9 = 21 m.",
        polygons=[
            {"points": ["A", "B", "O"], "fill": "rgba(15, 92, 110, 0.1)"},
            {"points": ["C", "D", "O"], "fill": "rgba(217, 79, 43, 0.1)"},
        ],
        points=[
            pt("A", A[0], A[1], "A", -14, -6),
            pt("B", B[0], B[1], "B", -14, 12),
            pt("O", O[0], O[1], "O", 0, 16),
            pt("D", D[0], D[1], "D", 14, 12),
            pt("C", C[0], C[1], "C", 14, -6),
        ],
        segments=[
            seg("A", "B", "teal", thick=True, label="9 m", labelOffset=[-20, 0]),
            seg("C", "D", "indigo", thick=True, label="12 m", labelOffset=[22, 0]),
            seg("B", "O", "primary", thick=True, label="12 m", labelOffset=[0, 16]),
            seg("O", "D", "primary", thick=True, label="9 m", labelOffset=[0, 16]),
            seg("O", "A", "vermilion", thick=True, label="15 m", labelOffset=[12, -12]),
            seg("O", "C", "vermilion", thick=True, label="15 m", labelOffset=[-16, -10]),
        ],
        rightAngles=[
            {"vertex": "B", "p1": "A", "p2": "O", "size": 10},
            {"vertex": "D", "p1": "C", "p2": "O", "size": 10},
        ],
        annotations=[{"x": 220, "y": 274, "text": "Street Width BD = 12 + 9 = 21 m", "color": "vermilion"}],
    )


def diag_22_q3():
    # Rhombus side 10 cm, one diagonal 12 cm -> half=6, other half=8 -> other diagonal = 16 cm
    cx, cy = 220.0, 146.0
    hx, hy = 128.0, 96.0  # exact 8:6 ratio (hypotenuse = 160 = 10*16)
    A, C = (cx - hx, cy), (cx + hx, cy)
    B, D = (cx, cy + hy), (cx, cy - hy)
    return geo_diagram(
        title="Kose Dekhi 22 Q3: Rhombus with Side 10 cm & Diagonals 12 cm, 16 cm",
        caption="Diagonals bisect perpendicularly: OB = 6 cm, AB = 10 cm ⇒ OA = √(10² − 6²) = 8 cm ⇒ AC = 16 cm.",
        polygons=[{"points": ["A", "B", "C", "D"], "fill": "rgba(15, 92, 110, 0.08)"}],
        points=[
            pt("A", A[0], A[1], "A", -15, 4),
            pt("B", B[0], B[1], "B", 0, 16),
            pt("C", C[0], C[1], "C", 15, 4),
            pt("D", D[0], D[1], "D", 0, -14),
            pt("O", cx, cy, "O", -14, -10, "dot"),
        ],
        segments=[
            seg("A", "B", "primary", thick=True, label="10 cm", labelOffset=[-22, 14]),
            seg("B", "C", "primary", thick=True),
            seg("C", "D", "primary", thick=True),
            seg("D", "A", "primary", thick=True),
            seg("A", "C", "vermilion", thick=True, dashed=True, label="8 cm", labelOffset=[-64, -10]),
            seg("B", "D", "teal", thick=True, dashed=True, label="6 cm", labelOffset=[22, 48]),
        ],
        rightAngles=[{"vertex": "O", "p1": "A", "p2": "D", "size": 10}],
    )


def diag_22_q4():
    # Right ΔPQR (∠Q=90°), point S on QR ⇒ PS² + QR² = PR² + QS²
    Q = (86.0, 232.0)
    P = (86.0, 56.0)
    R = (358.0, 232.0)
    S = lerp(Q, R, 0.48)
    return geo_diagram(
        title="Kose Dekhi 22 Q4: Right ΔPQR (∠Q = 90°) with Point S on QR",
        caption="PS² = PQ² + QS² and PR² = PQ² + QR² ⇒ PS² + QR² = PR² + QS².",
        polygons=[{"points": ["P", "Q", "S"], "fill": "rgba(217, 79, 43, 0.09)"}],
        points=[
            pt("P", P[0], P[1], "P", -14, -8),
            pt("Q", Q[0], Q[1], "Q", -14, 12),
            pt("R", R[0], R[1], "R", 14, 12),
            pt("S", S[0], S[1], "S", 0, 16),
        ],
        segments=[
            seg("P", "Q", "teal", thick=True),
            seg("Q", "R", "primary", thick=True),
            seg("P", "R", "indigo", thick=True),
            seg("P", "S", "vermilion", thick=True),
        ],
        rightAngles=[{"vertex": "Q", "p1": "P", "p2": "R", "size": 11}],
        annotations=[{"x": 220, "y": 274, "text": "PS² + QR² = PR² + QS²", "color": "vermilion"}],
    )


def diag_22_q5():
    # Rhombus ABCD with perpendicular bisecting diagonals ⇒ AB²+BC²+CD²+DA² = AC²+BD²
    cx, cy = 220.0, 144.0
    hx, hy = 132.0, 88.0
    A, C = (cx - hx, cy), (cx + hx, cy)
    B, D = (cx, cy + hy), (cx, cy - hy)
    return geo_diagram(
        title="Kose Dekhi 22 Q5: Rhombus Side–Diagonal Square Identity",
        caption="4AB² = 4(OA² + OB²) = (2OA)² + (2OB)² = AC² + BD² ⇒ AB² + BC² + CD² + DA² = AC² + BD².",
        polygons=[{"points": ["A", "B", "C", "D"], "fill": "rgba(15, 92, 110, 0.08)"}],
        points=[
            pt("A", A[0], A[1], "A", -15, 4),
            pt("B", B[0], B[1], "B", 0, 16),
            pt("C", C[0], C[1], "C", 15, 4),
            pt("D", D[0], D[1], "D", 0, -14),
            pt("O", cx, cy, "O", -14, -10, "dot"),
        ],
        segments=[
            seg("A", "B", "vermilion", thick=True, ticks=1),
            seg("B", "C", "vermilion", thick=True, ticks=1),
            seg("C", "D", "vermilion", thick=True, ticks=1),
            seg("D", "A", "vermilion", thick=True, ticks=1),
            seg("A", "C", "teal", dashed=True, thick=True),
            seg("B", "D", "indigo", dashed=True, thick=True),
        ],
        rightAngles=[{"vertex": "O", "p1": "A", "p2": "D", "size": 10}],
        annotations=[{"x": 220, "y": 274, "text": "AB² + BC² + CD² + DA² = AC² + BD²", "color": "vermilion"}],
    )


def diag_22_q6():
    # Equilateral ΔABC with altitude AD ⊥ BC ⇒ AB² + BC² + CA² = 4AD²
    s = 216.0
    h = s * math.sqrt(3) / 2
    B = (220.0 - s / 2, 234.0)
    C = (220.0 + s / 2, 234.0)
    A = (220.0, r2(234.0 - h))
    D = (220.0, 234.0)
    return geo_diagram(
        title="Kose Dekhi 22 Q6: Equilateral ΔABC with Altitude AD ⊥ BC",
        caption="BD = ½BC = ½AB ⇒ AD² = AB² − ¼AB² = ¾AB² ⇒ 4AD² = 3AB² = AB² + BC² + CA².",
        polygons=[{"points": ["A", "B", "D"], "fill": "rgba(15, 92, 110, 0.1)"}],
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("D", D[0], D[1], "D", 0, 16),
        ],
        segments=[
            seg("A", "B", "primary", thick=True, ticks=1),
            seg("A", "C", "primary", thick=True, ticks=1),
            seg("B", "D", "teal", thick=True),
            seg("D", "C", "teal", thick=True),
            seg("A", "D", "vermilion", thick=True, dashed=True),
        ],
        rightAngles=[{"vertex": "D", "p1": "A", "p2": "C", "size": 10}],
        annotations=[{"x": 220, "y": 276, "text": "AB² + BC² + CA² = 3AB² = 4AD²", "color": "vermilion"}],
    )


def diag_22_q7():
    # Right ΔABC (∠A=90°), P on AB, Q on AC ⇒ BQ² + PC² = BC² + PQ²
    A = (88.0, 232.0)
    B = (88.0, 48.0)
    C = (356.0, 232.0)
    P = lerp(A, B, 0.52)
    Q = lerp(A, C, 0.56)
    return geo_diagram(
        title="Kose Dekhi 22 Q7: Right ΔABC (∠A = 90°) with Points P on AB & Q on AC",
        caption="BQ² + PC² = (AB² + AQ²) + (AP² + AC²) = (AB² + AC²) + (AP² + AQ²) = BC² + PQ².",
        polygons=[{"points": ["A", "P", "Q"], "fill": "rgba(217, 79, 43, 0.1)"}],
        points=[
            pt("A", A[0], A[1], "A", -14, 12),
            pt("B", B[0], B[1], "B", -14, -8),
            pt("C", C[0], C[1], "C", 14, 12),
            pt("P", P[0], P[1], "P", -16, 0),
            pt("Q", Q[0], Q[1], "Q", 0, 16),
        ],
        segments=[
            seg("A", "B", "primary", thick=True),
            seg("A", "C", "primary", thick=True),
            seg("B", "C", "teal", thick=True),
            seg("P", "Q", "teal", thick=True),
            seg("B", "Q", "vermilion", thick=True),
            seg("P", "C", "vermilion", thick=True),
        ],
        rightAngles=[{"vertex": "A", "p1": "B", "p2": "C", "size": 11}],
        annotations=[{"x": 220, "y": 274, "text": "BQ² + PC² = BC² + PQ²", "color": "vermilion"}],
    )


def diag_22_q8():
    # Quadrilateral ABCD with perpendicular diagonals intersecting at O ⇒ AB² + CD² = BC² + DA²
    O = (204.0, 146.0)
    A = (74.0, 146.0)
    C = (368.0, 146.0)
    B = (204.0, 240.0)
    D = (204.0, 44.0)
    return geo_diagram(
        title="Kose Dekhi 22 Q8: Quadrilateral with Perpendicular Diagonals AC ⊥ BD",
        caption="AB² + CD² = OA² + OB² + OC² + OD² = BC² + DA².",
        polygons=[{"points": ["A", "B", "C", "D"], "fill": "rgba(15, 92, 110, 0.07)"}],
        points=[
            pt("A", A[0], A[1], "A", -15, 4),
            pt("B", B[0], B[1], "B", 0, 16),
            pt("C", C[0], C[1], "C", 15, 4),
            pt("D", D[0], D[1], "D", 0, -14),
            pt("O", O[0], O[1], "O", -14, -10, "dot"),
        ],
        segments=[
            seg("A", "B", "vermilion", thick=True),
            seg("C", "D", "vermilion", thick=True),
            seg("B", "C", "teal", thick=True),
            seg("D", "A", "teal", thick=True),
            seg("A", "C", "gold", dashed=True, thick=True),
            seg("B", "D", "gold", dashed=True, thick=True),
        ],
        rightAngles=[{"vertex": "O", "p1": "A", "p2": "D", "size": 10}],
        annotations=[{"x": 220, "y": 276, "text": "AB² + CD² = BC² + DA²", "color": "vermilion"}],
    )


def diag_22_q9():
    # ΔABC with altitude AD ⊥ BC and AB > AC ⇒ AB² − AC² = BD² − CD²
    B, C = (68.0, 234.0), (368.0, 234.0)
    D = (264.0, 234.0)
    A = (264.0, 56.0)
    return geo_diagram(
        title="Kose Dekhi 22 Q9: Altitude AD in ΔABC (AB > AC) ⇒ AB² − AC² = BD² − CD²",
        caption="Subtract AC² = AD² + CD² from AB² = AD² + BD² to cancel AD²: AB² − AC² = BD² − CD².",
        polygons=[
            {"points": ["A", "B", "D"], "fill": "rgba(15, 92, 110, 0.08)"},
            {"points": ["A", "D", "C"], "fill": "rgba(217, 79, 43, 0.1)"},
        ],
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("D", D[0], D[1], "D", 0, 16),
        ],
        segments=[
            seg("A", "B", "teal", thick=True),
            seg("A", "C", "vermilion", thick=True),
            seg("B", "D", "teal", thick=True),
            seg("D", "C", "vermilion", thick=True),
            seg("A", "D", "gold", thick=True, dashed=True),
        ],
        rightAngles=[{"vertex": "D", "p1": "A", "p2": "C", "size": 10}],
        annotations=[{"x": 220, "y": 276, "text": "AB² − AC² = BD² − CD²", "color": "vermilion"}],
    )


def diag_22_q10():
    # ΔABC (AC > AB), altitudes BE ⊥ AC and CF ⊥ AB meet at orthocentre P; AD ⊥ BC through P ⇒ AC² + BP² = AB² + CP²
    B, C = (74.0, 234.0), (370.0, 234.0)
    A = (170.0, 48.0)  # AC > AB!
    D = (A[0], B[1])
    E = foot_of_perp(B, A, C)
    F = foot_of_perp(C, A, B)
    P = line_intersect(B, E, C, F)
    return geo_diagram(
        title="Kose Dekhi 22 Q10: Altitudes BE, CF Meeting at Orthocentre P",
        caption="Third altitude AD ⊥ BC passes through P ⇒ AC² − AB² = CD² − BD² = CP² − BP² ⇒ AC² + BP² = AB² + CP².",
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("D", D[0], D[1], "D", 0, 16, "dot"),
            pt("E", E[0], E[1], "E", 14, -6, "dot"),
            pt("F", F[0], F[1], "F", -16, -4, "dot"),
            pt("P", P[0], P[1], "P", 13, 10, "dot"),
        ],
        segments=[
            seg("A", "B", "teal", thick=True),
            seg("A", "C", "vermilion", thick=True),
            seg("B", "C", "primary", thick=True),
            seg("B", "E", "indigo"),
            seg("C", "F", "indigo"),
            seg("A", "D", "gold", dashed=True, thick=True),
            seg("B", "P", "vermilion", thick=True),
            seg("C", "P", "teal", thick=True),
        ],
        rightAngles=[
            {"vertex": "E", "p1": "B", "p2": "C", "size": 8},
            {"vertex": "F", "p1": "C", "p2": "B", "size": 8},
            {"vertex": "D", "p1": "A", "p2": "C", "size": 9},
        ],
        annotations=[{"x": 220, "y": 276, "text": "AC² + BP² = AB² + CP²", "color": "vermilion"}],
    )


def diag_22_q11():
    # Right isosceles ΔABC (∠C = 90°, AC = BC), point D on hypotenuse AB, CE ⊥ AB ⇒ AD² + DB² = 2CD²
    A, B = (72.0, 232.0), (368.0, 232.0)  # AB = 296, midpoint E=(220, 232), height CE=148
    E = (220.0, 232.0)
    C = (220.0, 84.0)
    D = (284.0, 232.0)
    return geo_diagram(
        title="Kose Dekhi 22 Q11: Right Isosceles ΔABC (∠C = 90°), Point D on AB",
        caption="Draw CE ⊥ AB: AE = BE = CE ⇒ AD² + DB² = (CE + ED)² + (CE − ED)² = 2(CE² + ED²) = 2CD².",
        polygons=[{"points": ["C", "E", "D"], "fill": "rgba(217, 79, 43, 0.12)"}],
        points=[
            pt("C", C[0], C[1], "C", 0, -14),
            pt("A", A[0], A[1], "A", -15, 10),
            pt("B", B[0], B[1], "B", 15, 10),
            pt("E", E[0], E[1], "E", 0, 16),
            pt("D", D[0], D[1], "D", 0, 16),
        ],
        segments=[
            seg("C", "A", "primary", thick=True, ticks=1),
            seg("C", "B", "primary", thick=True, ticks=1),
            seg("A", "B", "teal", thick=True),
            seg("C", "E", "gold", dashed=True, thick=True),
            seg("C", "D", "vermilion", thick=True),
        ],
        rightAngles=[
            {"vertex": "C", "p1": "A", "p2": "B", "size": 10},
            {"vertex": "E", "p1": "C", "p2": "D", "size": 9},
        ],
        annotations=[{"x": 220, "y": 276, "text": "AD² + DB² = 2(CE² + ED²) = 2CD²", "color": "vermilion"}],
    )


def diag_22_q12():
    # Right ΔABC (∠A = 90°), median CD to AB ⇒ BC² = CD² + 3AD²
    A = (88.0, 232.0)
    B = (88.0, 52.0)
    C = (356.0, 232.0)
    D = lerp(A, B, 0.5)
    return geo_diagram(
        title="Kose Dekhi 22 Q12: Right ΔABC (∠A = 90°) with Median CD",
        caption="AB = 2AD ⇒ BC² = 4AD² + AC² = 3AD² + (AD² + AC²) = CD² + 3AD².",
        polygons=[{"points": ["A", "D", "C"], "fill": "rgba(217, 79, 43, 0.1)"}],
        points=[
            pt("A", A[0], A[1], "A", -14, 12),
            pt("B", B[0], B[1], "B", -14, -8),
            pt("C", C[0], C[1], "C", 14, 12),
            pt("D", D[0], D[1], "D", -16, 0),
        ],
        segments=[
            seg("A", "D", "teal", thick=True, ticks=1),
            seg("D", "B", "teal", thick=True, ticks=1),
            seg("A", "C", "primary", thick=True),
            seg("B", "C", "indigo", thick=True),
            seg("C", "D", "vermilion", thick=True),
        ],
        rightAngles=[{"vertex": "A", "p1": "B", "p2": "C", "size": 11}],
        annotations=[{"x": 220, "y": 274, "text": "BC² = CD² + 3AD²", "color": "vermilion"}],
    )


def diag_22_q13():
    # Interior point O in ΔABC, perpendiculars OX ⊥ BC, OY ⊥ CA, OZ ⊥ AB ⇒ AZ²+BX²+CY² = AY²+CX²+BZ²
    A, B, C = (210.0, 38.0), (68.0, 240.0), (372.0, 240.0)
    O = (224.0, 166.0)
    X = foot_of_perp(O, B, C)
    Y = foot_of_perp(O, C, A)
    Z = foot_of_perp(O, A, B)
    return geo_diagram(
        title="Kose Dekhi 22 Q13: Perpendiculars OX, OY, OZ from Interior Point O",
        caption="AZ² + BX² + CY² = (OA² + OB² + OC²) − (OX² + OY² + OZ²) = AY² + CX² + BZ².",
        points=[
            pt("A", A[0], A[1], "A", 0, -14),
            pt("B", B[0], B[1], "B", -15, 10),
            pt("C", C[0], C[1], "C", 15, 10),
            pt("O", O[0], O[1], "O", -14, -8, "center"),
            pt("X", X[0], X[1], "X", 0, 16, "dot"),
            pt("Y", Y[0], Y[1], "Y", 15, -4, "dot"),
            pt("Z", Z[0], Z[1], "Z", -16, -4, "dot"),
        ],
        segments=[
            seg("A", "B", "primary", thick=True),
            seg("B", "C", "primary", thick=True),
            seg("C", "A", "primary", thick=True),
            seg("O", "X", "vermilion", thick=True),
            seg("O", "Y", "vermilion", thick=True),
            seg("O", "Z", "vermilion", thick=True),
            seg("O", "A", "gold", dashed=True),
            seg("O", "B", "gold", dashed=True),
            seg("O", "C", "gold", dashed=True),
        ],
        rightAngles=[
            {"vertex": "X", "p1": "O", "p2": "C", "size": 9},
            {"vertex": "Y", "p1": "O", "p2": "A", "size": 9},
            {"vertex": "Z", "p1": "O", "p2": "A", "size": 9},
        ],
        annotations=[{"x": 220, "y": 278, "text": "AZ² + BX² + CY² = AY² + CX² + BZ²", "color": "vermilion"}],
    )


def diag_22_q14():
    # Right ΔRST (∠S = 90°), midpoints X of RS and Y of ST ⇒ RY² + XT² = 5XY²
    S = (88.0, 232.0)
    R = (88.0, 52.0)
    T = (356.0, 232.0)
    X = lerp(R, S, 0.5)
    Y = lerp(S, T, 0.5)
    return geo_diagram(
        title="Kose Dekhi 22 Q14: Right ΔRST (∠S = 90°) with Midpoints X, Y",
        caption="RY² + XT² = (4XS² + SY²) + (XS² + 4SY²) = 5(XS² + SY²) = 5XY².",
        polygons=[{"points": ["S", "X", "Y"], "fill": "rgba(217, 79, 43, 0.12)"}],
        points=[
            pt("S", S[0], S[1], "S", -14, 12),
            pt("R", R[0], R[1], "R", -14, -8),
            pt("T", T[0], T[1], "T", 14, 12),
            pt("X", X[0], X[1], "X", -16, 0),
            pt("Y", Y[0], Y[1], "Y", 0, 16),
        ],
        segments=[
            seg("R", "X", "primary", thick=True, ticks=1),
            seg("X", "S", "primary", thick=True, ticks=1),
            seg("S", "Y", "primary", thick=True, ticks=2),
            seg("Y", "T", "primary", thick=True, ticks=2),
            seg("R", "T", "teal", dashed=True),
            seg("R", "Y", "indigo", thick=True),
            seg("X", "T", "indigo", thick=True),
            seg("X", "Y", "vermilion", thick=True),
        ],
        rightAngles=[{"vertex": "S", "p1": "R", "p2": "T", "size": 11}],
        annotations=[{"x": 220, "y": 274, "text": "RY² + XT² = 5XY²", "color": "vermilion"}],
    )


def diag_22_q16i():
    # ΔABC with sides (2a-1), 2√(2a), (2a+1) ⇒ ∠BAC = 90° (exact drawing for a = 2: 3, 4, 5!)
    A = (104.0, 228.0)
    B = (104.0, 84.0)   # 3*48 = 144
    C = (296.0, 228.0)  # 4*48 = 192
    return geo_diagram(
        title="Kose Dekhi 22 Q16(i): Algebraic Pythagorean Triple (2a−1, 2√2a, 2a+1)",
        caption="(2a − 1)² + (2√2a)² = 4a² + 4a + 1 = (2a + 1)² ⇒ by Theorem 50, ∠BAC = 90°.",
        polygons=[{"points": ["A", "B", "C"], "fill": "rgba(15, 92, 110, 0.1)"}],
        points=[
            pt("A", A[0], A[1], "A", -14, 12),
            pt("B", B[0], B[1], "B", -14, -8),
            pt("C", C[0], C[1], "C", 14, 12),
        ],
        segments=[
            seg("A", "B", "teal", thick=True, label="2a − 1", labelOffset=[-30, 0]),
            seg("A", "C", "indigo", thick=True, label="2√(2a)", labelOffset=[0, 18]),
            seg("B", "C", "vermilion", thick=True, label="2a + 1", labelOffset=[22, -12]),
        ],
        rightAngles=[{"vertex": "A", "p1": "B", "p2": "C", "size": 11}],
    )


def diag_22_q16ii():
    # Official p.290 fig 16(ii): Right ΔPQR (∠QPR=90°), interior O with ∠POR=90°, OP=6, OR=8 ⇒ PR=10; PQ=24 ⇒ QR=26
    # Draw cleanly scaled (exact 10-24-26 triangle rotated like textbook with P at top!)
    # PR = 10, PQ = 24, QR = 26: scale = 11.5 -> QR = 299
    sc = 11.2
    R = (76.0, 232.0)
    Q = (r2(76.0 + 26 * sc), 232.0)  # 367.2
    # Foot of P on RQ: xP = PR²/QR = 100/26 = 3.846; yP = 10*24/26 = 9.231
    xP = 100.0 / 26.0
    yP = 240.0 / 26.0
    P = (r2(R[0] + xP * sc), r2(R[1] - yP * sc))
    # O inside ΔPQR on semicircle of diameter PR with OP = 6, OR = 8!
    # Vector R->P is (xP, -yP) length 10; unit u = (xP/10, -yP/10); inward normal n (toward Q) is (yP/10, xP/10)
    ux, uy = xP / 10.0, -yP / 10.0
    nx, ny = yP / 10.0, xP / 10.0
    # Foot of O on RP is at distance OR²/PR = 64/10 = 6.4 from R, altitude = 6*8/10 = 4.8 inward!
    O = (r2(R[0] + (6.4 * ux + 4.8 * nx) * sc), r2(R[1] + (6.4 * uy + 4.8 * ny) * sc))
    return geo_diagram(
        title="Kose Dekhi 22 Q16(ii): Nested Right Triangles (6–8–10 & 10–24–26)",
        caption="Right ΔPOR gives PR = √(6² + 8²) = 10 cm; right ΔQPR (PQ = 24 cm) gives QR = √(10² + 24²) = 26 cm.",
        polygons=[
            {"points": ["P", "O", "R"], "fill": "rgba(217, 79, 43, 0.14)"},
            {"points": ["P", "Q", "R"], "fill": "rgba(15, 92, 110, 0.06)"},
        ],
        points=[
            pt("P", P[0], P[1], "P", 0, -14),
            pt("R", R[0], R[1], "R", -15, 10),
            pt("Q", Q[0], Q[1], "Q", 15, 10),
            pt("O", O[0], O[1], "O", 12, 6, "dot"),
        ],
        segments=[
            seg("P", "R", "teal", thick=True, label="10", labelOffset=[-16, -6]),
            seg("P", "Q", "indigo", thick=True, label="24 cm", labelOffset=[18, -12]),
            seg("R", "Q", "vermilion", thick=True, label="QR = 26 cm", labelOffset=[0, 18]),
            seg("O", "P", "gold", thick=True, label="6", labelOffset=[12, -2]),
            seg("O", "R", "gold", thick=True, label="8", labelOffset=[0, 14]),
            seg("O", "Q", "primary", dashed=True),
        ],
        rightAngles=[
            {"vertex": "P", "p1": "R", "p2": "Q", "size": 10},
            {"vertex": "O", "p1": "P", "p2": "R", "size": 9},
        ],
    )


def diag_22_q16iii():
    # Rectangle ABCD, interior point O with OA=5, OB=6, OD=8 ⇒ OC = √(36+64-25) = 5√3 cm
    A, B = (82.0, 226.0), (358.0, 226.0)
    D, C = (82.0, 62.0), (358.0, 62.0)
    O = (176.0, 166.0)
    return geo_diagram(
        title="Kose Dekhi 22 Q16(iii): Interior Point O in Rectangle ABCD (OC = 5√3 cm)",
        caption="OA² + OC² = OB² + OD² ⇒ 5² + OC² = 6² + 8² = 100 ⇒ OC² = 75 ⇒ OC = 5√3 cm.",
        polygons=[{"points": ["A", "B", "C", "D"], "fill": "rgba(15, 92, 110, 0.06)"}],
        points=[
            pt("A", A[0], A[1], "A", -14, 12),
            pt("B", B[0], B[1], "B", 14, 12),
            pt("C", C[0], C[1], "C", 14, -8),
            pt("D", D[0], D[1], "D", -14, -8),
            pt("O", O[0], O[1], "O", -2, 18, "center"),
        ],
        segments=[
            seg("A", "B", "primary", thick=True),
            seg("B", "C", "primary", thick=True),
            seg("C", "D", "primary", thick=True),
            seg("D", "A", "primary", thick=True),
            seg("O", "A", "teal", thick=True, label="5", labelOffset=[-12, -8]),
            seg("O", "B", "indigo", thick=True, label="6", labelOffset=[0, 14]),
            seg("O", "D", "indigo", thick=True, label="8", labelOffset=[14, -4]),
            seg("O", "C", "vermilion", thick=True, label="5√3", labelOffset=[-4, -14]),
        ],
        rightAngles=[{"vertex": "A", "p1": "D", "p2": "B", "size": 10}],
        annotations=[{"x": 220, "y": 272, "text": "OA² + OC² = OB² + OD²  ⇒  OC = 5√3 cm", "color": "vermilion"}],
    )


def diag_22_q16iv():
    # ΔABC, AD ⊥ BC, BD = 8, DC = 2, AD = 4 ⇒ AB²=80, AC²=20, BC²=100 ⇒ ∠BAC = 90°
    sc = 28.0
    B = (80.0, 232.0)
    C = (r2(80.0 + 10 * sc), 232.0)  # 360
    D = (r2(80.0 + 8 * sc), 232.0)   # 304
    A = (D[0], r2(232.0 - 4 * sc))   # 120
    return geo_diagram(
        title="Kose Dekhi 22 Q16(iv): Converse of Pythagoras Proves ∠BAC = 90°",
        caption="AB² = 4² + 8² = 80, AC² = 4² + 2² = 20, BC² = 10² = 100 ⇒ AB² + AC² = BC² ⇒ ∠BAC = 90°.",
        polygons=[{"points": ["A", "B", "C"], "fill": "rgba(15, 92, 110, 0.08)"}],
        points=[
            pt("A", A[0], A[1], "A", 4, -14),
            pt("B", B[0], B[1], "B", -14, 10),
            pt("C", C[0], C[1], "C", 14, 10),
            pt("D", D[0], D[1], "D", 0, 16),
        ],
        segments=[
            seg("A", "B", "teal", thick=True, label="√80", labelOffset=[-16, -12]),
            seg("A", "C", "indigo", thick=True, label="√20", labelOffset=[18, -6]),
            seg("B", "D", "primary", thick=True, label="8 cm", labelOffset=[0, 16]),
            seg("D", "C", "primary", thick=True, label="2 cm", labelOffset=[0, 16]),
            seg("A", "D", "vermilion", thick=True, label="4 cm", labelOffset=[-20, 0]),
        ],
        rightAngles=[
            {"vertex": "D", "p1": "A", "p2": "C", "size": 9},
            {"vertex": "A", "p1": "B", "p2": "C", "size": 10},
        ],
    )


def diag_22_q16v():
    # Right ΔABC (∠B = 90°), AB = 3, BC = 4 ⇒ AC = 5; BD ⊥ AC ⇒ BD = 2.4 cm
    sc = 46.0
    B = (108.0, 232.0)
    A = (108.0, r2(232.0 - 3 * sc))  # 94
    C = (r2(108.0 + 4 * sc), 232.0)  # 292
    D = foot_of_perp(B, A, C)
    return geo_diagram(
        title="Kose Dekhi 22 Q16(v): Altitude BD to Hypotenuse of 3–4–5 Triangle (2.4 cm)",
        caption="AC = √(3² + 4²) = 5 cm; Area = ½(3)(4) = ½(5)(BD) ⇒ BD = 12/5 = 2.4 cm.",
        polygons=[{"points": ["A", "B", "C"], "fill": "rgba(15, 92, 110, 0.09)"}],
        points=[
            pt("A", A[0], A[1], "A", -14, -8),
            pt("B", B[0], B[1], "B", -14, 12),
            pt("C", C[0], C[1], "C", 14, 12),
            pt("D", D[0], D[1], "D", 14, -10),
        ],
        segments=[
            seg("A", "B", "teal", thick=True, label="3 cm", labelOffset=[-22, 0]),
            seg("B", "C", "indigo", thick=True, label="4 cm", labelOffset=[0, 18]),
            seg("A", "C", "primary", thick=True, label="5 cm", labelOffset=[18, -12]),
            seg("B", "D", "vermilion", thick=True, label="2.4 cm", labelOffset=[14, 12]),
        ],
        rightAngles=[
            {"vertex": "B", "p1": "A", "p2": "C", "size": 10},
            {"vertex": "D", "p1": "B", "p2": "C", "size": 9},
        ],
    )
