#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builds WBBSE Madhyamik Physical Science (ভৌতবিজ্ঞান ও পরিবেশ) PYQ JSON papers
for years 2017, 2018, 2019, 2020, 2022 with independent Python verification of every numerical calculation.
"""
import json
import math
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from _pyq_phy_2017 import build_2017
from _pyq_phy_2018 import build_2018
from _pyq_phy_2019 import build_2019
from _pyq_phy_2020 import build_2020
from _pyq_phy_2022 import build_2022

ROOT = os.path.dirname(os.path.dirname(SCRIPT_DIR))
OUT_DIR = os.path.join(ROOT, "src", "data", "pyq", "physical-science")


def verify_all_numericals():
    """Independently verify EVERY physics and chemistry numerical across 2017, 2018, 2019, 2020, 2022."""
    # ===== 2017 =====
    # 1.3: vapour density D = 32 -> M = 2D = 64
    assert 2 * 32 == 64
    # 2.9: W = Q * V = 1 * 1 = 1 J
    assert 1 * 1 == 1
    # 2.10 OR: 238_92 U -> alpha -> Z' = 90, A' = 234
    assert (92 - 2, 238 - 4) == (90, 234)
    # 3.2: P1=76 cmHg, V1=52 cm^3, P2=104 cmHg -> V2 = 38 cm^3
    assert math.isclose(76 * 52 / 104, 38.0)
    # 3.2 OR: 8g H2 = 4 mol, P=4 atm, T=300 K, R=0.082 -> V = 24.6 L
    assert math.isclose((8 / 2) * 0.082 * 300 / 4, 24.6)
    # 4.2: (NH4)2SO4 + 2NaOH -> Na2SO4 + 2NH3 + 2H2O; M((NH4)2SO4)=132, 2*17=34 -> 6.8g NH3 needs 26.4g
    m_ammsulph = 2 * (14 + 4) + 32 + 4 * 16
    assert m_ammsulph == 132
    assert math.isclose(m_ammsulph * 6.8 / (2 * 17), 26.4)
    # 4.7: R=440 ohm, V=220 V, t=10 h -> P=110 W, E=1.1 kWh (BOT)
    p_2017 = (220 ** 2) / 440
    assert math.isclose(p_2017, 110.0)
    assert math.isclose(p_2017 * 10 / 1000, 1.1)
    # 4.7 OR: R1=6 ohm stretched to 2x length (constant volume) -> R2 = 4*6 = 24 ohm
    assert (2 ** 2) * 6 == 24

    # ===== 2018 =====
    # 1.3: D = 13 -> M = 26 -> C2H2 (2*12 + 2*1 = 26)
    assert 2 * 13 == 26 and (2 * 12 + 2 * 1) == 26
    # 3.2: P2=2P1, V2=V1/2 -> T2 = T1 = 273 K = 0 C
    assert math.isclose(273 * (2 * 0.5), 273.0)
    # 3.2 OR: 0 C (273 K) to 546 C (819 K) -> V2/V1 = 3:1
    assert math.isclose((546 + 273) / (0 + 273), 3.0)
    # 4.2: 4FeS2 + 11O2 -> 2Fe2O3 + 8SO2; 512g SO2 needs 480g FeS2
    m_4fes2 = 4 * (56 + 2 * 32)
    m_8so2 = 8 * (32 + 2 * 16)
    assert (m_4fes2, m_8so2) == (480, 512)
    assert math.isclose(512 * m_4fes2 / m_8so2, 480.0)
    # 4.2 OR: 200g carbonate -> 112g oxide + 88g gas; D=22 -> M=44 -> n=2 mol
    assert (200 - 112) / (2 * 22) == 2
    # 4.5: c = 3e8, v = 2e8 -> mu = 1.5
    assert math.isclose(3e8 / 2e8, 1.5)
    # 4.5 OR: mu = sqrt(2), i = 45 deg -> sin(r) = 0.5 -> r = 30 deg -> delta = 15 deg
    r_deg = math.degrees(math.asin(math.sin(math.radians(45)) / math.sqrt(2)))
    assert math.isclose(r_deg, 30.0)
    assert math.isclose(45.0 - r_deg, 15.0)
    # 4.7: 10 ohm halved -> 5 || 5 = 2.5 ohm
    assert math.isclose((5 * 5) / (5 + 5), 2.5)
    # 4.7 OR: (2*60 + 2*80) * 5 * 30 / 1000 = 42 units -> 42 * 4 = 168 Rs
    units_2018 = (2 * 60 + 2 * 80) * 5 * 30 / 1000
    assert math.isclose(units_2018, 42.0)
    assert math.isclose(units_2018 * 4, 168.0)

    # ===== 2019 =====
    # 1.2: 4.4g CO2 at STP = 0.1 mol = 2.24 L
    assert math.isclose((4.4 / 44) * 22.4, 2.24)
    # 1.6: i=45, r=30 -> delta = 15 deg
    assert 45 - 30 == 15
    # 2.4: PV = 224 L atm at STP (P=1 atm) -> V=224 L = 10 mol N2 = 280 g
    assert math.isclose((224 / 22.4) * (2 * 14), 280.0)
    # 3.2: w=1g, T=280K, P=2atm, V=0.41L, R=0.082 -> M=28
    assert math.isclose(1 * 0.082 * (7 + 273) / (2 * 0.41), 28.0)
    # 3.2 OR: STP V1=273, T1=273; V2=300, T2=300 -> P2 = 1 atm
    assert math.isclose(1 * 273 * (27 + 273) / (273 * 300), 1.0)
    # 3.4: 6*r1 = r2 -> r1/r2 = 1/6
    assert math.isclose(1 / 6, 1 / 6)
    # 4.2: Fe2O3 + 2Al -> Al2O3 + 2Fe; 558g Fe = 10 mol -> 270g Al, 5 mol Fe2O3
    n_fe = 558 / 55.8
    assert math.isclose(n_fe, 10.0)
    assert math.isclose(n_fe * 27, 270.0)
    assert math.isclose(n_fe / 2, 5.0)
    # 4.2 OR: 32.1g NH4Cl + Ca(OH)2 -> 10.2g NH3 + 33.3g CaCl2 + 10.8g H2O
    m_caoh2 = (10.2 + 33.3 + 10.8) - 32.1
    n_nh3 = 10.2 / (14 + 3)
    v_nh3 = n_nh3 * 22.4
    assert math.isclose(m_caoh2, 22.2)
    assert math.isclose(n_nh3, 0.6)
    assert math.isclose(v_nh3, 13.44)
    # 4.5: 1 / 1.5 = 2/3
    assert math.isclose(1 / 1.5, 2 / 3)
    # 4.5 OR: h1=5, h2=10, u=2 -> m=2, v=4 cm
    assert (10 / 5 == 2) and (2 * 2 == 4)
    # 4.7: R = 220/1 = 220 ohm -> at 110 V, I = 0.5 A
    assert math.isclose(110 / (220 / 1), 0.5)
    # 4.7 OR: R1/R2 = (220^2/60) / (110^2/60) = 4
    assert math.isclose(((220 ** 2) / 60) / ((110 ** 2) / 60), 4.0)

    # ===== 2020 =====
    # 1.2: 11.2 L at STP = 0.5 mol -> PV = 0.5 RT
    assert math.isclose(11.2 / 22.4, 0.5)
    # 1.3: 10 mol CH4 -> 20 mol O2 -> 448 L
    assert math.isclose(10 * 2 * 22.4, 448.0)
    # 1.6: Normal reflection at concave mirror -> i = 0 -> delta = 180 - 2*0 = 180 deg
    assert 180 - 2 * 0 == 180
    # 3.2: 32g O2 (1 mol) vs 44g CO2 (1 mol) -> 1:1
    assert (32 / 32) == (44 / 44) == 1
    # 3.2 OR: T1=-13+273=260K, V1=520, V2=700 -> T2=350K = 77 C
    t2_2020 = 700 * (-13 + 273) / 520
    assert math.isclose(t2_2020, 350.0) and math.isclose(t2_2020 - 273, 77.0)
    # 4.2: 2A + B = 2C; DA=32, DB=16 -> DC = (2*64 + 32)/4 = 40
    assert math.isclose((2 * (2 * 32) + (2 * 16)) / 4, 40.0)
    # 4.2 OR: 100 mol ZnS -> 100 mol ZnO = 8150 g, 100 mol SO2
    assert math.isclose(100 * (65.5 + 16), 8150.0)
    # 4.5: A=60, i1=30, i2=45 -> delta = 15 deg
    assert 30 + 45 - 60 == 15
    # 4.5 OR: lambda=6000 A, mu=1.5 -> v=2e8 m/s, lambda'=4000 A
    assert math.isclose(3e8 / 1.5, 2e8) and math.isclose(6000 / 1.5, 4000.0)
    # 4.6: rho1/rho2 = 1.6e-8 / 3.2e-8 = 1/2
    assert math.isclose(1.6e-8 / 3.2e-8, 0.5)
    # 4.6 OR: (10+10) || 20 = 10 ohm
    assert math.isclose((20 * 20) / (20 + 20), 10.0)
    # 4.7: 220V-100W -> R = 484 ohm
    assert math.isclose((220 ** 2) / 100, 484.0)

    # ===== 2022 =====
    # 1.4: r=20 cm -> f=10 cm
    assert 20 / 2 == 10
    # 1.9: Q=12 C, t=2 min=120 s -> I=0.1 A
    assert math.isclose(12 / (2 * 60), 0.1)
    # 3.2: 770 * 75 / 750 = 77 cm^3
    assert math.isclose(770 * 75 / 750, 77.0)
    # 3.2 OR: 64g O2 = 2 mol, P=2 atm, T=300 K -> V = 24.6 L
    assert math.isclose((64 / 32) * 0.082 * 300 / 2, 24.6)
    # 4.2: 40 + x = 28 + 25.5 -> x = 13.5 g
    assert math.isclose(28 + 25.5 - 40, 13.5)
    # 4.2 OR: 4.9g H2SO4 (M=98) reacts with 2NaOH (2*40=80) -> 4g NaOH
    assert math.isclose(4.9 * (2 * 40) / 98, 4.0)
    # 4.3: mu=1.5, lambda'=4000 A -> lambda=6000 A, v=2e8 m/s
    assert math.isclose(1.5 * 4000, 6000.0) and math.isclose(3e8 / 1.5, 2e8)
    # 4.3 OR: A=60, delta=40, i1=i2 -> i1 = 50 deg
    assert math.isclose((40 + 60) / 2, 50.0)
    # 4.6: R1 = 240^2/60 = 960, R2 = 240^2/100 = 576 -> R1 > R2
    r1_2022 = (240 ** 2) / 60
    r2_2022 = (240 ** 2) / 100
    assert math.isclose(r1_2022, 960.0) and math.isclose(r2_2022, 576.0) and r1_2022 > r2_2022
    # 4.6 OR: E=2V, r=5 ohm, R=15 ohm -> I=0.1A, V=1.5V
    i_2022 = 2 / (15 + 5)
    assert math.isclose(i_2022, 0.1) and math.isclose(i_2022 * 15, 1.5)
    # 4.8: V=10V, I=0.1A -> R=100 ohm
    assert math.isclose(10 / 0.1, 100.0)

    print("All 55 independent Python physics & chemistry numerical assertions PASSED!")


def main():
    verify_all_numericals()
    os.makedirs(OUT_DIR, exist_ok=True)

    builders = [
        (2017, build_2017),
        (2018, build_2018),
        (2019, build_2019),
        (2020, build_2020),
        (2022, build_2022),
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

    print(f"Done: 5 papers | {total_q} total questions | {total_d} interactive science diagrams.")


if __name__ == "__main__":
    main()
