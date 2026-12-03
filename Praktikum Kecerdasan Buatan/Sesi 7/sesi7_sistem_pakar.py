"""
Praktikum Kecerdasan Buatan & Sistem Cerdas — Sesi 07
Implementasi Sistem Pakar: Forward Chaining & Backward Chaining
Nama  : Zaki Yusron Hasyimmi
NIM   : 250414010
Kelas : 2IF01
"""

import json
import os


# ==============================================================================
# LANGKAH 1: MESIN INFERENSI FORWARD CHAINING SEDERHANA
# ==============================================================================
def run_langkah1_forward():
    rules = [
        {"if": ["A", "B"], "then": "C"},
        {"if": ["C"], "then": "D"},
        {"if": ["D", "E"], "then": "F"},
    ]

    def forward_chaining(facts, rules_list):
        known_facts = set(facts)
        logs = []
        added_new_fact = True
        while added_new_fact:
            added_new_fact = False
            for rule in rules_list:
                if all(cond in known_facts for cond in rule["if"]) and rule["then"] not in known_facts:
                    known_facts.add(rule["then"])
                    msg = f"[FORWARD] Aturan Terpemicu: IF {rule['if']} THEN {rule['then']}"
                    logs.append(msg)
                    print(msg)
                    added_new_fact = True
        return known_facts, logs

    initial_facts = ["A", "B", "E"]
    print("=== SIMULASI FORWARD CHAINING ===")
    final_facts, logs = forward_chaining(initial_facts, rules)
    sorted_facts = sorted(list(final_facts))
    print("Fakta Akhir Terbentuk:", sorted_facts)
    return {"initial": initial_facts, "logs": logs, "final": sorted_facts}


# ==============================================================================
# LANGKAH 2: MESIN INFERENSI BACKWARD CHAINING (GOAL-DRIVEN)
# ==============================================================================
def run_langkah2_backward():
    knowledge_rules = {
        "C": [["A", "B"]],
        "D": [["C"]],
        "F": [["D", "E"]],
    }
    known_facts_db = {"A", "B", "E"}
    logs = []

    def backward_chaining(goal, rules, known_facts, visited=None):
        if visited is None:
            visited = set()
        if goal in known_facts:
            return True
        if goal not in rules:
            return False
        visited.add(goal)
        for subgoals in rules[goal]:
            if all(backward_chaining(sg, rules, known_facts, visited) for sg in subgoals):
                msg = f"[BACKWARD] Goal '{goal}' Terbukti dari Sub-goal: {subgoals}"
                logs.append(msg)
                print(msg)
                known_facts.add(goal)
                return True
        return False

    target_goal = "F"
    print("\n=== SIMULASI BACKWARD CHAINING ===")
    is_proven = backward_chaining(target_goal, knowledge_rules, set(known_facts_db))
    print(f"Apakah Goal '{target_goal}' Terbukti? :", is_proven)
    return {"goal": target_goal, "logs": logs, "proven": is_proven}


# ==============================================================================
# LANGKAH 3: SISTEM PAKAR DIAGNOSA KERUSAKAN JARINGAN KOMPUTER LPKIA
# ==============================================================================
class NetworkExpertSystem:
    def __init__(self, symptoms):
        self.symptoms = set(symptoms)

    def diagnose(self):
        if "no_ping_gateway" in self.symptoms and "cable_unplugged" in self.symptoms:
            return "DIAGNOSA: Kabel UTP Rusak / Lepas. Solusi: Pasang ulang atau ganti kabel LAN."
        elif "no_ping_gateway" in self.symptoms and "ip_169" in self.symptoms:
            return "DIAGNOSA: Gagal Layanan DHCP Server. Solusi: Restart service DHCP atau set IP Statis."
        elif "ping_ip_ok" in self.symptoms and "no_web_access" in self.symptoms:
            return "DIAGNOSA: Masalah Konfigurasi DNS. Solusi: Set DNS Google 8.8.8.8 atau 1.1.1.1."
        return "DIAGNOSA: Kerusakan tidak teridentifikasi. Perlu pemeriksaan teknisi fisik."


# ==============================================================================
# POST-TEST CHALLENGE: SISTEM PAKAR SELEKSI BEASISWA IDE LPKIA
# ==============================================================================
def extract_scholarship_facts(profile):
    facts = set()
    if profile["ipk"] >= 3.5:
        facts.add("IPK_MEMENUHI")
    if profile["penghasilan_ortu"] < 3000000:
        facts.add("OrangTua_KurangMampu")
    if profile["prestasi_akademik"]:
        facts.add("Prestasi_Akademik")
    if profile["organisasi_aktif"]:
        facts.add("Organisasi_Aktif")
    return facts


def scholarship_forward_chaining(facts):
    known = set(facts)
    trace = []

    # R1: IF IPK >= 3.5 AND OrangTua_KurangMampu THEN Layak_Ekonomi
    if "IPK_MEMENUHI" in known and "OrangTua_KurangMampu" in known:
        known.add("Layak_Ekonomi")
        trace.append("R1 Terpicu: IF IPK >= 3.5 AND OrangTua_KurangMampu THEN Layak_Ekonomi")

    # R2: IF IPK >= 3.5 AND (Prestasi_Akademik OR Organisasi_Aktif) THEN Layak_Prestasi
    if "IPK_MEMENUHI" in known and ("Prestasi_Akademik" in known or "Organisasi_Aktif" in known):
        known.add("Layak_Prestasi")
        trace.append("R2 Terpicu: IF IPK >= 3.5 AND (Prestasi_Akademik OR Organisasi_Aktif) THEN Layak_Prestasi")

    # R3: IF Layak_Ekonomi OR Layak_Prestasi THEN BEASISWA_DISETUJUI
    if "Layak_Ekonomi" in known or "Layak_Prestasi" in known:
        known.add("BEASISWA_DISETUJUI")
        trace.append("R3 Terpicu: IF Layak_Ekonomi OR Layak_Prestasi THEN BEASISWA_DISETUJUI")

    if not trace:
        trace.append("Tidak ada aturan produksi (R1/R2/R3) yang terpenuhi.")

    return ("BEASISWA_DISETUJUI" in known), sorted(list(known)), trace


def scholarship_backward_chaining(goal, known_facts):
    rules = {
        "BEASISWA_DISETUJUI": [["Layak_Ekonomi"], ["Layak_Prestasi"]],
        "Layak_Ekonomi": [["IPK_MEMENUHI", "OrangTua_KurangMampu"]],
        "Layak_Prestasi": [["IPK_MEMENUHI", "Prestasi_Akademik"], ["IPK_MEMENUHI", "Organisasi_Aktif"]],
    }
    trace = []

    def prove(target, visited=None):
        if visited is None:
            visited = set()
        if target in known_facts:
            trace.append(f"Fakta '{target}' ditemukan di Working Memory.")
            return True
        if target not in rules or target in visited:
            trace.append(f"Sub-goal '{target}' gagal dibuktikan.")
            return False
        visited.add(target)
        for subgoals in rules[target]:
            if all(prove(sg, visited.copy()) for sg in subgoals):
                trace.append(f"Goal '{target}' TERBUKTI melalui sub-goal {subgoals}.")
                return True
        return False

    proven = prove(goal)
    return proven, trace


def main():
    out_dir = os.path.dirname(os.path.abspath(__file__))

    res_l1 = run_langkah1_forward()
    res_l2 = run_langkah2_backward()

    print("\n=== DIAGNOSA KERUSAKAN JARINGAN ===")
    gejala_user = ["ping_ip_ok", "no_web_access"]
    expert = NetworkExpertSystem(gejala_user)
    diag_msg = expert.diagnose()
    print("Gejala Terdeteksi:", sorted(gejala_user))
    print(diag_msg)

    # 3 Profil Mahasiswa Uji Coba Beasiswa LPKIA
    profiles = [
        {
            "nama": "Mahasiswa A (Zaki Yusron Hasyimmi)",
            "ipk": 3.82,
            "penghasilan_ortu": 2500000,
            "prestasi_akademik": True,
            "organisasi_aktif": False,
        },
        {
            "nama": "Mahasiswa B (Bima Pratama)",
            "ipk": 3.65,
            "penghasilan_ortu": 5500000,
            "prestasi_akademik": False,
            "organisasi_aktif": True,
        },
        {
            "nama": "Mahasiswa C (Dimas Arya)",
            "ipk": 3.20,
            "penghasilan_ortu": 2200000,
            "prestasi_akademik": True,
            "organisasi_aktif": True,
        },
    ]

    print("\n=== POST-TEST: SELEKSI BEASISWA IDE LPKIA (3 PROFIL) ===")
    post_results = []
    for prof in profiles:
        facts = extract_scholarship_facts(prof)
        fc_ok, fc_facts, fc_trace = scholarship_forward_chaining(facts)
        bc_ok, bc_trace = scholarship_backward_chaining("BEASISWA_DISETUJUI", facts)

        print(f"\nProfil: {prof['nama']} (IPK={prof['ipk']}, Ortu=Rp{prof['penghasilan_ortu']:,})")
        print(f"  Fakta Awal      : {sorted(list(facts))}")
        print(f"  Forward Chaining: {'DISETUJUI' if fc_ok else 'DITOLAK'} | Trace: {fc_trace}")
        print(f"  Backward Chain. : Goal BEASISWA_DISETUJUI = {bc_ok}")

        post_results.append({
            "profile": prof,
            "initial_facts": sorted(list(facts)),
            "fc_approved": fc_ok,
            "fc_final_facts": fc_facts,
            "fc_trace": fc_trace,
            "bc_proven": bc_ok,
            "bc_trace": bc_trace,
        })

    payload = {
        "langkah1": res_l1,
        "langkah2": res_l2,
        "langkah3": {"gejala": sorted(gejala_user), "diagnosa": diag_msg},
        "post_test": post_results,
    }
    with open(os.path.join(out_dir, "hasil_sesi7.json"), "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
