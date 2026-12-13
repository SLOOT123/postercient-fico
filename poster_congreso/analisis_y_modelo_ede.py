"""
Análisis empírico y modelo estocástico acoplado (EDEs de Itô) para el póster:
"Sobredispersión y dinámica estocástica no lineal en sistemas respiratorios acoplados:
 transición de fase antes y después de la COVID-19"

Genera tablas limpias (deduplicadas por ubigeo-año-semana) y verifica el modelo EDE
mediante simulación Euler-Maruyama.
"""

import csv
import math
import os
import random
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_CSV = os.path.join(os.path.dirname(BASE_DIR), "datos_abiertos_vigilancia_iras_2000_2025.csv")

NUM_COLS = [
    "ira_no_neumonia",
    "neumonias_men5",
    "neumonias_60mas",
    "hospitalizados_men5",
    "hospitalizados_60mas",
    "defunciones_men5",
    "defunciones_60mas",
]


def pearson(x, y):
    n = len(x)
    if n < 2:
        return 0.0
    mx = sum(x) / n
    my = sum(y) / n
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a - mx) ** 2 for a in x))
    dy = math.sqrt(sum((b - my) ** 2 for b in y))
    return num / (dx * dy) if dx > 0 and dy > 0 else 0.0


def summary_stats(xs):
    n = len(xs)
    m = sum(xs) / n
    v = sum((x - m) ** 2 for x in xs) / n
    sd = math.sqrt(v)
    m3 = sum((x - m) ** 3 for x in xs) / n
    m4 = sum((x - m) ** 4 for x in xs) / n
    sk = m3 / (sd ** 3) if sd > 0 else 0.0
    ku = m4 / (v ** 2) - 3.0 if v > 0 else 0.0
    vmr = v / m if m > 0 else 0.0
    nb_k = (m * m) / (v - m) if v > m else float("inf")
    acf1 = pearson(xs[:-1], xs[1:])
    return {
        "mean": m, "std": sd, "var": v, "vmr": vmr,
        "nb_k": nb_k, "skew": sk, "kurt": ku, "acf1": acf1,
    }


def main():
    dist_week = defaultdict(lambda: [0] * 7)
    dist_dept = {}
    nat_weekly = defaultdict(lambda: [0] * 7)
    dept_weekly = defaultdict(lambda: defaultdict(lambda: [0] * 7))

    with open(RAW_CSV, "r", encoding="utf-8-sig", errors="replace", newline="") as f:
        reader = csv.reader(f, delimiter=";")
        header = next(reader)
        idx = {name: i for i, name in enumerate(header)}
        for row in reader:
            dep = row[idx["departamento"]].strip()
            ano = int(row[idx["ano"]].strip())
            sem = int(row[idx["semana"]].strip())
            ubi = row[idx["ubigeo"]].strip()
            if not (1 <= sem <= 52):
                continue
            vals = [int(row[idx[c]].strip()) for c in NUM_COLS]
            dist_dept[ubi] = dep
            dw = dist_week[(ubi, ano, sem)]
            nw = nat_weekly[(ano, sem)]
            dpw = dept_weekly[dep][(ano, sem)]
            for j, v in enumerate(vals):
                dw[j] += v
                nw[j] += v
                dpw[j] += v

    all_ubigeos = sorted(dist_dept.keys())
    depts = sorted(set(dist_dept.values()))

    # 1. Exportar serie nacional semanal (2000-2025, semanas 1-52)
    nat_out = os.path.join(BASE_DIR, "serie_nacional_semanal_2000_2025.csv")
    with open(nat_out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["t_idx", "ano", "semana", "regimen"] + NUM_COLS + ["ratio_n5_ira_pct", "ratio_n60_ira_pct"])
        t_idx = 0
        for y in range(2000, 2026):
            reg = "early_2000_2005" if y <= 2005 else ("pre_2006_2019" if y <= 2019 else ("covid_2020_2021" if y <= 2021 else "post_2022_2025"))
            for s in range(1, 53):
                t_idx += 1
                vals = nat_weekly[(y, s)]
                r5 = 100.0 * vals[1] / vals[0] if vals[0] > 0 else 0.0
                r60 = 100.0 * vals[2] / vals[0] if vals[0] > 0 else 0.0
                w.writerow([t_idx, y, s, reg] + vals + [round(r5, 4), round(r60, 4)])

    # 2. Exportar serie departamental semanal (2000-2025, semanas 1-52)
    dep_out = os.path.join(BASE_DIR, "serie_departamental_semanal_2000_2025.csv")
    with open(dep_out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["departamento", "ano", "semana"] + NUM_COLS)
        for d in depts:
            for y in range(2000, 2026):
                for s in range(1, 53):
                    w.writerow([d, y, s] + dept_weekly[d][(y, s)])

    # 3. Exportar metricas anuales de transicion (2006-2025)
    ann_out = os.path.join(BASE_DIR, "metricas_anuales_transicion_2006_2025.csv")
    with open(ann_out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow([
            "ano", "ira_mean", "ira_vmr", "ira_nb_k", "ira_acf1",
            "n5_mean", "n60_mean", "n5_ira_pct", "n60_ira_pct", "cfr60_pct",
            "mean_rho_25dept", "lambda1_norm_25dept",
        ])
        for y in range(2006, 2026):
            tl = [(y, s) for s in range(1, 53)]
            ira = [nat_weekly[t][0] for t in tl]
            n5 = [nat_weekly[t][1] for t in tl]
            n60 = [nat_weekly[t][2] for t in tl]
            d60 = [nat_weekly[t][6] for t in tl]
            st = summary_stats(ira)

            series_d = [[dept_weekly[d][t][0] for t in tl] for d in depts]
            C = [[0.0] * 25 for _ in range(25)]
            ps, pc = 0.0, 0
            for i in range(25):
                C[i][i] = 1.0
                for j in range(i + 1, 25):
                    r = pearson(series_d[i], series_d[j])
                    C[i][j] = C[j][i] = r
                    ps += r
                    pc += 1
            vec = [1.0 / math.sqrt(25)] * 25
            for _ in range(30):
                nv = [sum(C[i][j] * vec[j] for j in range(25)) for i in range(25)]
                norm = math.sqrt(sum(z * z for z in nv))
                vec = [z / norm for z in nv]
            lam1 = sum(vec[i] * sum(C[i][j] * vec[j] for j in range(25)) for i in range(25))

            w.writerow([
                y, round(st["mean"], 2), round(st["vmr"], 2), round(st["nb_k"], 3), round(st["acf1"], 4),
                round(sum(n5) / 52, 2), round(sum(n60) / 52, 2),
                round(100.0 * sum(n5) / sum(ira), 4), round(100.0 * sum(n60) / sum(ira), 4),
                round(100.0 * sum(d60) / max(1, sum(n60)), 3),
                round(ps / pc, 4), round(lam1 / 25, 4),
            ])

    # 4. Exportar datos de Ley de Taylor por distrito (Pre, COVID, Post)
    regimes = {
        "pre_2006_2019": [(y, s) for y in range(2006, 2020) for s in range(1, 53)],
        "covid_2020_2021": [(y, s) for y in range(2020, 2022) for s in range(1, 53)],
        "post_2022_2025": [(y, s) for y in range(2022, 2026) for s in range(1, 53)],
    }
    tay_out = os.path.join(BASE_DIR, "taylor_distrital_regimenes.csv")
    with open(tay_out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["regimen", "ubigeo", "departamento", "mean_ira", "var_ira", "mean_n5", "var_n5", "mean_n60", "var_n60"])
        for rname, tl in regimes.items():
            W = len(tl)
            s_u = {u: [0, 0, 0] for u in all_ubigeos}
            sq_u = {u: [0, 0, 0] for u in all_ubigeos}
            for y, s in tl:
                for u in all_ubigeos:
                    vals = dist_week.get((u, y, s))
                    if vals:
                        for j in range(3):
                            v = vals[j]
                            s_u[u][j] += v
                            sq_u[u][j] += v * v
            for u in all_ubigeos:
                m0, m1, m2 = [s_u[u][j] / W for j in range(3)]
                v0, v1, v2 = [(sq_u[u][j] / W) - (s_u[u][j] / W) ** 2 for j in range(3)]
                w.writerow([rname, u, dist_dept[u], round(m0, 5), round(v0, 5), round(m1, 5), round(v1, 5), round(m2, 5), round(v2, 5)])

    # 5. Simulacion Euler-Maruyama del modelo EDE acoplado (I, N1, N2) en 3 regimenes
    # dI  = [r_I(t)*I*(1 - I/K_I) - (alpha1 + alpha2)*I] dt + sigma_I * I^p_I dW1
    # dN1 = [alpha1*I - gamma1*N1] dt + sigma_1 * N1^p_1 dW2
    # dN2 = [alpha2*I - gamma2*N2] dt + sigma_2 * N2^p_2 dW3
    # (con r_I(t) = r0 * (1 + eps1*cos(2*pi*t/52 + phi1) + eps2*cos(4*pi*t/52 + phi2)))
    random.seed(42)
    dt = 0.05  # 20 subpasos por semana
    steps_per_week = int(round(1.0 / dt))

    def simulate_regime(weeks, I_eq, a1, a2, sigma_I, p_I, sigma_1, p_1, sigma_2, p_2, eps1=0.22, eps2=0.10):
        gamma1, gamma2 = 0.70, 0.55
        r0 = 0.45
        K_I = I_eq / (1.0 - (a1 + a2) / r0)
        I, N1, N2 = I_eq, (a1 / gamma1) * I_eq, (a2 / gamma2) * I_eq
        out_I, out_N1, out_N2 = [], [], []
        # Burn-in 104 semanas
        total_weeks = weeks + 104
        for wk in range(total_weeks):
            for sub in range(steps_per_week):
                t = wk + sub * dt
                r_t = r0 * (1.0 + eps1 * math.cos(2 * math.pi * (t - 20) / 52.0) + eps2 * math.cos(4 * math.pi * (t - 20) / 52.0))
                dW1 = random.gauss(0.0, math.sqrt(dt))
                dW2 = random.gauss(0.0, math.sqrt(dt))
                dW3 = random.gauss(0.0, math.sqrt(dt))
                dI = (r_t * I * (1.0 - I / K_I) - (a1 + a2) * I) * dt + sigma_I * (max(I, 1.0) ** p_I) * dW1
                dN1 = (a1 * I - gamma1 * N1) * dt + sigma_1 * (max(N1, 1.0) ** p_1) * dW2
                dN2 = (a2 * I - gamma2 * N2) * dt + sigma_2 * (max(N2, 1.0) ** p_2) * dW3
                I = max(1.0, I + dI)
                N1 = max(1.0, N1 + dN1)
                N2 = max(1.0, N2 + dN2)
            if wk >= 104:
                out_I.append(I)
                out_N1.append(N1)
                out_N2.append(N2)
        return out_I, out_N1, out_N2

    print("=== VALIDACION SIMULACION EULER-MARUYAMA DEL MODELO EDE ACOPLADO ===")
    configs = [
        ("pre_2006_2019",   728, 58685.0, 0.0076, 0.0020, 0.38, 0.79, 0.20, 0.89, 1.40, 0.53),
        ("covid_2020_2021", 104, 15580.0, 0.0073, 0.0188, 1.40, 0.83, 0.75, 0.66, 2.20, 0.62),
        ("post_2022_2025",  208, 38359.0, 0.0099, 0.0097, 0.35, 0.83, 0.65, 0.66, 0.75, 0.62),
    ]
    sim_out = os.path.join(BASE_DIR, "simulacion_ede_regimenes.csv")
    with open(sim_out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["regimen", "semana_sim", "I_sim", "N1_sim", "N2_sim"])
        for name, n_wk, I_eq, a1, a2, sI, pI, s1, p1, s2, p2 in configs:
            s_I, s_N1, s_N2 = simulate_regime(n_wk, I_eq, a1, a2, sI, pI, s1, p1, s2, p2)
            for idx_w, (vi, v1, v2) in enumerate(zip(s_I, s_N1, s_N2), start=1):
                w.writerow([name, idx_w, round(vi, 2), round(v1, 2), round(v2, 2)])
            stI = summary_stats(s_I)
            st1 = summary_stats(s_N1)
            st2 = summary_stats(s_N2)
            print(f"{name:16s} | I: mean={stI['mean']:7.0f}, VMR={stI['vmr']:6.0f}, NB_k={stI['nb_k']:5.2f}, ACF1={stI['acf1']:.3f} | N1: mean={st1['mean']:5.1f}, VMR={st1['vmr']:5.1f} | N2: mean={st2['mean']:5.1f}, VMR={st2['vmr']:5.1f}")

    print("Archivos generados en:", BASE_DIR)


if __name__ == "__main__":
    main()
