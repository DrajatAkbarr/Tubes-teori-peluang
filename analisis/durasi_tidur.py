import csv
from math import comb
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data" / "Sleep_health_and_lifestyle_dataset.csv"
n = 12

KELOMPOK = {
    "< 6,5 jam": lambda jam: jam < 6.5,
    "6,5-7,4 jam": lambda jam: 6.5 <= jam < 7.5,
    ">= 7,5 jam": lambda jam: jam >= 7.5,
}

with open(DATA, newline="", encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))

for nama, cocok in KELOMPOK.items():
    grup = [r for r in rows if cocok(float(r["Sleep Duration"]))]
    N = len(grup)
    K = sum(int(r["Quality of Sleep"]) >= 8 for r in grup)
    stres = sum(int(r["Stress Level"]) >= 7 for r in grup)
    p = K / N
    pmf = [comb(n, k) * p**k * (1 - p)**(n - k) for k in range(n + 1)]

    print(f"\n[{nama}] N={N} K={K} p={p:.4f}")
    print(f"Mean = {n * p:.2f}")
    print(f"P(X>=7) = {sum(pmf[7:]):.4f}")
    print(f"Stres tinggi = {stres} orang")