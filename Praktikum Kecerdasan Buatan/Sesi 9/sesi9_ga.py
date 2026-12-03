"""
Praktikum Kecerdasan Buatan & Sistem Cerdas — Sesi 09
Implementasi Algoritma Genetika (GA) Word Matching & Parameter Tuning
Nama  : Zaki Yusron Hasyimmi
NIM   : 250414010
Kelas : 2IF01
"""

import json
import os
import random
import time

try:
    import matplotlib.pyplot as plt
    HAS_MPL = True
except ImportError:
    plt = None
    HAS_MPL = False

GENES = '''abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ 1234567890, .-;:_!"#%&/()=?@${[]}'''


class Individual:
    def __init__(self, chromosome, target, mate_split=0.90):
        self.chromosome = chromosome
        self.target = target
        self.mate_split = mate_split
        self.fitness = self.cal_fitness()

    @classmethod
    def mutated_genes(cls):
        return random.choice(GENES)

    @classmethod
    def create_gnome(cls, target):
        return [cls.mutated_genes() for _ in range(len(target))]

    def cal_fitness(self):
        return sum(1 for gs, gt in zip(self.chromosome, self.target) if gs != gt)

    def mate(self, parent2):
        child_chromosome = []
        half_split = self.mate_split / 2.0
        for gp1, gp2 in zip(self.chromosome, parent2.chromosome):
            prob = random.random()
            if prob < half_split:
                child_chromosome.append(gp1)
            elif prob < self.mate_split:
                child_chromosome.append(gp2)
            else:
                child_chromosome.append(self.mutated_genes())
        return Individual(child_chromosome, self.target, self.mate_split)


def run_ga(target, population_size=500, mate_split=0.90, max_generations=2500, seed=42, log_sample=False):
    random.seed(seed)
    start_time = time.perf_counter()

    generation = 1
    population = [
        Individual(Individual.create_gnome(target), target, mate_split)
        for _ in range(population_size)
    ]

    history = []
    sample_logs = []
    converged = False

    while generation <= max_generations:
        population = sorted(population, key=lambda x: x.fitness)
        best = population[0]
        history.append(best.fitness)

        if log_sample and (generation == 1 or generation % 10 == 0 or best.fitness <= 0):
            sample_logs.append(
                f"Generasi: {generation:<4} | String Terbaik: {''.join(best.chromosome)} | Fitness: {best.fitness}"
            )

        if best.fitness <= 0:
            converged = True
            break

        new_generation = []
        # Elitism: 10% populasi terbaik
        s_elite = max(1, int((10 * population_size) / 100))
        new_generation.extend(population[:s_elite])

        # 90% keturunan baru dari 50% populasi teratas (maks 50 individu teratas)
        s_child = population_size - s_elite
        top_pool_size = max(2, min(50, max(2, population_size // 2)))
        top_pool = population[:top_pool_size]

        for _ in range(s_child):
            parent1 = random.choice(top_pool)
            parent2 = random.choice(top_pool)
            child = parent1.mate(parent2)
            new_generation.append(child)

        population = new_generation
        generation += 1

    elapsed = time.perf_counter() - start_time
    final_best = sorted(population, key=lambda x: x.fitness)[0]

    return {
        "target": target,
        "population_size": population_size,
        "mutation_rate_pct": round((1.0 - mate_split) * 100),
        "mate_split": mate_split,
        "converged": converged,
        "generations": generation if converged else max_generations,
        "best_fitness": final_best.fitness,
        "best_string": "".join(final_best.chromosome),
        "elapsed_sec": round(elapsed, 4),
        "history": history,
        "sample_logs": sample_logs,
    }


def main():
    out_dir = os.path.dirname(os.path.abspath(__file__))

    # 1. Praktikum Dasar (Langkah 1-3): TARGET = "GENETIKA"
    base_res = run_ga("GENETIKA", population_size=500, mate_split=0.90, log_sample=True)
    print("=== PRAKTIKUM LANGKAH 1-3: TARGET = 'GENETIKA' ===")
    for line in base_res["sample_logs"]:
        print(line)
    print(f"SUKSES! Target 'GENETIKA' ditemukan pada Generasi ke-{base_res['generations']} ({base_res['elapsed_sec']} dtk)\n")

    # 2. Post-Test No. 1-2: TARGET = Nama Lengkap Mahasiswa
    target_nama = "ZAKI YUSRON HASYIMMI"
    nama_res = run_ga(target_nama, population_size=500, mate_split=0.90, log_sample=True)
    print(f"=== POST-TEST: TARGET = '{target_nama}' (Pop=500, Mutasi=10%) ===")
    for line in nama_res["sample_logs"][:12]:
        print(line)
    if len(nama_res["sample_logs"]) > 12:
        print("...")
        for line in nama_res["sample_logs"][-3:]:
            print(line)
    print(f"Hasil Akhir: '{nama_res['best_string']}' | Generasi: {nama_res['generations']} | Waktu: {nama_res['elapsed_sec']} dtk\n")

    # 3. Eksperimen Ukuran Populasi (10, 50, 500, 1000, 5000)
    pop_sizes = [10, 50, 500, 1000, 5000]
    pop_results = []
    print("=== EKSPERIMEN UKURAN POPULASI (Mutasi = 10%) ===")
    for p in pop_sizes:
        res = run_ga(target_nama, population_size=p, mate_split=0.90, max_generations=1500)
        pop_results.append(res)
        status = f"Konvergen gen-{res['generations']}" if res["converged"] else f"Belum konvergen (best fitness={res['best_fitness']})"
        print(f"Pop={p:<5} | {status} | Waktu={res['elapsed_sec']} dtk | Best='{res['best_string']}'")

    # 4. Eksperimen Probabilitas Mutasi (1%, 10%, 50%)
    mut_configs = [("1% (0.99)", 0.99), ("10% (0.90)", 0.90), ("50% (0.50)", 0.50)]
    mut_results = []
    print("\n=== EKSPERIMEN PROBABILITAS MUTASI (Populasi = 500) ===")
    for label, split in mut_configs:
        res = run_ga(target_nama, population_size=500, mate_split=split, max_generations=1500)
        res["label"] = label
        mut_results.append(res)
        status = f"Konvergen gen-{res['generations']}" if res["converged"] else f"Belum konvergen (best fitness={res['best_fitness']})"
        print(f"Mutasi={label:<10} | {status} | Waktu={res['elapsed_sec']} dtk | Best='{res['best_string']}'")

    # 5. Grafik Perbandingan Tren Penurunan Nilai Fitness (Clean Monochrome)
    if HAS_MPL and plt is not None:
        plt.rcParams["font.family"] = "DejaVu Sans"

        # Grafik A: Variasi Ukuran Populasi
        fig, ax = plt.subplots(figsize=(8.2, 4.2), dpi=180)
        styles = [
            {"color": "#9CA3AF", "ls": ":", "lw": 1.6},
            {"color": "#6B7280", "ls": "--", "lw": 1.6},
            {"color": "#111827", "ls": "-", "lw": 2.1},
            {"color": "#374151", "ls": "-.", "lw": 1.8},
            {"color": "#000000", "ls": "-", "lw": 1.4},
        ]
        for res, st in zip(pop_results, styles):
            gens = list(range(1, len(res["history"]) + 1))
            ax.plot(
                gens[:250],
                res["history"][:250],
                label=f"Pop={res['population_size']} (Gen {res['generations']})",
                color=st["color"],
                linestyle=st["ls"],
                linewidth=st["lw"],
            )
        ax.set_title("Tren Penurunan Fitness — Variasi Ukuran Populasi", fontsize=11, fontweight="bold", color="#111827")
        ax.set_xlabel("Generasi", fontsize=9.5, color="#374151")
        ax.set_ylabel("Nilai Fitness (Jumlah Karakter Salah)", fontsize=9.5, color="#374151")
        ax.grid(True, linestyle=":", linewidth=0.6, color="#D1D5DB")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.legend(frameon=True, facecolor="#FFFFFF", edgecolor="#E5E7EB", fontsize=8)
        fig.tight_layout()
        fig.savefig(os.path.join(out_dir, "grafik_populasi.png"))
        plt.close(fig)

        # Grafik B: Variasi Probabilitas Mutasi
        fig, ax = plt.subplots(figsize=(8.2, 4.2), dpi=180)
        mut_styles = [
            {"color": "#6B7280", "ls": "--", "lw": 1.8},
            {"color": "#111827", "ls": "-", "lw": 2.2},
            {"color": "#9CA3AF", "ls": ":", "lw": 1.8},
        ]
        for res, st in zip(mut_results, mut_styles):
            gens = list(range(1, len(res["history"]) + 1))
            ax.plot(
                gens[:300],
                res["history"][:300],
                label=f"Mutasi {res['label']} (Gen {res['generations']})",
                color=st["color"],
                linestyle=st["ls"],
                linewidth=st["lw"],
            )
        ax.set_title("Tren Penurunan Fitness — Variasi Probabilitas Mutasi (Pop=500)", fontsize=11, fontweight="bold", color="#111827")
        ax.set_xlabel("Generasi", fontsize=9.5, color="#374151")
        ax.set_ylabel("Nilai Fitness (Jumlah Karakter Salah)", fontsize=9.5, color="#374151")
        ax.grid(True, linestyle=":", linewidth=0.6, color="#D1D5DB")
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.legend(frameon=True, facecolor="#FFFFFF", edgecolor="#E5E7EB", fontsize=8)
        fig.tight_layout()
        fig.savefig(os.path.join(out_dir, "grafik_mutasi.png"))
        plt.close(fig)

    # Simpan ringkasan JSON untuk generator laporan PDF (termasuk history grafik)
    summary_payload = {
        "base_res": base_res,
        "nama_res": nama_res,
        "pop_results": pop_results,
        "mut_results": mut_results,
    }
    with open(os.path.join(out_dir, "hasil_sesi9.json"), "w", encoding="utf-8") as f:
        json.dump(summary_payload, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
