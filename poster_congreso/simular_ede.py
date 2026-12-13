"""
Calibracion rapida de Kramers-Moyal y simulacion Euler-Maruyama del sistema EDE acoplado
usando la serie nacional limpia (poster_congreso/serie_nacional_semanal_2000_2025.csv).
Ejecucion instantanea (< 1 segundo).
"""

import csv
import math
import os
import random

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NAT_CSV = os.path.join(BASE_DIR, "serie_nacional_semanal_2000_2025.csv")
SIM_CSV = os.path.join(BASE_DIR, "simulacion_ede_regimenes.csv")


def pearson(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a - mx) ** 2 for a in x))
    dy = math.sqrt(sum((b - my) ** 2 for b in y))
    return num / (dx * dy) if dx > 0 and dy > 0 else 0.0


def stats(xs):
    n = len(xs)
    m = sum(xs) / n
    v = sum((x - m) ** 2 for x in xs) / n
    vmr = v / m
    nb_k = (m * m) / (v - m) if v > m else float("inf")
    acf1 = pearson(xs[:-1], xs[1:])
    return m, vmr, nb_k, acf1


def estimate_sigma(xs, p):
    d2 = [(xs[i + 1] - xs[i]) ** 2 for i in range(len(xs) - 1)]
    xp = [max(xs[i], 1.0) ** (2 * p) for i in range(len(xs) - 1)]
    return math.sqrt(sum(d2) / sum(xp))


def simulate_regime(weeks, I_eq, a1, a2, r0, sI, pI, s1, p1, s2, p2, eps1, eps2, dt=0.05):
    g1, g2 = 0.35, 0.30
    K = I_eq / (1.0 - (a1 + a2) / r0)
    I, N1, N2 = I_eq, (a1 / g1) * I_eq, (a2 / g2) * I_eq
    spw = int(round(1.0 / dt))
    oI, o1, o2 = [], [], []
    for wk in range(weeks + 104):
        for sub in range(spw):
            t = wk + sub * dt
            rt = r0 * (
                1.0
                + eps1 * math.cos(2 * math.pi * (t - 20) / 52.0)
                + eps2 * math.cos(4 * math.pi * (t - 20) / 52.0)
            )
            dW1 = random.gauss(0.0, math.sqrt(dt))
            dW2 = random.gauss(0.0, math.sqrt(dt))
            dW3 = random.gauss(0.0, math.sqrt(dt))
            I = max(1.0, I + (rt * I * (1.0 - I / K) - (a1 + a2) * I) * dt + sI * (I ** pI) * dW1)
            N1 = max(1.0, N1 + (a1 * I - g1 * N1) * dt + s1 * (N1 ** p1) * dW2)
            N2 = max(1.0, N2 + (a2 * I - g2 * N2) * dt + s2 * (N2 ** p2) * dW3)
        if wk >= 104:
            oI.append(I)
            o1.append(N1)
            o2.append(N2)
    return oI, o1, o2


def main():
    with open(NAT_CSV, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    p_I, p_1, p_2 = 0.83, 0.66, 0.62
    reg_cfg = [
        ("pre_2006_2019",   0.0038, 0.0011, 0.14, 0.38, 0.16),
        ("covid_2020_2021", 0.0036, 0.0103, 0.11, 0.30, 0.10),
        ("post_2022_2025",  0.0049, 0.0053, 0.14, 0.36, 0.15),
    ]

    random.seed(42)
    with open(SIM_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["regimen", "semana_sim", "I_sim", "N1_sim", "N2_sim"])
        for reg, a1, a2, r0, eps1, eps2 in reg_cfg:
            sub = [r for r in rows if r["regimen"] == reg]
            xs_I = [float(r["ira_no_neumonia"]) for r in sub]
            xs_1 = [float(r["neumonias_men5"]) for r in sub]
            xs_2 = [float(r["neumonias_60mas"]) for r in sub]
            sI = estimate_sigma(xs_I, p_I)
            s1 = estimate_sigma(xs_1, p_1)
            s2 = estimate_sigma(xs_2, p_2)
            I_eq = sum(xs_I) / len(xs_I)

            oI, o1, o2 = simulate_regime(len(sub), I_eq, a1, a2, r0, sI, p_I, s1, p_1, s2, p_2, eps1, eps2)
            for idx_w, (vi, v1, v2) in enumerate(zip(oI, o1, o2), start=1):
                w.writerow([reg, idx_w, round(vi, 2), round(v1, 2), round(v2, 2)])

            mI, vI, kI, aI = stats(oI)
            m1, v1, k1, a1s = stats(o1)
            m2, v2, k2, a2s = stats(o2)
            print(f"{reg:16s} | sigma=({sI:.3f}, {s1:.3f}, {s2:.3f}) | I_sim: mean={mI:7.0f}, VMR={vI:6.0f}, k={kI:5.2f}, ACF1={aI:.3f} | N1_sim: mean={m1:5.1f} | N2_sim: mean={m2:5.1f}")


if __name__ == "__main__":
    main()
