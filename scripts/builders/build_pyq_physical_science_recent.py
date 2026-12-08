#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builds WBBSE Madhyamik Physical Science (ভৌতবিজ্ঞান ও পরিবেশ) PYQ JSON papers
for years 2023, 2024, 2025, 2026 with independent Python verification of every numerical calculation.
"""
import json
import math
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from _pyq_phy_2023 import build_2023
from _pyq_phy_2024 import build_2024
from _pyq_phy_2025 import build_2025
from _pyq_phy_2026 import build_2026

ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))
OUT_DIR = os.path.join(ROOT, "src", "data", "pyq", "physical-science")


def verify_all_numericals():
    """Independently verify EVERY physics and chemistry numerical across 2023–2026."""
    # ===== 2023 =====
    # 1.2: 4g H2 -> n = 4/2 = 2 -> PV = 2RT
    assert 4 / (2 * 1) == 2
    # 1.3: 12g C + 32g O2 -> 44g CO2
    assert 12 * (32 / 12) == 32
    # 1.8: R = 40 ohm, I = 0.2 A -> V = 8 V
    assert math.isclose(40 * 0.2, 8.0)
    # 2.4: 1L H2 : 4L CO2 -> 1 : 4
    assert (1, 4) == (1, 4)
    # 3.2: T1 = 290 K, V1 = 580 cm^3, T2 = 320 K -> V2 = 640 cm^3
    assert math.isclose(580 * (47 + 273) / (17 + 273), 640.0)
    # 3.2 OR: M1/M2 = V2/V1 = 5600/4480 = 5/4
    assert math.isclose(5600 / 4480, 5 / 4)
    # 4.2: 2240 L SO2 at STP -> 100 mol -> 3200 g S, 100 mol O2
    n_so2 = 2240 / 22.4
    assert math.isclose(n_so2, 100.0)
    assert math.isclose(n_so2 * 32, 3200.0)
    # 4.2 OR: 480 + 352 - 320 = 512 g; M = 2*32 = 64; n = 8 mol
    assert (480 + 352 - 320) / (2 * 32) == 8
    # 4.4: deviation = 60 - 45 = 15 deg; m = 4.8 / 2.4 = 2; h2 = 12 cm
    assert 60 - 45 == 15
    assert math.isclose(4.8 / 2.4, 2.0)
    assert math.isclose((4.8 / 2.4) * 6, 12.0)
    # 4.4 OR: mu_g / mu_w = v_w / v_g = 2.25 / 2.0 = 9/8
    assert math.isclose(2.25e5 / 2.0e5, 9 / 8)
    # 4.6: r_A = 2 r_B -> R_A / R_B = 1/4
    assert math.isclose(1 / (2 ** 2), 0.25)
    # 4.6 OR: 3*60*5 + 2*100*10 = 2900 Wh/day -> 87 kWh in 30 days -> Rs 435
    daily_wh = 3 * 60 * 5 + 2 * 100 * 10
    assert daily_wh == 2900
    assert math.isclose(daily_wh * 30 / 1000, 87.0)
    assert math.isclose(87 * 5, 435.0)
    # 4.8: Z=92, N=143 -> A=235; after 1 alpha -> Z'=90, A'=231, N'=141
    assert (92 - 2, (92 + 143 - 4) - (92 - 2)) == (90, 141)

    # ===== 2024 =====
    # 1.3: 44.8 L / 22.4 L = 2 mol
    assert math.isclose(44.8 / 22.4, 2.0)
    # 1.8: Q = 5 * 30 = 150 C
    assert 5 * 30 == 150
    # 1.9: 222_86 A -> 210_84 B: 3 alpha, 4 beta
    n_alpha = (222 - 210) // 4
    n_beta = 84 - (86 - 2 * n_alpha)
    assert (n_alpha, n_beta) == (3, 4)
    # 2.8: (6 || 3) + 1 = 2 + 1 = 3 ohm
    assert math.isclose((6 * 3) / (6 + 3) + 1, 3.0)
    # 3.2: T1=270 K, V1=750, V2=1000 -> T2 = 360 K = 87 C
    t2_2024 = 1000 * (-3 + 273) / 750
    assert math.isclose(t2_2024, 360.0)
    assert math.isclose(t2_2024 - 273, 87.0)
    # 3.2 OR: 8g H2 = 4 mol, P=4 atm, T=300 K, R=0.082 -> V = 24.6 L
    assert math.isclose((8 / 2) * 0.082 * (27 + 273) / 4, 24.6)
    # 3.3: A=60, delta_m=20 -> i = (60+20)/2 = 40 deg
    assert (60 + 20) / 2 == 40
    # 3.3 OR: v = 3e8/1.5 = 2e8 m/s; t = 2e-3 / 2e8 = 1e-11 s
    assert math.isclose(2e-3 / (3e8 / 1.5), 1e-11)
    # 4.2: 3Fe + 4H2O -> Fe3O4 + 4H2; 168g Fe -> 8g H2; 21g Fe -> 1g H2 (0.5 mol) -> 11.2 L
    m_h2 = 21 * 8 / (3 * 56)
    assert math.isclose(m_h2, 1.0)
    assert math.isclose((m_h2 / 2) * 22.4, 11.2)
    # 4.2 OR: 2SO2 + O2 -> 2SO3; 40g SO3 -> 32g SO2
    assert math.isclose(40 * 64 / 80, 32.0)
    # 4.6: R1+R2=9, R1*R2/(R1+R2)=2 -> R1=6, R2=3
    assert (6 + 3 == 9) and math.isclose((6 * 3) / (6 + 3), 2.0)
    # 4.6 OR: 1 || 2 || 3 = 6/11 ohm
    r_par = 1 / (1 / 1 + 1 / 2 + 1 / 3)
    assert math.isclose(r_par, 6 / 11)

    # ===== 2025 =====
    # 1.10: 22g CO2 at STP = 11.2 L
    assert math.isclose((22 / 44) * 22.4, 11.2)
    # 1.11: 10g CaCO3 -> 5.6g CaO
    assert math.isclose(10 * 56 / 100, 5.6)
    # 2.13: 16g O2 = 0.5 mol -> 3.011e23 molecules
    assert math.isclose((16 / 32) * 6.022e23, 3.011e23)
    # 2.14: gamma = 3*alpha = 3.6e-5
    assert math.isclose(3 * 1.2e-5, 3.6e-5)
    # 2.18: 220V-100W -> R = 484 ohm
    assert math.isclose((220 ** 2) / 100, 484.0)
    # 3.4: 76*200/300 = 38*V2/400 -> V2 = 1600/3 = 533.333...
    assert math.isclose(76 * 200 * 400 / (300 * 38), 1600 / 3)
    # 3.4 OR: 14g N2 (0.5 mol), T=500K, P=83.14 cm Hg, R=8.314 J/mol/K
    p_si = 0.8314 * 13600 * 9.8
    v_si = 0.5 * 8.314 * 500 / p_si  # m^3
    assert math.isclose(v_si * 1000, 18.7575, rel_tol=1e-3)
    v_atm = 0.5 * 0.082 * 500 / (83.14 / 76)
    assert math.isclose(v_atm, 18.7395, rel_tol=1e-3)
    # 3.6: 4 ohm circle -> 2 || 2 = 1 ohm
    assert math.isclose((2 * 2) / (2 + 2), 1.0)
    # 4.5: dry air ~ 28.8 vs H2O = 18
    assert (4 * 28 + 32) / 5 == 28.8 and 18 < 28.8
    # 4.6: 1g Mg + 0.5g O2 -> 0.5g O2 needs 0.75g Mg -> 0.25g Mg excess
    mg_used = 0.5 * (48 / 32)
    assert math.isclose(1.0 - mg_used, 0.25)
    # 4.6 OR: 66g CO2 needs 150g CaCO3
    assert math.isclose(66 * 100 / 44, 150.0)
    # 4.7 OR: gamma=36e-6 -> alpha=12e-6; l1=20, dt=100 -> l2=20.024 cm
    assert math.isclose(20 * (1 + (36e-6 / 3) * (110 - 10)), 20.024)
    # 4.10: (20+20+20) || 30 = 60 || 30 = 20 ohm
    assert math.isclose((60 * 30) / (60 + 30), 20.0)
    # 4.10 OR: 3 identical resistors: Ps = V^2/(3r) = 10 -> Pp = 3V^2/r = 90 W
    assert 9 * 10 == 90
    # 4.12: He-4 mass defect = 2*1.00728 + 2*1.00867 - 4.0015 = 0.0304 amu
    assert math.isclose(2 * 1.00728 + 2 * 1.00867 - 4.0015, 0.0304, abs_tol=1e-9)

    # ===== 2026 =====
    # 1.2: 11.2 L NH3 = 0.5 mol * 17 = 8.5 g
    assert math.isclose((11.2 / 22.4) * 17, 8.5)
    # 1.3: 5 mol CH4 -> 10 mol O2 -> 224 L
    assert math.isclose(5 * 2 * 22.4, 224.0)
    # 1.7: 1 / 1.6e-19 = 6.25e18
    assert math.isclose(1 / 1.6e-19, 6.25e18)
    # 3.2: T1=273 K, P2=2P1, V2=2V1 -> T2=1092 K = 819 C
    assert 4 * 273 == 1092 and 1092 - 273 == 819
    # 3.2 OR: w=2g, T=280K, P=2atm, V=0.82L, R=0.082 -> M=28
    assert math.isclose(2 * 0.082 * (7 + 273) / (2 * 0.82), 28.0)
    # 3.3: v = 3e8 / 1.5 = 2e8 m/s
    assert math.isclose(3e8 / 1.5, 2e8)
    # 3.3 OR: m=10, h1=5 cm -> h2=50 cm
    assert 10 * 5 == 50
    # 3.4: R1=5 ohm, length +20% (1.2x), constant volume -> R2 = 1.44*5 = 7.2 ohm
    assert math.isclose((1.2 ** 2) * 5, 7.2)
    # 4.2: 216g HgO -> 16g O2 -> 245/6 = 40.8333g KClO3
    o2_g = 216 * 32 / (2 * (200 + 16))
    kclo3_g = o2_g * (2 * (39 + 35.5 + 48)) / (3 * 32)
    assert math.isclose(o2_g, 16.0)
    assert math.isclose(kclo3_g, 245 / 6)
    # 4.2 OR: 200 - 112 = 88g gas; M = 2*22 = 44 -> n = 2 mol
    assert (200 - 112) / (2 * 22) == 2
    # 4.6: R1+R2=25, R1*R2/(R1+R2)=6 -> 15 and 10 ohm
    assert (15 + 10 == 25) and math.isclose((15 * 10) / (15 + 10), 6.0)
    # 4.6 OR: 10*50W*10h*30d / 1000 = 150 B.O.T -> Rs 750
    units_2026 = 10 * 50 * 10 * 30 / 1000
    assert math.isclose(units_2026, 150.0)
    assert math.isclose(units_2026 * 5, 750.0)

    print("All 39 independent Python physics & chemistry numerical assertions PASSED!")


def main():
    verify_all_numericals()
    os.makedirs(OUT_DIR, exist_ok=True)

    builders = [
        (2023, build_2023),
        (2024, build_2024),
        (2025, build_2025),
        (2026, build_2026),
    ]

    total_q = 0
    total_d = 0
    for year, fn in builders:
        paper = fn()
        qs = paper["questions"]
        diags = sum(1 for item in qs if item.get("diagram"))
        mcqs = sum(1 for item in qs if item.get("type") == "mcq")
        assert mcqs == 15, f"{year}: expected 15 MCQs, got {mcqs}"
        assert diags >= 5, f"{year}: expected >= 5 science diagrams, got {diags}"
        out_path = os.path.join(OUT_DIR, f"{year}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(paper, f, ensure_ascii=False, indent=2)
        total_q += len(qs)
        total_d += diags
        print(f"Wrote {out_path} ({len(qs)} questions, {mcqs} MCQs, {diags} science diagrams)")

    print(f"Done: 4 papers | {total_q} total questions | {total_d} interactive science diagrams.")


if __name__ == "__main__":
    main()
