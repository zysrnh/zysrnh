"""
Praktikum Kecerdasan Buatan & Sistem Cerdas — Sesi 10
Implementasi Logika Samar (Fuzzy Logic): Sistem Inferensi Mamdani & Sugeno
Nama  : Zaki Yusron Hasyimmi
NIM   : 250414010
Kelas : 2IF01
"""

import json
import os
import numpy as np

try:
    import skfuzzy as fuzzy
    from skfuzzy import control as ctrl
    HAS_SKFUZZY = True
except ImportError:
    HAS_SKFUZZY = False


def trimf_np(x, abc):
    """Fungsi keanggotaan Segitiga (Triangular Membership Function) berbasis NumPy."""
    a, b, c = abc
    y = np.zeros_like(x, dtype=float)
    if b > a:
        mask1 = (x > a) & (x < b)
        y[mask1] = (x[mask1] - a) / (b - a)
    if c > b:
        mask2 = (x > b) & (x < c)
        y[mask2] = (c - x[mask2]) / (c - b)
    y[x == b] = 1.0
    return y


def trimf_point(val, abc):
    a, b, c = abc
    if val == b:
        return 1.0
    if val <= a or val >= c:
        return 0.0
    if val < b:
        return (val - a) / (b - a)
    return (c - val) / (c - b)


def defuzz_centroid(universe, aggregated):
    total_area = float(np.sum(aggregated))
    if total_area == 0.0:
        return 0.0
    return float(np.sum(universe * aggregated) / total_area)


# ==============================================================================
# LANGKAH 2: FUZZY MAMDANI — SISTEM PENENTU TIP RESTORAN OTOMATIS
# ==============================================================================
def run_mamdani_tip(pelayanan_val=6.5, makanan_val=8.0):
    if HAS_SKFUZZY:
        pelayanan = ctrl.Antecedent(np.arange(0, 11, 1), "pelayanan")
        makanan = ctrl.Antecedent(np.arange(0, 11, 1), "makanan")
        tip = ctrl.Consequent(np.arange(0, 26, 1), "tip")

        pelayanan.automf(3, names=["buruk", "sedang", "bagus"])
        makanan.automf(3, names=["buruk", "sedang", "bagus"])

        tip["sedikit"] = fuzzy.trimf(tip.universe, [0, 0, 13])
        tip["sedang"] = fuzzy.trimf(tip.universe, [0, 13, 25])
        tip["banyak"] = fuzzy.trimf(tip.universe, [13, 25, 25])

        rule1 = ctrl.Rule(pelayanan["buruk"] | makanan["buruk"], tip["sedikit"])
        rule2 = ctrl.Rule(pelayanan["sedang"], tip["sedang"])
        rule3 = ctrl.Rule(pelayanan["bagus"] | makanan["bagus"], tip["banyak"])

        tip_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])
        sim = ctrl.ControlSystemSimulation(tip_ctrl)
        sim.input["pelayanan"] = pelayanan_val
        sim.input["makanan"] = makanan_val
        sim.compute()
        return round(float(sim.output["tip"]), 2)

    # Implementasi NumPy Mamdani (identik dengan automf(3) & trimf)
    u_tip = np.arange(0, 26, 1, dtype=float)
    p_buruk = trimf_point(pelayanan_val, [0, 0, 5])
    p_sedang = trimf_point(pelayanan_val, [0, 5, 10])
    p_bagus = trimf_point(pelayanan_val, [5, 10, 10])

    m_buruk = trimf_point(makanan_val, [0, 0, 5])
    m_sedang = trimf_point(makanan_val, [0, 5, 10])
    m_bagus = trimf_point(makanan_val, [5, 10, 10])

    alpha1 = max(p_buruk, m_buruk)   # OR
    alpha2 = p_sedang
    alpha3 = max(p_bagus, m_bagus)   # OR

    out_sedikit = np.fmin(alpha1, trimf_np(u_tip, [0, 0, 13]))
    out_sedang = np.fmin(alpha2, trimf_np(u_tip, [0, 13, 25]))
    out_banyak = np.fmin(alpha3, trimf_np(u_tip, [13, 25, 25]))

    aggregated = np.fmax(out_sedikit, np.fmax(out_sedang, out_banyak))
    return round(defuzz_centroid(u_tip, aggregated), 2)


# ==============================================================================
# LANGKAH 3: FUZZY SUGENO ORDE-NOL — PENGATUR KECEPATAN KIPAS AC
# ==============================================================================
def sugeno_ac_controller(temp_crisp):
    mu_dingin = max(0, min(1, (24 - temp_crisp) / (24 - 18))) if temp_crisp <= 24 else 0
    mu_normal = (
        max(0, min((temp_crisp - 20) / (24 - 20), (28 - temp_crisp) / (28 - 24)))
        if 20 <= temp_crisp <= 28
        else 0
    )
    mu_panas = max(0, min(1, (temp_crisp - 24) / (32 - 24))) if temp_crisp >= 24 else 0

    z1, z2, z3 = 1000, 1500, 2500
    num = (mu_dingin * z1) + (mu_normal * z2) + (mu_panas * z3)
    den = mu_dingin + mu_normal + mu_panas
    z_out = num / den if den != 0 else 0
    return z_out, mu_dingin, mu_normal, mu_panas


# ==============================================================================
# POST-TEST CHALLENGE: PENGATUR DURASI MESIN CUCI OTOMATIS (FUZZY MAMDANI)
# ==============================================================================
def run_washing_machine_mamdani(kekotoran_val=75.0, muatan_val=6.5):
    u_kotor = np.arange(0, 101, 1, dtype=float)
    u_muatan = np.arange(0, 10.5, 0.5, dtype=float)
    u_durasi = np.arange(0, 61, 1, dtype=float)

    k_mf = {
        "rendah": [0, 0, 40],
        "sedang": [20, 50, 80],
        "tinggi": [60, 100, 100],
    }
    m_mf = {
        "sedikit": [0, 0, 4],
        "sedang": [3, 5, 7],
        "banyak": [6, 10, 10],
    }
    d_mf = {
        "cepat": [0, 0, 20],
        "normal": [15, 30, 45],
        "lama": [40, 60, 60],
    }

    # Derajat keanggotaan input crisp
    deg_k = {k: round(trimf_point(kekotoran_val, v), 4) for k, v in k_mf.items()}
    deg_m = {k: round(trimf_point(muatan_val, v), 4) for k, v in m_mf.items()}

    # 9 Aturan Fuzzy Mamdani (min-AND)
    rules_def = [
        ("R1", "rendah", "sedikit", "cepat"),
        ("R2", "rendah", "sedang", "cepat"),
        ("R3", "rendah", "banyak", "normal"),
        ("R4", "sedang", "sedikit", "cepat"),
        ("R5", "sedang", "sedang", "normal"),
        ("R6", "sedang", "banyak", "lama"),
        ("R7", "tinggi", "sedikit", "normal"),
        ("R8", "tinggi", "sedang", "lama"),
        ("R9", "tinggi", "banyak", "lama"),
    ]

    rules_eval = []
    aggregated = np.zeros_like(u_durasi)
    for code, k_lbl, m_lbl, d_lbl in rules_def:
        alpha = min(deg_k[k_lbl], deg_m[m_lbl])
        clipped = np.fmin(alpha, trimf_np(u_durasi, d_mf[d_lbl]))
        aggregated = np.fmax(aggregated, clipped)
        rules_eval.append({
            "code": code,
            "rule": f"IF Kekotoran {k_lbl.capitalize()} AND Muatan {m_lbl.capitalize()} THEN Durasi {d_lbl.capitalize()}",
            "alpha": round(alpha, 4),
            "output_set": d_lbl,
        })

    durasi_crisp = round(defuzz_centroid(u_durasi, aggregated), 2)

    return {
        "input": {"kekotoran": kekotoran_val, "muatan": muatan_val},
        "deg_kekotoran": deg_k,
        "deg_muatan": deg_m,
        "rules": rules_eval,
        "durasi_menit": durasi_crisp,
        "curves": {
            "u_kotor": u_kotor.tolist(),
            "k_rendah": trimf_np(u_kotor, k_mf["rendah"]).tolist(),
            "k_sedang": trimf_np(u_kotor, k_mf["sedang"]).tolist(),
            "k_tinggi": trimf_np(u_kotor, k_mf["tinggi"]).tolist(),
            "u_muatan": u_muatan.tolist(),
            "m_sedikit": trimf_np(u_muatan, m_mf["sedikit"]).tolist(),
            "m_sedang": trimf_np(u_muatan, m_mf["sedang"]).tolist(),
            "m_banyak": trimf_np(u_muatan, m_mf["banyak"]).tolist(),
            "u_durasi": u_durasi.tolist(),
            "d_cepat": trimf_np(u_durasi, d_mf["cepat"]).tolist(),
            "d_normal": trimf_np(u_durasi, d_mf["normal"]).tolist(),
            "d_lama": trimf_np(u_durasi, d_mf["lama"]).tolist(),
            "aggregated": aggregated.tolist(),
        },
    }


def main():
    out_dir = os.path.dirname(os.path.abspath(__file__))

    # Langkah 2: Mamdani Tip Restoran
    tip_out = run_mamdani_tip(6.5, 8.0)
    print("=== HASIL INFERENSI FUZZY MAMDANI (TIP RESTORAN) ===")
    print("Input Pelayanan : 6.5 / 10")
    print("Input Makanan   : 8.0 / 10")
    print(f"Rekomendasi Tip : {tip_out:.2f}%\n")

    # Langkah 3: Sugeno Kipas AC
    suhu_test = 29.5
    rpm_out, d, n, p = sugeno_ac_controller(suhu_test)
    print("=== HASIL INFERENSI FUZZY SUGENO (KIPAS AC) ===")
    print(f"Suhu Ruangan    : {suhu_test}°C")
    print(f"Derajat [D,N,P] : [{d:.2f}, {n:.2f}, {p:.2f}]")
    print(f"Kecepatan Kipas : {rpm_out:.1f} RPM\n")

    # Post-Test Challenge: Mesin Cuci Otomatis
    wash_res = run_washing_machine_mamdani(kekotoran_val=75.0, muatan_val=6.5)
    print("=== POST-TEST CHALLENGE: MESIN CUCI OTOMATIS (FUZZY MAMDANI) ===")
    print(f"Input Kekotoran : {wash_res['input']['kekotoran']}%")
    print(f"Input Muatan    : {wash_res['input']['muatan']} Kg")
    print(f"Derajat Kekotoran : {wash_res['deg_kekotoran']}")
    print(f"Derajat Muatan    : {wash_res['deg_muatan']}")
    print("Aturan Aktif (alpha > 0):")
    for r in wash_res["rules"]:
        if r["alpha"] > 0:
            print(f"  - {r['code']}: {r['rule']} -> alpha = {r['alpha']}")
    print(f"Rekomendasi Durasi Cuci (Centroid): {wash_res['durasi_menit']:.2f} Menit")

    payload = {
        "mamdani_tip": {"pelayanan": 6.5, "makanan": 8.0, "tip_pct": tip_out},
        "sugeno_ac": {
            "suhu": suhu_test,
            "derajat": {"dingin": round(d, 4), "normal": round(n, 4), "panas": round(p, 4)},
            "rpm": round(rpm_out, 1),
        },
        "washing_machine": wash_res,
    }
    with open(os.path.join(out_dir, "hasil_sesi10.json"), "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
