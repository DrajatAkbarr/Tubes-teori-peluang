import csv
import math
import random
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data" / "Sleep_health_and_lifestyle_dataset.csv"
OUT = BASE / "analisis" / "hasil"
OUT.mkdir(exist_ok=True)

SKENARIO = {
    "skenario_1": {
        "anggota": "Drajat Akbar Dzakwan",
        "nama": "Gangguan tidur (Sleep Disorder bukan None)",
        "kolom": "Sleep Disorder",
        "sukses": lambda r: r["Sleep Disorder"].strip() != "None",
        "n": 10,
        "k0": 4, "k1": 3, "k2": 5, "k3": 3, "k4": 6,
    },
    "skenario_2": {
        "anggota": "Alan Dharma Saputra Setiawan",
        "nama": "Stres tinggi (Stress Level >= 7)",
        "kolom": "Stress Level",
        "sukses": lambda r: float(r["Stress Level"]) >= 7,
        "n": 8,
        "k0": 2, "k1": 2, "k2": 3, "k3": 2, "k4": 4,
    },
    "skenario_3": {
        "anggota": "Arya Tirafi",
        "nama": "Kualitas tidur baik (Quality of Sleep >= 8)",
        "kolom": "Quality of Sleep",
        "sukses": lambda r: float(r["Quality of Sleep"]) >= 8,
        "n": 12,
        "k0": 6, "k1": 4, "k2": 7, "k3": 4, "k4": 8,
    },
    "skenario_4": {
        "anggota": "Mikhael Yusak",
        "nama": "Aktivitas harian tinggi (Daily Steps >= 8000)",
        "kolom": "Daily Steps",
        "sukses": lambda r: float(r["Daily Steps"]) >= 8000,
        "n": 10,
        "k0": 4, "k1": 2, "k2": 5, "k3": 2, "k4": 5,
    },
}


def pmf_binomial(k, n, p):
    return math.comb(n, k) * p**k * (1 - p) ** (n - k)


def pmf_hiper(k, n, K, N):
    if k > K or n - k > N - K:
        return 0.0
    return math.comb(K, k) * math.comb(N - K, n - k) / math.comb(N, n)


def muat_data():
    with open(DATA, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def simulasi(n, p, ulang, seed):
    rng = random.Random(seed)
    hitung = [0] * (n + 1)
    for _ in range(ulang):
        x = sum(1 for _ in range(n) if rng.random() < p)
        hitung[x] += 1
    return [h / ulang for h in hitung]


def analisis(kode, cfg, rows):
    N = len(rows)
    K = sum(1 for r in rows if cfg["sukses"](r))
    p = K / N
    n = cfg["n"]
    pmf = [pmf_binomial(k, n, p) for k in range(n + 1)]
    cdf = []
    total = 0.0
    for v in pmf:
        total += v
        cdf.append(total)
    k0, k1, k2, k3, k4 = (cfg[x] for x in ("k0", "k1", "k2", "k3", "k4"))
    peristiwa = {
        f"P(X={k0})": pmf[k0],
        f"P(X<={k1})": cdf[k1],
        f"P(X>={k2})": 1 - cdf[k2 - 1],
        f"P({k3}<=X<={k4})": cdf[k4] - (cdf[k3 - 1] if k3 > 0 else 0.0),
        "P(X>=1)": 1 - pmf[0],
    }
    mean = n * p
    var = n * p * (1 - p)
    mean_tabel = sum(k * pmf[k] for k in range(n + 1))
    var_tabel = sum(k * k * pmf[k] for k in range(n + 1)) - mean_tabel**2
    hiper = [pmf_hiper(k, n, K, N) for k in range(n + 1)]
    sim = simulasi(n, p, 200000, 2026)
    return {
        "N": N, "K": K, "p": p, "n": n,
        "pmf": pmf, "cdf": cdf, "peristiwa": peristiwa,
        "mean": mean, "var": var, "sd": math.sqrt(var),
        "mean_tabel": mean_tabel, "var_tabel": var_tabel,
        "hiper": hiper, "sim": sim,
    }


def tulis_csv(kode, hasil):
    with open(OUT / f"{kode}_tabel_pmf.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["k", "P(X=k) binomial", "P(X<=k)", "P(X=k) hipergeometrik", "P(X=k) simulasi"])
        for k in range(hasil["n"] + 1):
            w.writerow([k, f"{hasil['pmf'][k]:.6f}", f"{hasil['cdf'][k]:.6f}",
                        f"{hasil['hiper'][k]:.6f}", f"{hasil['sim'][k]:.6f}"])


def gambar(kode, cfg, hasil):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return
    nomor = kode.split("_")[-1]
    n = hasil["n"]
    ks = list(range(n + 1))
    fig, ax = plt.subplots(figsize=(7, 4), dpi=200)
    ax.bar(ks, hasil["pmf"], color="#EE3237", width=0.7)
    for k in ks:
        ax.text(k, hasil["pmf"][k] + 0.004, f"{hasil['pmf'][k]:.3f}", ha="center", fontsize=7, color="#363435")
    ax.set_xticks(ks)
    ax.set_xlabel("k (banyak sukses)")
    ax.set_ylabel("P(X = k)")
    ax.set_title(f"Skenario {nomor}: X ~ Bin(n={n}, p={hasil['p']:.4f})", fontsize=10)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(BASE / "gambar" / f"{kode}_pmf.png")
    plt.close(fig)


def per_pekerjaan(rows, n=10):
    total = {}
    gangguan = {}
    for r in rows:
        job = r["Occupation"].strip()
        total[job] = total.get(job, 0) + 1
        if r["Sleep Disorder"].strip() != "None":
            gangguan[job] = gangguan.get(job, 0) + 1
    N = len(rows)
    K = sum(gangguan.values())
    assert sum(total.values()) == N
    urut = sorted(total, key=lambda j: gangguan.get(j, 0) / total[j], reverse=True)
    baris = [f"== Per pekerjaan | Sleep Disorder bukan None | keseluruhan {K}/{N} = {K / N:.4f}"]
    with open(OUT / "per_pekerjaan.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Pekerjaan", "Jumlah", "Gangguan tidur", "p", f"Modus Bin(n={n}, p)"])
        for j in urut:
            p = gangguan.get(j, 0) / total[j]
            pmf = [pmf_binomial(k, n, p) for k in range(n + 1)]
            modus = max(range(n + 1), key=lambda k: pmf[k])
            w.writerow([j, total[j], gangguan.get(j, 0), f"{p:.6f}", modus])
            baris.append(f"{j:<22}{gangguan.get(j, 0):>4}/{total[j]:<4}p={p:.4f}  modus(n={n})={modus}")
    baris.append("")
    return baris


def per_pekerjaan_s2(rows, n=8):
    total = {}
    stres = {}
    for r in rows:
        job = r["Occupation"].strip()
        total[job] = total.get(job, 0) + 1
        if float(r["Stress Level"]) >= 7:
            stres[job] = stres.get(job, 0) + 1
    N = len(rows)
    K = sum(stres.values())
    assert sum(total.values()) == N
    urut = sorted(total, key=lambda j: (-stres.get(j, 0) / total[j], j))
    baris = [f"== Per pekerjaan S2 | Stres tinggi (Stress Level >= 7) | keseluruhan {K}/{N} = {K / N:.4f}"]
    with open(OUT / "per_pekerjaan_s2.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Pekerjaan", "Jumlah", "Stres tinggi", "p", f"Modus Bin(n={n}, p)"])
        for j in urut:
            p = stres.get(j, 0) / total[j]
            pmf = [pmf_binomial(k, n, p) for k in range(n + 1)]
            modus = max(range(n + 1), key=lambda k: pmf[k])
            w.writerow([j, total[j], stres.get(j, 0), f"{p:.6f}", modus])
            baris.append(f"{j:<22}{stres.get(j, 0):>4}/{total[j]:<4}p={p:.4f}  modus(n={n})={modus}")
    baris.append("")
    return baris


def main():
    rows = muat_data()
    baris = []
    for kode, cfg in SKENARIO.items():
        nomor = kode.split("_")[-1]
        h = analisis(kode, cfg, rows)
        tulis_csv(kode, h)
        gambar(kode, cfg, h)
        assert abs(sum(h["pmf"]) - 1) < 1e-12
        assert abs(h["mean"] - h["mean_tabel"]) < 1e-9
        assert abs(h["var"] - h["var_tabel"]) < 1e-9
        baris.append(f"== Skenario {nomor} | {cfg['anggota']} | {cfg['nama']}")
        baris.append(f"N={h['N']}  K(sukses)={h['K']}  p=K/N={h['p']:.6f}  n={h['n']}")
        for nama, nilai in h["peristiwa"].items():
            baris.append(f"{nama} = {nilai:.6f}")
        baris.append(f"Mean = np = {h['mean']:.6f}   (dari tabel: {h['mean_tabel']:.6f})")
        baris.append(f"Variansi = np(1-p) = {h['var']:.6f}   (dari tabel: {h['var_tabel']:.6f})")
        baris.append(f"Simpangan baku = {h['sd']:.6f}")
        selisih = max(abs(h["pmf"][k] - h["hiper"][k]) for k in range(h["n"] + 1))
        baris.append(f"Selisih maks binomial vs hipergeometrik = {selisih:.6f}")
        selisih_sim = max(abs(h["pmf"][k] - h["sim"][k]) for k in range(h["n"] + 1))
        baris.append(f"Selisih maks binomial vs simulasi 200000x = {selisih_sim:.6f}")
        baris.append("")
    baris.extend(per_pekerjaan(rows))
    baris.extend(per_pekerjaan_s2(rows))
    teks = "\n".join(baris)
    (OUT / "ringkasan.txt").write_text(teks, encoding="utf-8")
    sys.stdout.write(teks + "\n")


if __name__ == "__main__":
    main()