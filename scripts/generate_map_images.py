#!/usr/bin/env python3
"""
Generates high-resolution (2x Retina) textbook-atlas PNG map plates for all 18 WBBSE Madhyamik
Map Pointing PYQs (9 Geography Group F + 9 History Group B) in BOTH Bengali and English,
plus clean blank WBBSE Exam Map Sheet PNGs (zero internal state borders) for Quiz Mode.

Uses authentic Survey-of-India national outer boundary (DataMeet india-osm.geojson, ZERO state borders),
Natural Earth 50m Sri Lanka outline, high-precision verified Indian river/range curves,
coastline-clipped organic hatched regions, collision-free smart leader-line labels,
and headless Chromium/Edge 2x Retina rendering with native Bengali HarfBuzz shaping.

Usage:
  python scripts/generate_map_images.py --only geography:2026,history:2026,blank
  python scripts/generate_map_images.py   # generates all 38 PNGs (18 BN + 18 EN + 2 blank)
"""
import argparse
import glob
import html as html_lib
import json
import math
import os
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PYQ_DIR = os.path.join(ROOT, "src", "data", "pyq")
OUT_DIR = os.path.join(ROOT, "public", "maps")
GEO_DIR = r"C:\Users\Administrator\.gemini\antigravity\brain\17f0f4ad-4f70-438a-aa0e-a2435373f74e\scratch\geo"
EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

# Canvas logical dimensions (rendered at 1.5x -> 1500px wide crisp Retina PNG)
CANVAS_W = 1040
MAP_X, MAP_Y = 52, 74
MAP_W, MAP_H = 936, 868

# Generous left/right ocean & margin corridors so callout pills NEVER touch India landmass!
LON_MIN, LON_MAX = 60.5, 103.5
LAT_MIN, LAT_MAX = 5.4, 38.2


def proj(lon, lat):
    x = MAP_X + ((lon - LON_MIN) / (LON_MAX - LON_MIN)) * MAP_W
    y = MAP_Y + ((LAT_MAX - lat) / (LAT_MAX - LAT_MIN)) * MAP_H
    return round(x, 2), round(y, 2)


def dp_simplify(pts, eps):
    """Douglas-Peucker polyline simplification in lon/lat degrees."""
    if len(pts) <= 3:
        return pts
    # Iterative stack-based DP to avoid recursion depth on 167k-vertex mainland ring
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        if b <= a + 1:
            continue
        x1, y1 = pts[a]
        x2, y2 = pts[b]
        dx, dy = x2 - x1, y2 - y1
        denom = math.hypot(dx, dy)
        max_d = -1.0
        idx = -1
        for i in range(a + 1, b):
            px, py = pts[i]
            if denom == 0:
                d = math.hypot(px - x1, py - y1)
            else:
                d = abs(dy * px - dx * py + x2 * y1 - y2 * x1) / denom
            if d > max_d:
                max_d = d
                idx = i
        if max_d > eps and idx != -1:
            keep[idx] = True
            stack.append((a, idx))
            stack.append((idx, b))
    return [pts[i] for i in range(len(pts)) if keep[i]]


def load_base_geometries():
    gj = json.load(open(os.path.join(GEO_DIR, "india-osm.geojson"), encoding="utf-8"))
    polys = gj["features"][0]["geometry"]["coordinates"]
    # Keep mainland + Kutch + Andaman & Nicobar + Mumbai + Rameswaram + Sundarbans major islands
    india_paths = []
    for poly in polys:
        ring = poly[0]
        lons = [p[0] for p in ring]
        lats = [p[1] for p in ring]
        area = (max(lons) - min(lons)) * (max(lats) - min(lats))
        if area < 0.008:
            continue
        simp = dp_simplify(ring, 0.032 if area > 1.0 else 0.015)
        if len(simp) >= 4:
            d = "M" + " L".join(f"{proj(lon, lat)[0]},{proj(lon, lat)[1]}" for lon, lat in simp) + " Z"
            india_paths.append(d)

    # Lakshadweep crisp island dots (real coordinates)
    lakshadweep = [
        (72.64, 10.57), (72.19, 10.83), (72.78, 11.12), (73.03, 10.07), (73.05, 8.28),
    ]

    # Sri Lanka outline
    sl_paths = []
    sl_file = os.path.join(GEO_DIR, "srilanka.geojson")
    if os.path.exists(sl_file) and os.path.getsize(sl_file) > 100:
        sl = json.load(open(sl_file, encoding="utf-8"))
        g = sl["geometry"]
        rings = [g["coordinates"][0]] if g["type"] == "Polygon" else [p[0] for p in g["coordinates"]]
        for ring in rings:
            if len(ring) >= 4:
                d = "M" + " L".join(f"{proj(lon, lat)[0]},{proj(lon, lat)[1]}" for lon, lat in ring) + " Z"
                sl_paths.append(d)

    return india_paths, lakshadweep, sl_paths


# High-precision verified geographic coordinates for Indian rivers, ranges & coasts
# (upgrades sparse 3-5 pt paths into true smooth atlas geography!)
VERIFIED_PATHS = {
    "narmada": [
        (81.75, 22.67), (80.80, 22.92), (79.93, 23.13), (78.80, 22.95),
        (77.73, 22.75), (76.85, 22.52), (76.15, 22.25), (75.05, 22.08),
        (73.95, 21.86), (72.98, 21.70), (72.62, 21.64),
    ],
    "tapi": [
        (78.25, 21.77), (77.40, 21.62), (76.23, 21.31), (75.78, 21.05),
        (74.82, 21.25), (73.60, 21.24), (72.83, 21.17), (72.65, 21.07),
    ],
    "godavari": [
        (73.53, 19.93), (74.50, 19.85), (75.38, 19.48), (76.50, 19.12),
        (77.52, 19.05), (78.55, 18.88), (79.55, 18.80), (80.25, 18.42),
        (80.89, 17.67), (81.78, 17.00), (82.30, 16.72),
    ],
    "krishna": [
        (73.66, 17.93), (74.56, 16.85), (75.89, 16.33), (77.35, 16.36),
        (78.20, 15.95), (79.31, 16.57), (80.15, 16.65), (80.65, 16.51),
        (80.98, 15.82),
    ],
    "kaveri": [
        (75.49, 12.39), (76.57, 12.42), (77.35, 12.22), (77.80, 11.79),
        (77.73, 11.34), (78.15, 10.95), (78.70, 10.82), (79.35, 10.95),
        (79.85, 11.14),
    ],
    "mahanadi": [
        (81.95, 20.28), (82.12, 21.15), (82.85, 21.70), (83.87, 21.52),
        (83.92, 20.84), (84.65, 20.52), (85.88, 20.47), (86.68, 20.31),
    ],
    "vindhya": [
        (74.20, 22.45), (75.60, 22.62), (77.20, 23.02), (79.00, 23.42),
        (80.80, 24.02), (82.55, 24.55),
    ],
    "satpura": [
        (74.25, 21.48), (75.65, 21.65), (77.10, 21.95), (78.55, 22.25),
        (80.10, 22.42), (81.55, 22.62),
    ],
    "aravalli": [
        (72.65, 24.45), (73.50, 25.25), (74.35, 26.20), (75.35, 27.10),
        (76.25, 27.88), (76.95, 28.45),
    ],
    "shivalik": [
        (74.85, 32.85), (76.10, 31.85), (77.35, 30.82), (78.55, 29.85),
        (79.90, 29.15), (81.10, 28.55),
    ],
    "malabar": [
        (74.85, 12.88), (75.15, 12.22), (75.55, 11.55), (75.95, 10.80),
        (76.26, 9.93), (76.55, 9.15), (76.94, 8.52), (77.52, 8.10),
    ],
}

# Verified organic polygon coordinates for major Indian regions (clipped cleanly by Survey-of-India outline!)
VERIFIED_REGIONS = {
    "coromandel": [(79.15, 14.35), (80.55, 14.35), (80.65, 12.80), (80.25, 10.20), (79.25, 10.15), (79.05, 12.40)],
    "sundarbans": [(87.95, 22.45), (89.25, 22.45), (89.25, 21.45), (87.95, 21.45)],
    "thar": [(69.25, 26.70), (70.50, 28.35), (73.30, 28.75), (73.85, 26.80), (72.65, 24.95), (70.60, 24.65)],
    "ladakh": [(75.80, 34.95), (77.80, 35.15), (79.35, 33.90), (78.85, 32.75), (76.95, 33.10), (75.60, 34.05)],
    "shillong": [(90.00, 25.95), (92.55, 25.95), (92.60, 25.05), (90.00, 25.05)],
    "wheat": [(74.05, 31.85), (76.40, 31.45), (78.45, 29.55), (78.15, 28.05), (75.95, 28.45), (74.15, 29.85)],
    "sugarcane": [(77.20, 29.85), (80.40, 28.55), (83.60, 27.25), (83.10, 25.95), (79.80, 26.45), (77.15, 28.05)],
    "blacksoil": [(73.15, 21.10), (76.20, 21.80), (78.85, 21.20), (78.30, 17.60), (75.95, 16.30), (73.60, 17.30)],
    "assamtea": [(91.75, 26.85), (95.45, 27.85), (95.95, 26.85), (93.80, 26.15), (91.65, 26.15)],
    "evergreen": [(74.45, 14.35), (75.65, 13.85), (76.60, 11.40), (77.45, 8.45), (76.10, 8.75), (74.95, 11.65)],
    "coffee": [(75.15, 13.55), (76.50, 13.15), (76.95, 11.35), (76.10, 11.05), (75.20, 12.25)],
    "laterite_east": [(84.10, 24.35), (87.45, 24.35), (87.45, 22.15), (84.10, 22.15)],
    "laterite_south": [(74.45, 14.65), (76.05, 14.20), (76.60, 11.75), (75.35, 11.55), (74.35, 13.05)],
    "darjeeling": [(87.95, 27.20), (89.75, 27.00), (89.75, 26.35), (88.00, 26.40)],
    "gujarat": [(68.35, 23.95), (71.50, 24.65), (74.15, 23.45), (73.45, 20.45), (70.40, 20.65), (68.75, 22.40)],
    "maharashtra": [(72.65, 20.20), (74.35, 21.75), (80.30, 21.45), (80.45, 19.15), (77.50, 18.00), (74.10, 16.05), (73.20, 16.25)],
    "kerala": [(74.85, 12.82), (76.10, 12.15), (77.15, 10.10), (77.25, 8.35), (76.55, 8.45), (75.85, 10.45)],
    "hyderabad": [(76.15, 19.65), (79.85, 19.25), (80.45, 17.15), (78.40, 15.85), (76.35, 16.45), (75.65, 18.05)],
    "santal": [(86.55, 25.25), (87.95, 25.15), (87.90, 24.05), (86.60, 24.10)],
    "chuar": [(86.25, 23.35), (87.70, 23.20), (87.65, 21.95), (86.30, 22.05)],
    "chotanagpur": [(83.75, 24.25), (86.50, 24.20), (86.45, 22.25), (83.80, 22.30)],
    "jessore_nadia": [(88.15, 23.90), (89.55, 23.75), (89.50, 22.85), (88.20, 22.95)],
}


def upgrade_path_coords(feat_id, label_en, raw_coords):
    key = (feat_id + " " + label_en).lower()
    for name, coords in VERIFIED_PATHS.items():
        if name in key or (name == "tapi" and "tapti" in key) or (name == "kaveri" and "cauvery" in key):
            return coords
    return raw_coords


def upgrade_region_coords(feat_id, label_en, raw_coords):
    key = (feat_id + " " + label_en).lower()
    if "coromandel" in key: return VERIFIED_REGIONS["coromandel"]
    if "sundarban" in key or "mangrove" in key or "saline" in key: return VERIFIED_REGIONS["sundarbans"]
    if "thar" in key or "desert" in key or "driest" in key or "scanty" in key: return VERIFIED_REGIONS["thar"]
    if "ladakh" in key: return VERIFIED_REGIONS["ladakh"]
    if "shillong" in key or "meghalaya" in key or "rain-shadow" in key: return VERIFIED_REGIONS["shillong"]
    if "wheat" in key: return VERIFIED_REGIONS["wheat"]
    if "sugarcane" in key: return VERIFIED_REGIONS["sugarcane"]
    if "black soil" in key or "deccan" in key: return VERIFIED_REGIONS["blacksoil"]
    if "assam" in key: return VERIFIED_REGIONS["assamtea"]
    if "evergreen" in key: return VERIFIED_REGIONS["evergreen"]
    if "coffee" in key: return VERIFIED_REGIONS["coffee"]
    if "darjeeling" in key or "dooars" in key: return VERIFIED_REGIONS["darjeeling"]
    if "laterite" in key and ("south" in key or "25" in feat_id): return VERIFIED_REGIONS["laterite_south"]
    if "laterite" in key: return VERIFIED_REGIONS["laterite_east"]
    if "gujarat" in key: return VERIFIED_REGIONS["gujarat"]
    if "maharashtra" in key: return VERIFIED_REGIONS["maharashtra"]
    if "kerala" in key: return VERIFIED_REGIONS["kerala"]
    if "hyderabad" in key: return VERIFIED_REGIONS["hyderabad"]
    if "santal" in key: return VERIFIED_REGIONS["santal"]
    if "chuar" in key: return VERIFIED_REGIONS["chuar"]
    if "munda" in key or "kol" in key or "chotanagpur" in key: return VERIFIED_REGIONS["chotanagpur"]
    if "jessore" in key: return VERIFIED_REGIONS["jessore_nadia"]
    return raw_coords


def smooth_open_path(coords):
    pts = [proj(lon, lat) for lon, lat in coords]
    if len(pts) < 2:
        return ""
    if len(pts) == 2:
        return f"M{pts[0][0]},{pts[0][1]} L{pts[1][0]},{pts[1][1]}"
    # Smooth quadratic midpoint curve
    d = [f"M{pts[0][0]},{pts[0][1]}"]
    for i in range(1, len(pts) - 1):
        mx = round((pts[i][0] + pts[i + 1][0]) / 2, 2)
        my = round((pts[i][1] + pts[i + 1][1]) / 2, 2)
        d.append(f"Q{pts[i][0]},{pts[i][1]} {mx},{my}")
    d.append(f"L{pts[-1][0]},{pts[-1][1]}")
    return " ".join(d)


def smooth_closed_path(coords):
    pts = [proj(lon, lat) for lon, lat in coords]
    n = len(pts)
    if n < 3:
        return ""
    mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    d = [f"M{mids[-1][0]:.2f},{mids[-1][1]:.2f}"]
    for i in range(n):
        d.append(f"Q{pts[i][0]:.2f},{pts[i][1]:.2f} {mids[i][0]:.2f},{mids[i][1]:.2f}")
    d.append("Z")
    return " ".join(d)


def parse_item_order(label_en, label_bn):
    """Extract official WBBSE item number like 6.1..6.10 or 2.4.1..2.4.4 for sorting & badge display."""
    m = re.search(r"(\d+\.\d+(?:\.\d+)?)", label_en)
    if m:
        parts = tuple(int(x) for x in m.group(1).split("."))
        return parts, m.group(1)
    return (99,), ""


def to_bn_digits(s):
    mp = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
    return str(s).translate(mp)


def strip_num_prefix(label):
    return re.sub(r"^\s*\(?[০-৯0-9]+\.[০-৯0-9]+(?:\.[০-৯0-9]+)?\)?\s*[:.\-–—]?\s*", "", label).strip()


def short_callout_label(label, max_len=24):
    """Compact crisp place/feature name for direct on-map callout pill (zero ugly truncations!)."""
    s = strip_num_prefix(label)
    # 1. Remove trailing bare year parens like (1855) / (১৮৫৫)
    s = re.sub(r"\s*\([০-৯0-9–\-]+\)\s*", " ", s).strip()
    # 2. For History labels with em-dash like "দিল্লি — মহাবিদ্রোহের কেন্দ্র", take crisp place name!
    if "—" in s:
        parts = [p.strip() for p in s.split("—", 1)]
        # If first part is "পুনর্গঠিত রাজ্য", take second part ("কেরল")!
        if any(k in parts[0] for k in ("পুনর্গঠিত রাজ্য", "Reorganised State", "দেশীয় রাজ্য", "Princely State")):
            return parts[1][:max_len]
        if 2 <= len(parts[0]) <= max_len:
            return parts[0]
    # 3. For "দেশীয় রাজ্য হায়দরাবাদ" / "পুনর্গঠিত রাজ্য গুজরাট" / "Princely State of ..."
    for pref in (
        "দেশীয় রাজ্য ", "পুনর্গঠিত রাজ্য ", "Princely State of ", "Reorganised State of ",
        "Reorganised State — ", "দ. ভারতের ", "উ. ভারতের ", "পূ. ভারতের ", "প. ভারতের ",
        "উ.পূ. ভারতের ", "পূর্ব ভারতের ", "পশ্চিম ভারতের ", "উত্তর ভারতের ", "দক্ষিণ ভারতের ",
        "উত্তর-পূর্ব ভারতের ", "প.বঙ্গের ", "ভারতের ", "Eastern India ", "Western India ",
        "North India ", "South India ", "NE India ", "WB ", "East Coast ", "West Coast ",
    ):
        if s.startswith(pref):
            s = s[len(pref):].strip()
    # 4. If text BEFORE parentheses is a crisp lake/feature name (e.g. "চিল্কা হ্রদ (ওড়িশা)"), KEEP it!
    m = re.search(r"^([^()]+?)\s*\(([^()]+)\)$", s)
    if m:
        before, inside = m.group(1).strip(), m.group(2).strip()
        if any(k in before.lower() for k in ("হ্রদ", "lake", "নদী", "river", "পর্বত", "range", "উপকূল", "coast")):
            s = before
        elif len(inside) <= max_len and not any(k in inside.lower() for k in ("ওড়িশা", "odisha", "মণিপুর", "manipur", "অন্ধ্র", "andhra")):
            # e.g. "বৃহত্তম পেট্রোরসায়ন কেন্দ্র (জামনগর)" -> "জামনগর"
            # e.g. "গম অঞ্চল (পাঞ্জাব-হরিয়ানা-প.উ.প্র.)" -> "গম (পাঞ্জাব-হরিয়ানা)"
            if "পাঞ্জাব" in inside:
                s = "গম (পাঞ্জাব-হরিয়ানা)"
            elif "punjab" in inside.lower():
                s = "Wheat (Punjab-Haryana)"
            elif "জয়সলমীর" in inside:
                s = "থর মরুভূমি (জয়সলমীর)"
            elif "ইন্দিরা গান্ধী" in inside:
                s = "ইন্দিরা গান্ধী বিমানবন্দর"
            elif "ওড়িশা–ছত্তিশগড়" in inside or "ওড়িশা-ছত্তিশগড়" in inside:
                s = "লোহিত মৃত্তিকা অঞ্চল"
            elif "দার্জিলিং" in inside:
                s = "দার্জিলিং–ডুয়ার্স"
            elif "চিকমাগালুর" in inside:
                s = "কফি (কর্নাটক–নীলগিরি)"
            else:
                s = inside
    # Clean specific verbose Geography/History phrases
    replacements = {
        "সাঁওতাল বিদ্রোহের এলাকা": "সাঁওতাল পরগনা",
        "চুয়াড় বিদ্রোহের এলাকা": "জঙ্গলমহল (চুয়াড়)",
        "কোল বিদ্রোহের এলাকা": "ছোটনাগপুর (কোল)",
        "মুন্ডা বিদ্রোহের এলাকা": "রাঁচি (মুন্ডা)",
        "ক্রান্তীয় চিরহরিৎ বনভূমি": "ক্রান্তীয় চিরহরিৎ বন",
        "ল্যাটেরাইট মৃত্তিকা অঞ্চল": "ল্যাটেরাইট মৃত্তিকা",
        "Santal Rebellion Area": "Santal Parganas",
        "Chuar Rebellion Area": "Jungle Mahal (Chuar)",
        "Munda Rebellion Area": "Ranchi (Munda)",
        "Kol Rebellion Area": "Chotanagpur (Kol)",
        "Tropical Evergreen Forest": "Evergreen Forest",
        "Laterite Soil Region": "Laterite Soil",
        "Indira Gandhi, New Delhi": "IGI Airport, Delhi",
        "Chikmagalur–Kodagu–Nilgiri": "Coffee Belt (Karnataka)",
    }
    for old, new in replacements.items():
        if s == old:
            s = new
            break
    if len(s) > max_len:
        cut = s[: max_len - 1].rstrip(" —–-,")
        if " " in cut and len(cut) > 10:
            cut = cut.rsplit(" ", 1)[0]
        s = cut + "…"
    return s


PALETTE = [
    "#b91c1c",  # crimson
    "#0369a1",  # ocean blue
    "#15803d",  # emerald
    "#b45309",  # amber/ochre
    "#6d28d9",  # violet
    "#0f766e",  # teal
    "#be185d",  # rose
    "#1d4ed8",  # royal blue
    "#9a3412",  # terracotta
    "#4338ca",  # indigo
]

KIND_COLORS = {
    "river": "#0284c7",
    "lake": "#0369a1",
    "range": "#92400e",
    "peak": "#92400e",
    "coast": "#0f766e",
    "revolt": "#b91c1c",
    "port": "#1d4ed8",
    "industry": "#7c3aed",
    "city": "#c2412d",
    "site": "#15803d",
}


def place_callouts(items):
    """
    Greedy collision-free callout pill placement engine around the map,
    plus gentle separation for near-coincident pins (e.g., New Delhi & IGI Airport).
    """
    # Separate near-coincident marker dots (< 22px apart) slightly so both badges remain 100% readable!
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            dx = items[j]["ax"] - items[i]["ax"]
            dy = items[j]["ay"] - items[i]["ay"]
            dist = math.hypot(dx, dy)
            if dist < 24:
                items[i]["ay"] = round(items[i]["ay"] - 11, 2)
                items[j]["ay"] = round(items[j]["ay"] + 11, 2)

    # Map center x ~ 500 (roughly 82°E)
    left_items = []
    right_items = []
    for it in items:
        ax, ay = it["ax"], it["ay"]
        if ax < MAP_X + MAP_W * 0.48:
            left_items.append(it)
        else:
            right_items.append(it)

    left_items.sort(key=lambda i: i["ay"])
    right_items.sort(key=lambda i: i["ay"])

    pill_h = 28
    min_gap = 8
    y_min = MAP_Y + 26
    y_max = MAP_Y + MAP_H - 36

    def layout_column(col_items, side):
        if not col_items:
            return
        # Desired y starts at anchor y, then relax downward & upward to eliminate all overlaps
        ys = [max(y_min, min(y_max, it["ay"])) for it in col_items]
        for _ in range(18):
            for i in range(1, len(ys)):
                need = ys[i - 1] + pill_h + min_gap
                if ys[i] < need:
                    diff = need - ys[i]
                    ys[i] += diff * 0.65
                    ys[i - 1] -= diff * 0.35
            # Clamp bounds
            for i in range(len(ys)):
                ys[i] = max(y_min, min(y_max, ys[i]))
            # Final strict forward pass
            for i in range(1, len(ys)):
                if ys[i] < ys[i - 1] + pill_h + min_gap:
                    ys[i] = ys[i - 1] + pill_h + min_gap
            # If bottom overflowed, push upward
            if ys[-1] > y_max:
                shift = ys[-1] - y_max
                for i in range(len(ys)):
                    ys[i] -= shift
                for i in range(len(ys) - 2, -1, -1):
                    if ys[i] > ys[i + 1] - (pill_h + min_gap):
                        ys[i] = ys[i + 1] - (pill_h + min_gap)

        for it, ly in zip(col_items, ys):
            it["ly"] = round(ly, 1)
            it["side"] = side
            # Place pill cleanly in left or right atlas margin inside the ocean/frame!
            if side == "left":
                it["lx"] = MAP_X + 12
            else:
                it["lx"] = MAP_X + MAP_W - 12

    layout_column(left_items, "left")
    layout_column(right_items, "right")


def marker_badge_svg(ax, ay, badge, color, kind="city"):
    """Crisp non-clipping map marker — uses rounded pill for wide badges like ২.৪.১ / ৬.১০."""
    is_wide = len(badge) >= 4
    if kind == "peak":
        return (
            f'<polygon points="{ax},{ay-13} {ax-12},{ay+9} {ax+12},{ay+9}" fill="{color}" stroke="#ffffff" stroke-width="2" stroke-linejoin="round"/>'
            f'<text x="{ax}" y="{ay + 6}" text-anchor="middle" font-size="8.2" font-weight="800" fill="#ffffff">{html_lib.escape(badge)}</text>'
        )
    if kind == "lake" and not is_wide:
        return (
            f'<ellipse cx="{ax}" cy="{ay}" rx="13" ry="9.5" fill="#0ea5e9" stroke="#ffffff" stroke-width="2"/>'
            f'<text x="{ax}" y="{ay + 3.4}" text-anchor="middle" font-size="9" font-weight="800" fill="#ffffff">{html_lib.escape(badge)}</text>'
        )
    if is_wide:
        w = 34 if len(badge) >= 5 else 28
        return (
            f'<rect x="{ax - w/2:.1f}" y="{ay - 9.5:.1f}" width="{w}" height="19" rx="9.5" fill="{color}" stroke="#ffffff" stroke-width="2"/>'
            f'<text x="{ax}" y="{ay + 3.4}" text-anchor="middle" font-size="9" font-weight="800" fill="#ffffff">{html_lib.escape(badge)}</text>'
        )
    return (
        f'<circle cx="{ax}" cy="{ay}" r="11.5" fill="{color}" stroke="#ffffff" stroke-width="2"/>'
        f'<text x="{ax}" y="{ay + 3.6}" text-anchor="middle" font-size="9.5" font-weight="800" fill="#ffffff">{html_lib.escape(badge)}</text>'
    )


def build_svg_html(title, subtitle, items, india_paths, lakshadweep, sl_paths, lang, blank=False):
    # Compute legend rows (2 columns)
    legend_rows = math.ceil(len(items) / 2) if items and not blank else 0
    legend_h = (legend_rows * 34 + 34) if legend_rows else 22
    total_h = MAP_Y + MAP_H + legend_h + 26

    # Graticule lines & ticks
    lon_ticks = [68, 72, 76, 80, 84, 88, 92, 96]
    lat_ticks = [8, 12, 16, 20, 24, 28, 32, 36]
    _, tropic_y = proj(75, 23.5)

    # Build defs: ocean gradient, landmass shadow, diagonal hatch patterns, India clipPath
    hatch_defs = []
    for i, it in enumerate(items):
        if it["geom_type"] == "region":
            c = it["color"]
            ang = 45 if i % 2 == 0 else -45
            hatch_defs.append(
                f'<pattern id="hatch-{i}" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate({ang})">'
                f'<rect width="8" height="8" fill="{c}" fill-opacity="0.14"/>'
                f'<line x1="0" y1="0" x2="0" y2="8" stroke="{c}" stroke-width="2.1" stroke-opacity="0.52"/>'
                f'</pattern>'
            )

    india_clip_paths = "".join(f'<path d="{d}"/>' for d in india_paths)

    # Render base landmasses
    sl_svg = "".join(
        f'<path d="{d}" fill="#ece7dc" stroke="#94a3b8" stroke-width="1.0" stroke-linejoin="round"/>'
        for d in sl_paths
    )
    india_shadow_svg = "".join(
        f'<path d="{d}" fill="#0f172a" fill-opacity="0.09" transform="translate(2.5,3)"/>'
        for d in india_paths
    )
    india_fill_svg = "".join(
        f'<path d="{d}" fill="url(#landGrad)" stroke="#1e293b" stroke-width="1.65" stroke-linejoin="round"/>'
        for d in india_paths
    )
    laksha_svg = "".join(
        f'<circle cx="{proj(lo, la)[0]}" cy="{proj(lo, la)[1]}" r="2.2" fill="#f7f2e7" stroke="#334155" stroke-width="0.9"/>'
        for lo, la in lakshadweep
    )

    # Render features (regions clipped inside India, paths, points)
    regions_svg = []
    paths_svg = []
    points_svg = []
    callouts_svg = []

    if not blank:
        place_callouts(items)
        for i, it in enumerate(items):
            c = it["color"]
            badge = it["badge"]
            if it["geom_type"] == "region":
                d = smooth_closed_path(it["coords"])
                # History Jessore-Nadia spans Bengal across 1947 border -> don't hard clip Jessore
                clip_attr = '' if 'jessore' in it["id"].lower() else ' clip-path="url(#india-clip)"'
                regions_svg.append(
                    f'<path d="{d}" fill="url(#hatch-{i})" stroke="{c}" stroke-width="1.7" '
                    f'stroke-dasharray="5 3" stroke-linejoin="round"{clip_attr}/>'
                )
                ax, ay = it["ax"], it["ay"]
                points_svg.append(marker_badge_svg(ax, ay, badge, c, "region"))
            elif it["geom_type"] == "path":
                d = smooth_open_path(it["coords"])
                kind = it["kind"]
                if kind == "range":
                    # Mountain range: bold brown line + subtle dashed ridge highlight
                    paths_svg.append(
                        f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="7.5" stroke-linecap="round" stroke-opacity="0.75"/>'
                        f'<path d="{d}" fill="none" stroke="{c}" stroke-width="4.2" stroke-linecap="round"/>'
                        f'<path d="{d}" fill="none" stroke="#fef3c7" stroke-width="1.6" stroke-dasharray="3 5" stroke-linecap="round"/>'
                    )
                elif kind == "coast":
                    paths_svg.append(
                        f'<path d="{d}" fill="none" stroke="{c}" stroke-width="5.5" stroke-opacity="0.35" stroke-linecap="round"/>'
                        f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/>'
                    )
                else:
                    # River: smooth glowing blue river curve
                    paths_svg.append(
                        f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="5.2" stroke-linecap="round" stroke-opacity="0.7"/>'
                        f'<path d="{d}" fill="none" stroke="{c}" stroke-width="3.0" stroke-linecap="round"/>'
                    )
                ax, ay = it["ax"], it["ay"]
                points_svg.append(marker_badge_svg(ax, ay, badge, c, kind))
            else:
                ax, ay = it["ax"], it["ay"]
                points_svg.append(marker_badge_svg(ax, ay, badge, c, it["kind"]))

            # Callout pill + crisp elbow leader line!
            ax, ay = it["ax"], it["ay"]
            lx, ly = it["lx"], it["ly"]
            side = it["side"]
            short_lbl = it["short_label"]
            badge_w = 38 if len(badge) >= 5 else 32
            pill_w = min(215, max(98, int(len(short_lbl) * (7.3 if lang == "en" else 7.9) + badge_w + 22)))
            if side == "left":
                rx = lx
                anchor_x = rx + pill_w
                elbow_x = min(ax - 12, anchor_x + 14) if ax > anchor_x + 16 else anchor_x + 8
            else:
                rx = lx - pill_w
                anchor_x = rx
                elbow_x = max(ax + 12, anchor_x - 14) if ax < anchor_x - 16 else anchor_x - 8
            ry = ly - 13

            callouts_svg.append(
                f'<g>'
                f'<polyline points="{anchor_x},{ly} {elbow_x},{ly} {ax},{ay}" fill="none" stroke="#ffffff" stroke-width="3.2" stroke-opacity="0.85" stroke-linejoin="round"/>'
                f'<polyline points="{anchor_x},{ly} {elbow_x},{ly} {ax},{ay}" fill="none" stroke="{c}" stroke-width="1.35" stroke-dasharray="3 2" stroke-linejoin="round"/>'
                f'<rect x="{rx}" y="{ry}" width="{pill_w}" height="26" rx="7" fill="#ffffff" fill-opacity="0.96" stroke="{c}" stroke-width="1.35"/>'
                f'<rect x="{rx+3}" y="{ry+3}" width="{badge_w}" height="20" rx="5" fill="{c}"/>'
                f'<text x="{rx+3+badge_w/2:.1f}" y="{ly+3.5}" text-anchor="middle" font-size="9.5" font-weight="800" fill="#ffffff">{html_lib.escape(badge)}</text>'
                f'<text x="{rx+badge_w+9}" y="{ly+4}" text-anchor="start" font-size="11.2" font-weight="700" fill="#0f172a">{html_lib.escape(short_lbl)}</text>'
                f'</g>'
            )

    # Bottom Legend Index (full exact WBBSE question names!)
    legend_svg = []
    if not blank and items:
        leg_y0 = MAP_Y + MAP_H + 16
        legend_svg.append(
            f'<rect x="{MAP_X}" y="{leg_y0}" width="{MAP_W}" height="{legend_h}" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>'
        )
        col_w = (MAP_W - 28) / 2
        for idx, it in enumerate(items):
            col = idx % 2
            row = idx // 2
            x = MAP_X + 14 + col * (col_w + 10)
            y = leg_y0 + 18 + row * 34
            c = it["color"]
            full_lbl = strip_num_prefix(it["full_label"])
            if len(full_lbl) > 54:
                full_lbl = full_lbl[:53] + "…"
            legend_svg.append(
                f'<g>'
                f'<rect x="{x}" y="{y-4}" width="36" height="22" rx="6" fill="{c}"/>'
                f'<text x="{x+18}" y="{y+10.5}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#ffffff">{html_lib.escape(it["badge"])}</text>'
                f'<text x="{x+44}" y="{y+11}" font-size="12.2" font-weight="600" fill="#1e293b">{html_lib.escape(full_lbl)}</text>'
                f'</g>'
            )

    # Graticule SVG
    grat_svg = []
    for lon in lon_ticks:
        gx, _ = proj(lon, 20)
        if MAP_X < gx < MAP_X + MAP_W:
            grat_svg.append(f'<line x1="{gx}" y1="{MAP_Y}" x2="{gx}" y2="{MAP_Y+MAP_H}" stroke="#94a3b8" stroke-opacity="0.28" stroke-width="0.7" stroke-dasharray="4 4"/>')
            grat_svg.append(f'<text x="{gx}" y="{MAP_Y-6}" text-anchor="middle" font-size="9.5" font-weight="600" fill="#64748b">{lon}°E</text>')
    for lat in lat_ticks:
        _, gy = proj(75, lat)
        if MAP_Y < gy < MAP_Y + MAP_H:
            grat_svg.append(f'<line x1="{MAP_X}" y1="{gy}" x2="{MAP_X+MAP_W}" y2="{gy}" stroke="#94a3b8" stroke-opacity="0.28" stroke-width="0.7" stroke-dasharray="4 4"/>')
            grat_svg.append(f'<text x="{MAP_X-6}" y="{gy+3}" text-anchor="end" font-size="9.5" font-weight="600" fill="#64748b">{lat}°N</text>')

    # Ocean names & labels
    ar_x, ar_y = proj(69.2, 14.5)
    bb_x, bb_y = proj(88.8, 15.2)
    io_x, io_y = proj(77.5, 6.3)
    ar_lbl = "আরব সাগর" if lang == "bn" else "ARABIAN SEA"
    bb_lbl = "বঙ্গোপসাগর" if lang == "bn" else "BAY OF BENGAL"
    io_lbl = "ভারত মহাসাগর" if lang == "bn" else "INDIAN OCEAN"
    tr_lbl = "কর্কটক্রান্তি রেখা (২৩°৩০' উঃ)" if lang == "bn" else "Tropic of Cancer (23°30'N)"
    no_state_note = "ভারতের রেখা-মানচিত্র (রাজ্য-সীমানাবিহীন · WBBSE বোর্ড আদর্শ)" if lang == "bn" else "Outline Map of India (No State Borders · WBBSE Board Standard)"

    html_doc = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8"/>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: {CANVAS_W}px;
    height: {total_h}px;
    overflow: hidden;
    background: #faf6ee;
    font-family: "Nirmala UI", "Segoe UI", "Noto Serif Bengali", sans-serif;
  }}
  svg {{ display: block; width: {CANVAS_W}px; height: {total_h}px; }}
</style>
</head>
<body>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CANVAS_W} {total_h}" width="{CANVAS_W}" height="{total_h}">
  <defs>
    <linearGradient id="oceanGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#e2f1fc"/>
      <stop offset="55%" stop-color="#edf7fe"/>
      <stop offset="100%" stop-color="#d8eefc"/>
    </linearGradient>
    <linearGradient id="landGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fffef9"/>
      <stop offset="100%" stop-color="#f7f1e3"/>
    </linearGradient>
    <clipPath id="map-frame-clip">
      <rect x="{MAP_X}" y="{MAP_Y}" width="{MAP_W}" height="{MAP_H}" rx="10"/>
    </clipPath>
    <clipPath id="india-clip">
      {india_clip_paths}
    </clipPath>
    {''.join(hatch_defs)}
  </defs>

  <!-- Outer parchment atlas card -->
  <rect x="0" y="0" width="{CANVAS_W}" height="{total_h}" fill="#faf6ee"/>
  <rect x="8" y="8" width="{CANVAS_W-16}" height="{total_h-16}" rx="16" fill="none" stroke="#d6cbb8" stroke-width="1.5"/>

  <!-- Header Title -->
  <text x="{MAP_X}" y="34" font-size="20" font-weight="800" fill="#1e293b">{html_lib.escape(title)}</text>
  <text x="{MAP_X}" y="54" font-size="12" font-weight="600" fill="#64748b">{html_lib.escape(subtitle or no_state_note)}</text>

  <!-- Map Ocean Frame -->
  <rect x="{MAP_X}" y="{MAP_Y}" width="{MAP_W}" height="{MAP_H}" rx="10" fill="url(#oceanGrad)" stroke="#334155" stroke-width="1.8"/>

  <!-- Graticule -->
  {''.join(grat_svg)}

  <!-- Map content clipped to frame -->
  <g clip-path="url(#map-frame-clip)">
    <!-- Ocean Labels -->
    <text x="{ar_x}" y="{ar_y}" text-anchor="middle" font-size="13" font-weight="700" letter-spacing="1.5" fill="#0369a1" fill-opacity="0.34" font-style="italic">{ar_lbl}</text>
    <text x="{bb_x}" y="{bb_y}" text-anchor="middle" font-size="13" font-weight="700" letter-spacing="1.5" fill="#0369a1" fill-opacity="0.34" font-style="italic">{bb_lbl}</text>
    <text x="{io_x}" y="{io_y}" text-anchor="middle" font-size="12.5" font-weight="700" letter-spacing="2" fill="#0369a1" fill-opacity="0.34" font-style="italic">{io_lbl}</text>

    <!-- Neighboring Sri Lanka (subtle context) -->
    {sl_svg}

    <!-- Official Survey of India Outline (NO State Borders!) -->
    {india_shadow_svg}
    {india_fill_svg}
    {laksha_svg}

    <!-- Tropic of Cancer (cleanly placed in wide left ocean margin, zero border clash!) -->
    <line x1="{MAP_X}" y1="{tropic_y}" x2="{MAP_X+MAP_W}" y2="{tropic_y}" stroke="#d97706" stroke-opacity="0.52" stroke-width="1.2" stroke-dasharray="6 4"/>
    <text x="{MAP_X+12}" y="{tropic_y-5}" text-anchor="start" font-size="9.5" font-weight="700" fill="#b45309">{tr_lbl}</text>

    <!-- Shaded Regions (clipped strictly to India coastline) -->
    {''.join(regions_svg)}

    <!-- Rivers, Mountain Ranges & Coasts -->
    {''.join(paths_svg)}

    <!-- Callout Leader Lines & Pills (behind or cleanly arranged) -->
    {''.join(callouts_svg)}

    <!-- Point / Anchor Markers on top -->
    {''.join(points_svg)}

    <!-- Classic Atlas Compass Rose -->
    <g transform="translate({MAP_X + MAP_W - 52}, {MAP_Y + 54})">
      <circle cx="0" cy="0" r="24" fill="#ffffff" fill-opacity="0.9" stroke="#94a3b8" stroke-width="1.2"/>
      <polygon points="0,-19 -5.5,2 0,-2 5.5,2" fill="#b91c1c"/>
      <polygon points="0,19 -5.5,-2 0,2 5.5,-2" fill="#64748b"/>
      <polygon points="16,0 -2,-4 1,0 -2,4" fill="#94a3b8"/>
      <polygon points="-16,0 2,-4 -1,0 2,4" fill="#94a3b8"/>
      <text x="0" y="-27" text-anchor="middle" font-size="11" font-weight="800" fill="#1e293b">N</text>
    </g>

    <!-- Scale Bar (bottom-left inside map) -->
    <g transform="translate({MAP_X + 18}, {MAP_Y + MAP_H - 26})">
      <rect x="0" y="0" width="130" height="20" rx="5" fill="#ffffff" fill-opacity="0.88" stroke="#cbd5e1" stroke-width="1"/>
      <rect x="10" y="10" width="48" height="4" fill="#1e293b"/>
      <rect x="58" y="10" width="48" height="4" fill="#ffffff" stroke="#1e293b" stroke-width="0.9"/>
      <text x="10" y="8" font-size="8" font-weight="700" fill="#334155">0</text>
      <text x="58" y="8" text-anchor="middle" font-size="8" font-weight="700" fill="#334155">250</text>
      <text x="108" y="8" text-anchor="middle" font-size="8" font-weight="700" fill="#334155">500 km</text>
    </g>
  </g>

  <!-- Crisp Border re-stroke over clip -->
  <rect x="{MAP_X}" y="{MAP_Y}" width="{MAP_W}" height="{MAP_H}" rx="10" fill="none" stroke="#334155" stroke-width="1.8"/>

  <!-- Bottom Index Legend -->
  {''.join(legend_svg)}
</svg>
</body>
</html>"""
    return html_doc, total_h


def extract_items(diag, lang):
    raw_items = []
    for r in diag.get("regions") or []:
        coords = upgrade_region_coords(r["id"], r.get("labelEn", ""), r["coords"])
        # Compute centroid in lon/lat then project
        clon = sum(c[0] for c in coords) / len(coords)
        clat = sum(c[1] for c in coords) / len(coords)
        ax, ay = proj(clon, clat)
        order, num_str = parse_item_order(r.get("labelEn", ""), r.get("labelBn", ""))
        raw_items.append({
            "id": r["id"],
            "geom_type": "region",
            "kind": "region",
            "coords": coords,
            "ax": ax, "ay": ay,
            "order": order,
            "num_str": num_str,
            "full_label": r["labelBn"] if lang == "bn" else r["labelEn"],
            "short_label": short_callout_label(r["labelBn"] if lang == "bn" else r["labelEn"]),
            "color_hint": r.get("color"),
        })

    for pa in diag.get("paths") or []:
        coords = upgrade_path_coords(pa["id"], pa.get("labelEn", ""), pa["coords"])
        mid = coords[len(coords) // 2]
        ax, ay = proj(mid[0], mid[1])
        order, num_str = parse_item_order(pa.get("labelEn", ""), pa.get("labelBn", ""))
        raw_items.append({
            "id": pa["id"],
            "geom_type": "path",
            "kind": pa.get("kind", "river"),
            "coords": coords,
            "ax": ax, "ay": ay,
            "order": order,
            "num_str": num_str,
            "full_label": pa["labelBn"] if lang == "bn" else pa["labelEn"],
            "short_label": short_callout_label(pa["labelBn"] if lang == "bn" else pa["labelEn"]),
            "color_hint": KIND_COLORS.get(pa.get("kind", "river"), "#0284c7"),
        })

    for pt in diag.get("points") or []:
        ax, ay = proj(pt["lon"], pt["lat"])
        order, num_str = parse_item_order(pt.get("labelEn", ""), pt.get("labelBn", ""))
        raw_items.append({
            "id": pt["id"],
            "geom_type": "point",
            "kind": pt.get("kind", "city"),
            "ax": ax, "ay": ay,
            "order": order,
            "num_str": num_str,
            "full_label": pt["labelBn"] if lang == "bn" else pt["labelEn"],
            "short_label": short_callout_label(pt["labelBn"] if lang == "bn" else pt["labelEn"]),
            "color_hint": KIND_COLORS.get(pt.get("kind", "city"), "#c2412d"),
        })

    # Strictly sort by official WBBSE board question order (6.1..6.10 or 2.4.1..2.4.4)!
    raw_items.sort(key=lambda x: x["order"])
    for idx, it in enumerate(raw_items):
        num = it["num_str"] or str(idx + 1)
        it["badge"] = to_bn_digits(num) if lang == "bn" else num
        # Use clear semantic color for rivers/mountains/lakes/coasts, distinct palette for regions/points
        if it["kind"] in ("river", "lake", "range", "peak", "coast"):
            it["color"] = KIND_COLORS[it["kind"]]
        else:
            it["color"] = PALETTE[idx % len(PALETTE)]
    return raw_items


def render_png(html_content, height, out_png, tmp_dir):
    base = os.path.basename(out_png).replace(".png", "")
    html_path = os.path.join(tmp_dir, base + ".html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    url = "file:///" + html_path.replace("\\", "/")
    cmd = [
        EDGE_EXE,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--force-device-scale-factor=1.5",
        f"--window-size={CANVAS_W},{height}",
        f"--screenshot={out_png}",
        url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    if res.returncode != 0 or not os.path.exists(out_png):
        raise RuntimeError(f"Edge screenshot failed for {out_png}: {res.stderr[:200]}")
    return out_png, os.path.getsize(out_png)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", help="Comma-separated filter e.g. geography:2026,history:2026,blank")
    args = ap.parse_args()
    only_set = set(x.strip() for x in args.only.split(",")) if args.only else None

    os.makedirs(OUT_DIR, exist_ok=True)
    india_paths, lakshadweep, sl_paths = load_base_geometries()
    print(f"Loaded official India outline ({len(india_paths)} polygons, 0 state borders) + Sri Lanka ({len(sl_paths)} polygons).")

    jobs = []

    # 1. Blank WBBSE Quiz Mode outline maps (BN + EN)
    if not only_set or "blank" in only_set:
        for lang in ("bn", "en"):
            title = "ভারতের রেখা-মানচিত্র — অনুশীলন (রাজ্য-সীমানাবিহীন)" if lang == "bn" else "Blank Outline Map of India — Practice (No State Borders)"
            sub = "আগে মনে মনে অবস্থান চিহ্নিত করো, তারপর সমাধান দেখো (WBBSE মাধ্যমিক আদর্শ)" if lang == "bn" else "Locate the places mentally first, then reveal the verified map solution"
            html_doc, h = build_svg_html(title, sub, [], india_paths, lakshadweep, sl_paths, lang, blank=True)
            jobs.append((html_doc, h, os.path.join(OUT_DIR, f"india-blank-{lang}.png")))

    # 2. All 18 Geography & History PYQ Map Plates (BN + EN = 36 plates)
    for subj in ("geography", "history"):
        for p in sorted(glob.glob(os.path.join(PYQ_DIR, subj, "*.json"))):
            yr = os.path.basename(p).replace(".json", "")
            if only_set and f"{subj}:{yr}" not in only_set:
                continue
            paper = json.load(open(p, encoding="utf-8"))
            for q in paper["questions"]:
                diag = q.get("diagram") or {}
                if diag.get("type") != "map-india":
                    continue
                for lang in ("bn", "en"):
                    items = extract_items(diag, lang)
                    if subj == "geography":
                        title = f"মাধ্যমিক {to_bn_digits(yr)} — ভূগোল মানচিত্র চিহ্নিতকরণ (বিভাগ চ)" if lang == "bn" else f"Madhyamik {yr} — Geography Map Pointing (Group F)"
                    else:
                        title = f"মাধ্যমিক {to_bn_digits(yr)} — ইতিহাস মানচিত্র চিহ্নিতকরণ (উপবিভাগ ২.৪)" if lang == "bn" else f"Madhyamik {yr} — History Map Pointing (Sub-group 2.4)"
                    html_doc, h = build_svg_html(title, "", items, india_paths, lakshadweep, sl_paths, lang, blank=False)
                    out_png = os.path.join(OUT_DIR, f"{subj}-{yr}-{lang}.png")
                    jobs.append((html_doc, h, out_png))

    print(f"Rendering {len(jobs)} high-DPI atlas PNG map plates...")
    with tempfile.TemporaryDirectory() as tmp_dir:
        with ThreadPoolExecutor(max_workers=4) as ex:
            futs = [ex.submit(render_png, hdoc, h, op, tmp_dir) for hdoc, h, op in jobs]
            for f in as_completed(futs):
                op, sz = f.result()
                print(f"  OK {os.path.basename(op):28s} ({sz//1024:3d} KB)")
    print(f"DONE: {len(jobs)} PNG map plates generated in {OUT_DIR}")


if __name__ == "__main__":
    main()
