"""
Generador de póster científico A0 (841mm x 1189mm) con estructura académica completa:
1. Contexto | 2. Problemática | 3. Propuesta | 4. Aporte del Autor | 5. Modelo Matemático |
6. Herramientas y Resolución | 7. Resultados Gráficos | 8. Conclusiones e Interpretación | 9. Referencias
Produce: poster_congreso/poster_A0.html
"""

import csv
import math
import os
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NAT_CSV = os.path.join(BASE_DIR, "serie_nacional_semanal_2000_2025.csv")
DEP_CSV = os.path.join(BASE_DIR, "serie_departamental_semanal_2000_2025.csv")
ANN_CSV = os.path.join(BASE_DIR, "metricas_anuales_transicion_2006_2025.csv")
TAY_CSV = os.path.join(BASE_DIR, "taylor_distrital_regimenes.csv")
SIM_CSV = os.path.join(BASE_DIR, "simulacion_ede_regimenes.csv")
OUT_HTML = os.path.join(BASE_DIR, "poster_A0.html")


def read_csv(path):
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def lin_map(v, vmin, vmax, p0, p1):
    if vmax == vmin:
        return 0.5 * (p0 + p1)
    return p0 + (v - vmin) / (vmax - vmin) * (p1 - p0)


def fmt_k(v):
    if abs(v) >= 1000:
        return f"{v/1000:.0f}k"
    return f"{v:.0f}"


def svg_pipeline_herramientas():
    """Visual 4-step workflow diagram: Tools & How we solve the problem."""
    return """<svg viewBox="0 0 720 155" preserveAspectRatio="xMidYMid meet" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Arial, sans-serif">
  <defs>
    <marker id="arrP" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e3a8a"/>
    </marker>
  </defs>
  <!-- Step 1 -->
  <rect x="6" y="12" width="160" height="130" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
  <rect x="6" y="12" width="160" height="28" rx="8" fill="#1e3a8a"/>
  <text x="86" y="31" text-anchor="middle" font-size="13" font-weight="800" fill="white">1. Depuración (Python)</text>
  <text x="86" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">2.34M registros MINSA</text>
  <text x="86" y="80" text-anchor="middle" font-size="11.5" fill="#334155">Agrega 164,900 dup.</text>
  <text x="86" y="98" text-anchor="middle" font-size="11.5" fill="#334155">por UBIGEO–sem.</text>
  <text x="86" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8">1,891 distritos limpios</text>

  <line x1="168" y1="77" x2="184" y2="77" stroke="#1e3a8a" stroke-width="2.5" marker-end="url(#arrP)"/>

  <!-- Step 2 -->
  <rect x="188" y="12" width="160" height="130" rx="10" fill="#f0fdf4" stroke="#059669" stroke-width="2"/>
  <rect x="188" y="12" width="160" height="28" rx="8" fill="#047857"/>
  <text x="268" y="31" text-anchor="middle" font-size="13" font-weight="800" fill="white">2. Espectro y Taylor</text>
  <text x="268" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">DFT + OLS Log–Log</text>
  <text x="268" y="80" text-anchor="middle" font-size="11.5" fill="#334155">Extrae forzado 52s+26s</text>
  <text x="268" y="98" text-anchor="middle" font-size="11.5" fill="#334155">y prueba σ² = a·μᵇ</text>
  <text x="268" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#047857">Descarta Poisson (b≈1.42)</text>

  <line x1="350" y1="77" x2="366" y2="77" stroke="#1e3a8a" stroke-width="2.5" marker-end="url(#arrP)"/>

  <!-- Step 3 -->
  <rect x="370" y="12" width="160" height="130" rx="10" fill="#faf5ff" stroke="#7c3aed" stroke-width="2"/>
  <rect x="370" y="12" width="160" height="28" rx="8" fill="#6d28d9"/>
  <text x="450" y="31" text-anchor="middle" font-size="13" font-weight="800" fill="white">3. Kramers–Moyal &amp; Red</text>
  <text x="450" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">M₂(x) &amp; Matriz 25×25</text>
  <text x="450" y="80" text-anchor="middle" font-size="11.5" fill="#334155">Estima p=γ/2, σ̂_k y</text>
  <text x="450" y="98" text-anchor="middle" font-size="11.5" fill="#334155">autovalor λ₁/25</text>
  <text x="450" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#6d28d9">Identifica salto 2020</text>

  <line x1="532" y1="77" x2="548" y2="77" stroke="#1e3a8a" stroke-width="2.5" marker-end="url(#arrP)"/>

  <!-- Step 4 -->
  <rect x="552" y="12" width="162" height="130" rx="10" fill="#fef2f2" stroke="#dc2626" stroke-width="2"/>
  <rect x="552" y="12" width="162" height="28" rx="8" fill="#b91c1c"/>
  <text x="633" y="31" text-anchor="middle" font-size="13" font-weight="800" fill="white">4. Euler–Maruyama</text>
  <text x="633" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">Integración EDE Itô</text>
  <text x="633" y="80" text-anchor="middle" font-size="11.5" fill="#334155">Δt = 0.05 sem., 3 reg.</text>
  <text x="633" y="98" text-anchor="middle" font-size="11.5" fill="#334155">Valida VMR, k_I, ACF₁</text>
  <text x="633" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="#b91c1c">Reproduce N₂ &gt; N₁</text>
</svg>"""


def svg_timeseries_national(nat_rows):
    """Panel: 2000-2025 Weekly Series (Top: IRA, Bottom: N1 vs N2) with regime shading."""
    W, H = 1480, 440
    L, R = 95, 30
    T1, B1 = 30, 205
    T2, B2 = 238, 405
    n = len(nat_rows)

    iras = [float(r["ira_no_neumonia"]) for r in nat_rows]
    n5s = [float(r["neumonias_men5"]) for r in nat_rows]
    n60s = [float(r["neumonias_60mas"]) for r in nat_rows]

    ma_ira = []
    for i in range(n):
        lo = max(0, i - 25)
        hi = min(n, i + 27)
        ma_ira.append(sum(iras[lo:hi]) / (hi - lo))

    bands = [
        (0, 311, "#f1f5f9", "2000–05 (Solo <5)"),
        (311, 1039, "#eef6ff", "Pre-COVID (2006–19)"),
        (1039, 1143, "#fee2e2", "COVID (2020–21)"),
        (1143, n - 1, "#ecfdf5", "Post-COVID (2022–25)"),
    ]

    parts = [f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Arial, sans-serif">']

    for i0, i1, col, label in bands:
        x0 = lin_map(i0, 0, n - 1, L, W - R)
        x1 = lin_map(i1, 0, n - 1, L, W - R)
        parts.append(f'<rect x="{x0:.1f}" y="{T1}" width="{x1-x0:.1f}" height="{B1-T1}" fill="{col}"/>')
        parts.append(f'<rect x="{x0:.1f}" y="{T2}" width="{x1-x0:.1f}" height="{B2-T2}" fill="{col}"/>')
        xm = 0.5 * (x0 + x1)
        parts.append(f'<text x="{xm:.1f}" y="{T1+17}" text-anchor="middle" font-size="14" font-weight="700" fill="#334155">{label}</text>')

    ymax1 = 105000.0
    for yv in [0, 25000, 50000, 75000, 100000]:
        yp = lin_map(yv, 0, ymax1, B1, T1)
        parts.append(f'<line x1="{L}" y1="{yp:.1f}" x2="{W-R}" y2="{yp:.1f}" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4,4"/>')
        parts.append(f'<text x="{L-10}" y="{yp+5:.1f}" text-anchor="end" font-size="14" fill="#475569">{fmt_k(yv)}</text>')

    ymax2 = 2200.0
    for yv in [0, 500, 1000, 1500, 2000]:
        yp = lin_map(yv, 0, ymax2, B2, T2)
        parts.append(f'<line x1="{L}" y1="{yp:.1f}" x2="{W-R}" y2="{yp:.1f}" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="4,4"/>')
        parts.append(f'<text x="{L-10}" y="{yp+5:.1f}" text-anchor="end" font-size="14" fill="#475569">{yv}</text>')

    for yr in range(2000, 2026, 2):
        idx = (yr - 2000) * 52
        xp = lin_map(idx, 0, n - 1, L, W - R)
        parts.append(f'<line x1="{xp:.1f}" y1="{T1}" x2="{xp:.1f}" y2="{B2}" stroke="#e2e8f0" stroke-width="1"/>')
        parts.append(f'<text x="{xp:.1f}" y="{B2+21}" text-anchor="middle" font-size="14" font-weight="600" fill="#334155">{yr}</text>')

    pts_ira = " ".join(f"{lin_map(i, 0, n-1, L, W-R):.1f},{lin_map(v, 0, ymax1, B1, T1):.1f}" for i, v in enumerate(iras))
    pts_ma = " ".join(f"{lin_map(i, 0, n-1, L, W-R):.1f},{lin_map(v, 0, ymax1, B1, T1):.1f}" for i, v in enumerate(ma_ira))
    parts.append(f'<polyline fill="none" stroke="#3b82f6" stroke-opacity="0.55" stroke-width="1.5" points="{pts_ira}"/>')
    parts.append(f'<polyline fill="none" stroke="#1e3a8a" stroke-width="3.0" points="{pts_ma}"/>')

    pts_n5 = " ".join(f"{lin_map(i, 0, n-1, L, W-R):.1f},{lin_map(v, 0, ymax2, B2, T2):.1f}" for i, v in enumerate(n5s))
    pts_n60 = " ".join(f"{lin_map(i, 0, n-1, L, W-R):.1f},{lin_map(v, 0, ymax2, B2, T2):.1f}" for i, v in enumerate(n60s) if i >= 312)
    parts.append(f'<polyline fill="none" stroke="#0284c7" stroke-width="2.1" points="{pts_n5}"/>')
    parts.append(f'<polyline fill="none" stroke="#dc2626" stroke-width="2.3" points="{pts_n60}"/>')

    parts.append(f'<rect x="{L}" y="{T1}" width="{W-L-R}" height="{B1-T1}" fill="none" stroke="#64748b" stroke-width="1.5"/>')
    parts.append(f'<rect x="{L}" y="{T2}" width="{W-L-R}" height="{B2-T2}" fill="none" stroke="#64748b" stroke-width="1.5"/>')

    parts.append(f'<text x="24" y="{0.5*(T1+B1):.1f}" transform="rotate(-90 24 {0.5*(T1+B1):.1f})" text-anchor="middle" font-size="14.5" font-weight="700" fill="#1e293b">IRA no neumonía I(t)</text>')
    parts.append(f'<text x="24" y="{0.5*(T2+B2):.1f}" transform="rotate(-90 24 {0.5*(T2+B2):.1f})" text-anchor="middle" font-size="14.5" font-weight="700" fill="#1e293b">Neumonías N₁, N₂</text>')

    parts.append(f'<rect x="{L+16}" y="{B1-40}" width="375" height="30" rx="6" fill="white" fill-opacity="0.9" stroke="#cbd5e1"/>')
    parts.append(f'<line x1="{L+26}" y1="{B1-25}" x2="{L+54}" y2="{B1-25}" stroke="#3b82f6" stroke-width="2.5"/><text x="{L+62}" y="{B1-20}" font-size="13.5" fill="#1e293b">Semanal I(t)</text>')
    parts.append(f'<line x1="{L+168}" y1="{B1-25}" x2="{L+196}" y2="{B1-25}" stroke="#1e3a8a" stroke-width="3.5"/><text x="{L+204}" y="{B1-20}" font-size="13.5" font-weight="700" fill="#1e3a8a">Media móvil 52 sem.</text>')

    parts.append(f'<rect x="{L+16}" y="{T2+8}" width="525" height="30" rx="6" fill="white" fill-opacity="0.92" stroke="#cbd5e1"/>')
    parts.append(f'<line x1="{L+26}" y1="{T2+23}" x2="{L+54}" y2="{T2+23}" stroke="#0284c7" stroke-width="3"/><text x="{L+62}" y="{T2+28}" font-size="13.5" font-weight="700" fill="#0369a1">N₁(t): Neumonías &lt;5 años</text>')
    parts.append(f'<line x1="{L+268}" y1="{T2+23}" x2="{L+296}" y2="{T2+23}" stroke="#dc2626" stroke-width="3"/><text x="{L+304}" y="{T2+28}" font-size="13.5" font-weight="700" fill="#b91c1c">N₂(t): Neumonías 60+ años</text>')

    x_inv = lin_map(1210, 0, n - 1, L, W - R)
    y_inv = lin_map(1650, 0, ymax2, B2, T2)
    parts.append(f'<rect x="{x_inv-122:.1f}" y="{y_inv-21:.1f}" width="256" height="40" rx="6" fill="#fef2f2" stroke="#dc2626" stroke-width="1.5"/>')
    parts.append(f'<text x="{x_inv+6:.1f}" y="{y_inv-4:.1f}" text-anchor="middle" font-size="13" font-weight="700" fill="#991b1b">Inversión post-COVID (2022–25)</text>')
    parts.append(f'<text x="{x_inv+6:.1f}" y="{y_inv+13:.1f}" text-anchor="middle" font-size="12.5" fill="#7f1d1d">N₂ (674/sem) &gt; N₁ (542/sem)</text>')

    parts.append("</svg>")
    return "\n".join(parts)


def svg_taylor_law(tay_rows):
    """Panel: District-level Taylor Power Law log10(Var) vs log10(Mean) for IRA across 3 regimes."""
    W, H = 720, 355
    L, R, T, B = 85, 25, 22, 52
    xmin, xmax = -1.5, 3.3
    ymin, ymax = -1.2, 6.2

    reg_style = {
        "pre_2006_2019":   ("#2563eb", "Pre-COVID (2006–19): b = 1.418 (R²=0.950)"),
        "covid_2020_2021": ("#dc2626", "COVID (2020–21): b = 1.460 (R²=0.927)"),
        "post_2022_2025":  ("#059669", "Post-COVID (2022–25): b = 1.385 (R²=0.955)"),
    }

    parts = [f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Arial, sans-serif">']
    parts.append(f'<rect x="{L}" y="{T}" width="{W-L-R}" height="{H-T-B}" fill="#fafafa" stroke="#64748b" stroke-width="1.5"/>')

    for xv in [-1, 0, 1, 2, 3]:
        xp = lin_map(xv, xmin, xmax, L, W - R)
        parts.append(f'<line x1="{xp:.1f}" y1="{T}" x2="{xp:.1f}" y2="{H-B}" stroke="#e2e8f0" stroke-width="1"/>')
        parts.append(f'<text x="{xp:.1f}" y="{H-B+20}" text-anchor="middle" font-size="14" fill="#334155">10^{xv}</text>')
    for yv in [-1, 0, 1, 2, 3, 4, 5, 6]:
        yp = lin_map(yv, ymin, ymax, H - B, T)
        parts.append(f'<line x1="{L}" y1="{yp:.1f}" x2="{W-R}" y2="{yp:.1f}" stroke="#e2e8f0" stroke-width="1"/>')
        parts.append(f'<text x="{L-10}" y="{yp+5:.1f}" text-anchor="end" font-size="14" fill="#334155">10^{yv}</text>')

    for b_ref, c_ref, dy in [(1.0, "#64748b", 1.0), (2.0, "#0f172a", 0.35)]:
        x0, x1 = -1.0, 2.8
        y0, y1 = b_ref * x0 + dy, b_ref * x1 + dy
        if y1 > ymax:
            x1 = (ymax - dy) / b_ref
            y1 = ymax
        parts.append(f'<line x1="{lin_map(x0,xmin,xmax,L,W-R):.1f}" y1="{lin_map(y0,ymin,ymax,H-B,T):.1f}" x2="{lin_map(x1,xmin,xmax,L,W-R):.1f}" y2="{lin_map(y1,ymin,ymax,H-B,T):.1f}" stroke="{c_ref}" stroke-width="2" stroke-dasharray="7,5"/>')

    by_reg = defaultdict(list)
    for r in tay_rows:
        m, v = float(r["mean_ira"]), float(r["var_ira"])
        if m > 0 and v > 0:
            by_reg[r["regimen"]].append((math.log10(m), math.log10(v)))

    for reg, (col, lbl) in reg_style.items():
        pts = by_reg[reg]
        n = len(pts)
        mx = sum(p[0] for p in pts) / n
        my = sum(p[1] for p in pts) / n
        b = sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
        a = my - b * mx

        for idx_p, (lx, ly) in enumerate(pts):
            if idx_p % 3 != 0:
                continue
            if xmin <= lx <= xmax and ymin <= ly <= ymax:
                parts.append(f'<circle cx="{lin_map(lx,xmin,xmax,L,W-R):.1f}" cy="{lin_map(ly,ymin,ymax,H-B,T):.1f}" r="2.1" fill="{col}" fill-opacity="0.28"/>')

        rx0, rx1 = -1.2, 3.0
        parts.append(f'<line x1="{lin_map(rx0,xmin,xmax,L,W-R):.1f}" y1="{lin_map(a+b*rx0,ymin,ymax,H-B,T):.1f}" x2="{lin_map(rx1,xmin,xmax,L,W-R):.1f}" y2="{lin_map(a+b*rx1,ymin,ymax,H-B,T):.1f}" stroke="{col}" stroke-width="3.2"/>')

    parts.append(f'<text x="{0.5*(L+W-R):.1f}" y="{H-10}" text-anchor="middle" font-size="14.5" font-weight="700" fill="#1e293b">Media semanal distrital μ (log₁₀, 1,891 distritos)</text>')
    parts.append(f'<text x="20" y="{0.5*(T+H-B):.1f}" transform="rotate(-90 20 {0.5*(T+H-B):.1f})" text-anchor="middle" font-size="14.5" font-weight="700" fill="#1e293b">Varianza distrital σ² (log₁₀)</text>')

    parts.append(f'<rect x="{L+12}" y="{T+10}" width="365" height="106" rx="7" fill="white" fill-opacity="0.93" stroke="#cbd5e1"/>')
    yy = T + 30
    for reg, (col, lbl) in reg_style.items():
        parts.append(f'<line x1="{L+22}" y1="{yy-4}" x2="{L+48}" y2="{yy-4}" stroke="{col}" stroke-width="3.2"/>')
        parts.append(f'<text x="{L+56}" y="{yy}" font-size="13" font-weight="700" fill="{col}">{lbl}</text>')
        yy += 21
    parts.append(f'<line x1="{L+22}" y1="{yy-4}" x2="{L+48}" y2="{yy-4}" stroke="#0f172a" stroke-width="2" stroke-dasharray="6,4"/>')
    parts.append(f'<text x="{L+56}" y="{yy}" font-size="12.5" fill="#334155">Ref.: b = 1 (Poisson) y b = 2 (Multiplicativo)</text>')

    parts.append("</svg>")
    return "\n".join(parts)


def svg_kramers_and_fourier(nat_rows):
    """Panel: Left = Kramers-Moyal M2(x); Right = DFT Bi-harmonic Spectrum."""
    W, H = 720, 365
    T, B = 32, 305
    L1, R1 = 78, 345
    L2, R2 = 435, 698

    sub_km = [float(r["ira_no_neumonia"]) for r in nat_rows if r["regimen"] in ("pre_2006_2019", "covid_2020_2021", "post_2022_2025")]
    pairs = sorted([(sub_km[i], (sub_km[i + 1] - sub_km[i]) ** 2) for i in range(len(sub_km) - 1) if sub_km[i] > 0], key=lambda p: p[0])
    nbins = 8
    bsize = len(pairs) // nbins
    km_pts = []
    for b in range(nbins):
        chunk = pairs[b * bsize : (b + 1) * bsize if b < nbins - 1 else len(pairs)]
        km_pts.append((math.log10(sum(p[0] for p in chunk)/len(chunk)), math.log10(sum(p[1] for p in chunk)/len(chunk))))

    mx_k = sum(p[0] for p in km_pts) / len(km_pts)
    my_k = sum(p[1] for p in km_pts) / len(km_pts)
    gamma = sum((p[0] - mx_k) * (p[1] - my_k) for p in km_pts) / sum((p[0] - mx_k) ** 2 for p in km_pts)
    a_k = my_k - gamma * mx_k

    pre20 = [float(r["ira_no_neumonia"]) for r in nat_rows if int(r["ano"]) <= 2019]
    N = len(pre20)
    mt = (N - 1) / 2.0
    ms = sum(pre20) / N
    slope = sum((i - mt) * (s - ms) for i, s in enumerate(pre20)) / sum((i - mt) ** 2 for i in range(N))
    detr = [s - (ms + slope * (i - mt)) for i, s in enumerate(pre20)]
    spec = []
    for k in range(4, 100):
        re = sum(detr[n] * math.cos(2 * math.pi * k * n / N) for n in range(N))
        im = sum(detr[n] * math.sin(2 * math.pi * k * n / N) for n in range(N))
        spec.append((k / N, (re * re + im * im) / (N * N) / 1e6, N / k))

    parts = [f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Arial, sans-serif">']

    parts.append(f'<rect x="{L1}" y="{T}" width="{R1-L1}" height="{B-T}" fill="#fafafa" stroke="#64748b" stroke-width="1.5"/>')
    parts.append(f'<text x="{0.5*(L1+R1):.1f}" y="{T-10}" text-anchor="middle" font-size="14.5" font-weight="700" fill="#1e293b">Difusión Kramers–Moyal M₂(x)</text>')
    xmin1, xmax1, ymin1, ymax1 = 3.9, 5.0, 6.2, 8.2
    for xv in [4.0, 4.4, 4.8]:
        xp = lin_map(xv, xmin1, xmax1, L1, R1)
        parts.append(f'<line x1="{xp:.1f}" y1="{T}" x2="{xp:.1f}" y2="{B}" stroke="#e2e8f0"/>')
        parts.append(f'<text x="{xp:.1f}" y="{B+19}" text-anchor="middle" font-size="13" fill="#334155">{xv:.1f}</text>')
    for yv in [6.5, 7.0, 7.5, 8.0]:
        yp = lin_map(yv, ymin1, ymax1, B, T)
        parts.append(f'<line x1="{L1}" y1="{yp:.1f}" x2="{R1}" y2="{yp:.1f}" stroke="#e2e8f0"/>')
        parts.append(f'<text x="{L1-8}" y="{yp+4:.1f}" text-anchor="end" font-size="13" fill="#334155">{yv:.1f}</text>')

    rx0, rx1 = 4.05, 4.90
    parts.append(f'<line x1="{lin_map(rx0,xmin1,xmax1,L1,R1):.1f}" y1="{lin_map(a_k+gamma*rx0,ymin1,ymax1,B,T):.1f}" x2="{lin_map(rx1,xmin1,xmax1,L1,R1):.1f}" y2="{lin_map(a_k+gamma*rx1,ymin1,ymax1,B,T):.1f}" stroke="#7c3aed" stroke-width="3"/>')
    for kx, ky in km_pts:
        parts.append(f'<circle cx="{lin_map(kx,xmin1,xmax1,L1,R1):.1f}" cy="{lin_map(ky,ymin1,ymax1,B,T):.1f}" r="5" fill="#7c3aed" stroke="white" stroke-width="1.5"/>')

    parts.append(f'<text x="{0.5*(L1+R1):.1f}" y="{H-12}" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">log₁₀(I_t)</text>')
    parts.append(f'<text x="20" y="{0.5*(T+B):.1f}" transform="rotate(-90 20 {0.5*(T+B):.1f})" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">log₁₀ M₂(I_t)</text>')
    parts.append(f'<rect x="{L1+10}" y="{T+10}" width="170" height="42" rx="6" fill="white" stroke="#ddd6fe"/>')
    parts.append(f'<text x="{L1+18}" y="{T+28}" font-size="13" font-weight="700" fill="#5b21b6">M₂(x) ~ x^{gamma:.2f} (R²=0.97)</text>')
    parts.append(f'<text x="{L1+18}" y="{T+45}" font-size="12.5" fill="#4c1d95">⇒ g(x) ~ x^{gamma/2:.2f}</text>')

    parts.append(f'<rect x="{L2}" y="{T}" width="{R2-L2}" height="{B-T}" fill="#fafafa" stroke="#64748b" stroke-width="1.5"/>')
    parts.append(f'<text x="{0.5*(L2+R2):.1f}" y="{T-10}" text-anchor="middle" font-size="14.5" font-weight="700" fill="#1e293b">Espectro DFT (2000–2019)</text>')
    fmin, fmax, pmin, pmax = 0.0, 0.06, 0.0, 26.0
    for fv, lbl in [(0.0, "0"), (1/52.0, "52s"), (2/52.0, "26s"), (0.055, "18s")]:
        xp = lin_map(fv, fmin, fmax, L2, R2)
        parts.append(f'<line x1="{xp:.1f}" y1="{T}" x2="{xp:.1f}" y2="{B}" stroke="#e2e8f0"/>')
        parts.append(f'<text x="{xp:.1f}" y="{B+19}" text-anchor="middle" font-size="13" fill="#334155">{lbl}</text>')
    for pv in [0, 5, 10, 15, 20, 25]:
        yp = lin_map(pv, pmin, pmax, B, T)
        parts.append(f'<line x1="{L2}" y1="{yp:.1f}" x2="{R2}" y2="{yp:.1f}" stroke="#e2e8f0"/>')
        parts.append(f'<text x="{L2-8}" y="{yp+4:.1f}" text-anchor="end" font-size="13" fill="#334155">{pv}</text>')

    pts_sp = " ".join(f"{lin_map(f, fmin, fmax, L2, R2):.1f},{lin_map(min(p, pmax), pmin, pmax, B, T):.1f}" for f, p, _ in spec if f <= fmax)
    parts.append(f'<polyline fill="none" stroke="#0284c7" stroke-width="2.4" points="{pts_sp}"/>')

    p52 = max(spec, key=lambda s: s[1] if abs(s[2] - 52) < 1 else 0)
    p26 = max(spec, key=lambda s: s[1] if abs(s[2] - 26) < 1 else 0)
    for pk, txt in [(p52, "T = 52 sem."), (p26, "T = 26 sem.")]:
        px, py = lin_map(pk[0], fmin, fmax, L2, R2), lin_map(pk[1], pmin, pmax, B, T)
        parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="#dc2626"/>')
        parts.append(f'<text x="{px+8:.1f}" y="{py+4:.1f}" font-size="12.5" font-weight="700" fill="#b91c1c">{txt}</text>')

    parts.append(f'<text x="{0.5*(L2+R2):.1f}" y="{H-12}" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">Período dominante T (semanas)</text>')
    parts.append(f'<text x="385" y="{0.5*(T+B):.1f}" transform="rotate(-90 385 {0.5*(T+B):.1f})" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">Potencia (×10⁶)</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def svg_annual_transition(ann_rows):
    """Panel: Early Warning & Phase Transition Indicators (2006-2025) - 3 stacked charts."""
    W, H = 720, 420
    L, R = 75, 25
    panels = [(15, 118), (144, 247), (273, 376)]
    years = [int(r["ano"]) for r in ann_rows]

    parts = [f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Arial, sans-serif">']
    for t0, b0 in panels:
        x_cov0 = lin_map(2019.6, 2006, 2025, L, W - R)
        x_cov1 = lin_map(2021.4, 2006, 2025, L, W - R)
        parts.append(f'<rect x="{L}" y="{t0}" width="{W-L-R}" height="{b0-t0}" fill="#fafafa" stroke="#64748b" stroke-width="1.3"/>')
        parts.append(f'<rect x="{x_cov0:.1f}" y="{t0}" width="{x_cov1-x_cov0:.1f}" height="{b0-t0}" fill="#fee2e2" fill-opacity="0.7"/>')

    vmrs = [float(r["ira_vmr"]) for r in ann_rows]
    t0, b0 = panels[0]
    for yv in [0, 3000, 6000, 9000]:
        yp = lin_map(yv, 0, 9600, b0, t0)
        parts.append(f'<line x1="{L}" y1="{yp:.1f}" x2="{W-R}" y2="{yp:.1f}" stroke="#e2e8f0"/>')
        parts.append(f'<text x="{L-8}" y="{yp+4:.1f}" text-anchor="end" font-size="12.5" fill="#334155">{fmt_k(yv)}</text>')
    pts_vmr = " ".join(f"{lin_map(yr, 2006, 2025, L, W-R):.1f},{lin_map(v, 0, 9600, b0, t0):.1f}" for yr, v in zip(years, vmrs))
    parts.append(f'<polyline fill="none" stroke="#b91c1c" stroke-width="2.6" points="{pts_vmr}"/>')
    for yr, v in zip(years, vmrs):
        parts.append(f'<circle cx="{lin_map(yr,2006,2025,L,W-R):.1f}" cy="{lin_map(v,0,9600,b0,t0):.1f}" r="3.2" fill="#b91c1c"/>')
    parts.append(f'<text x="{L+10}" y="{t0+18}" font-size="13.5" font-weight="700" fill="#991b1b">A) Sobredispersión VMR(I) — Pico crítico 2020: 8,892</text>')

    acfs = [float(r["ira_acf1"]) for r in ann_rows]
    rhos = [float(r["mean_rho_25dept"]) for r in ann_rows]
    t0, b0 = panels[1]
    for yv in [0.5, 0.75, 1.0]:
        yp = lin_map(yv, 0.42, 1.15, b0, t0)
        parts.append(f'<line x1="{L}" y1="{yp:.1f}" x2="{W-R}" y2="{yp:.1f}" stroke="#e2e8f0"/>')
        parts.append(f'<text x="{L-8}" y="{yp+4:.1f}" text-anchor="end" font-size="12.5" fill="#334155">{yv:.2f}</text>')
    pts_acf = " ".join(f"{lin_map(yr, 2006, 2025, L, W-R):.1f},{lin_map(v, 0.42, 1.15, b0, t0):.1f}" for yr, v in zip(years, acfs))
    pts_rho = " ".join(f"{lin_map(yr, 2006, 2025, L, W-R):.1f},{lin_map(v, 0.42, 1.15, b0, t0):.1f}" for yr, v in zip(years, rhos))
    parts.append(f'<polyline fill="none" stroke="#1d4ed8" stroke-width="2.5" points="{pts_acf}"/>')
    parts.append(f'<polyline fill="none" stroke="#0f766e" stroke-width="2.5" stroke-dasharray="6,3" points="{pts_rho}"/>')
    parts.append(f'<rect x="{L+8}" y="{t0+4}" width="465" height="19" rx="4" fill="white" fill-opacity="0.88"/>')
    parts.append(f'<text x="{L+12}" y="{t0+18}" font-size="13.5" font-weight="700" fill="#1e3a8a">B) Memoria crítica ACF₁(I) (azul) y Sincronización 25 dept. ρ̄ (verde)</text>')

    r5s = [float(r["n5_ira_pct"]) for r in ann_rows]
    r60s = [float(r["n60_ira_pct"]) for r in ann_rows]
    t0, b0 = panels[2]
    for yv in [0.0, 1.5, 3.0]:
        yp = lin_map(yv, 0.0, 4.4, b0, t0)
        parts.append(f'<line x1="{L}" y1="{yp:.1f}" x2="{W-R}" y2="{yp:.1f}" stroke="#e2e8f0"/>')
        parts.append(f'<text x="{L-8}" y="{yp+4:.1f}" text-anchor="end" font-size="12.5" fill="#334155">{yv:.1f}%</text>')
    pts_r5 = " ".join(f"{lin_map(yr, 2006, 2025, L, W-R):.1f},{lin_map(v, 0.0, 4.4, b0, t0):.1f}" for yr, v in zip(years, r5s))
    pts_r60 = " ".join(f"{lin_map(yr, 2006, 2025, L, W-R):.1f},{lin_map(v, 0.0, 4.4, b0, t0):.1f}" for yr, v in zip(years, r60s))
    parts.append(f'<polyline fill="none" stroke="#0284c7" stroke-width="2.5" points="{pts_r5}"/>')
    parts.append(f'<polyline fill="none" stroke="#dc2626" stroke-width="2.7" points="{pts_r60}"/>')
    parts.append(f'<text x="{L+10}" y="{t0+18}" font-size="13.5" font-weight="700" fill="#991b1b">C) Acoplamiento severo: N₂/I (rojo, 60+) vs. N₁/I (celeste, &lt;5)</text>')

    for yr in range(2006, 2026, 2):
        xp = lin_map(yr, 2006, 2025, L, W - R)
        parts.append(f'<text x="{xp:.1f}" y="{panels[2][1]+22}" text-anchor="middle" font-size="13.5" font-weight="600" fill="#334155">{yr}</text>')

    parts.append("</svg>")
    return "\n".join(parts)


def svg_phase_portrait_and_sim(nat_rows, sim_rows):
    """Panel: Left = Empirical Phase Space (I vs N2); Right = Euler-Maruyama SDE vs Real."""
    W, H = 720, 355
    T, B = 32, 295
    L1, R1 = 80, 345
    L2, R2 = 435, 698

    parts = [f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Arial, sans-serif">']

    parts.append(f'<rect x="{L1}" y="{T}" width="{R1-L1}" height="{B-T}" fill="#fafafa" stroke="#64748b" stroke-width="1.5"/>')
    parts.append(f'<text x="{0.5*(L1+R1):.1f}" y="{T-10}" text-anchor="middle" font-size="14.5" font-weight="700" fill="#1e293b">Retrato de Fase (I, N₂): Salto de Atractor</text>')

    Imax, N2max = 105000.0, 1400.0
    for xv in [0, 30000, 60000, 90000]:
        xp = lin_map(xv, 0, Imax, L1, R1)
        parts.append(f'<line x1="{xp:.1f}" y1="{T}" x2="{xp:.1f}" y2="{B}" stroke="#e2e8f0"/>')
        parts.append(f'<text x="{xp:.1f}" y="{B+19}" text-anchor="middle" font-size="12.5" fill="#334155">{fmt_k(xv)}</text>')
    for yv in [0, 400, 800, 1200]:
        yp = lin_map(yv, 0, N2max, B, T)
        parts.append(f'<line x1="{L1}" y1="{yp:.1f}" x2="{R1}" y2="{yp:.1f}" stroke="#e2e8f0"/>')
        parts.append(f'<text x="{L1-8}" y="{yp+4:.1f}" text-anchor="end" font-size="12.5" fill="#334155">{yv}</text>')

    reg_cols = [
        ("pre_2006_2019", "#2563eb", "Pre (2006–19)"),
        ("covid_2020_2021", "#dc2626", "COVID (20–21)"),
        ("post_2022_2025", "#059669", "Post (2022–25)"),
    ]
    for reg, col, lbl in reg_cols:
        pts = [(float(r["ira_no_neumonia"]), float(r["neumonias_60mas"])) for r in nat_rows if r["regimen"] == reg]
        for ix, (vi, vn) in enumerate(pts):
            if reg == "pre_2006_2019" and ix % 2 != 0:
                continue
            parts.append(f'<circle cx="{lin_map(vi,0,Imax,L1,R1):.1f}" cy="{lin_map(min(vn,N2max),0,N2max,B,T):.1f}" r="2.9" fill="{col}" fill-opacity="0.55"/>')

    pre_pts = [(float(r["ira_no_neumonia"]), float(r["neumonias_60mas"])) for r in nat_rows if r["regimen"] == "pre_2006_2019"]
    post_pts = [(float(r["ira_no_neumonia"]), float(r["neumonias_60mas"])) for r in nat_rows if r["regimen"] == "post_2022_2025"]
    c_pre = (sum(p[0] for p in pre_pts)/len(pre_pts), sum(p[1] for p in pre_pts)/len(pre_pts))
    c_post = (sum(p[0] for p in post_pts)/len(post_pts), sum(p[1] for p in post_pts)/len(post_pts))
    p0x, p0y = lin_map(c_pre[0], 0, Imax, L1, R1), lin_map(c_pre[1], 0, N2max, B, T)
    p1x, p1y = lin_map(c_post[0], 0, Imax, L1, R1), lin_map(c_post[1], 0, N2max, B, T)
    parts.append(f'<line x1="{p0x:.1f}" y1="{p0y:.1f}" x2="{p1x:.1f}" y2="{p1y:.1f}" stroke="#0f172a" stroke-width="2.5" stroke-dasharray="4,3"/>')
    parts.append(f'<circle cx="{p0x:.1f}" cy="{p0y:.1f}" r="6" fill="#1d4ed8" stroke="white" stroke-width="2"/>')
    parts.append(f'<circle cx="{p1x:.1f}" cy="{p1y:.1f}" r="6" fill="#047857" stroke="white" stroke-width="2"/>')

    parts.append(f'<rect x="{L1+8}" y="{T+8}" width="128" height="70" rx="6" fill="white" fill-opacity="0.9" stroke="#cbd5e1"/>')
    yy = T + 24
    for _, col, lbl in reg_cols:
        parts.append(f'<circle cx="{L1+18}" cy="{yy-4}" r="4.2" fill="{col}"/>')
        parts.append(f'<text x="{L1+28}" y="{yy}" font-size="12" font-weight="700" fill="#1e293b">{lbl}</text>')
        yy += 20

    parts.append(f'<text x="{0.5*(L1+R1):.1f}" y="{H-12}" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">IRA no neumonía I(t)</text>')
    parts.append(f'<text x="20" y="{0.5*(T+B):.1f}" transform="rotate(-90 20 {0.5*(T+B):.1f})" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">Neumonías 60+ N₂(t)</text>')

    parts.append(f'<rect x="{L2}" y="{T}" width="{R2-L2}" height="{B-T}" fill="#fafafa" stroke="#64748b" stroke-width="1.5"/>')
    parts.append(f'<text x="{0.5*(L2+R2):.1f}" y="{T-10}" text-anchor="middle" font-size="14.5" font-weight="700" fill="#1e293b">Validación EDE (2022–25): Real vs. Sim.</text>')

    real_post = [float(r["ira_no_neumonia"]) for r in nat_rows if r["regimen"] == "post_2022_2025"]
    sim_post = [float(r["I_sim"]) for r in sim_rows if r["regimen"] == "post_2022_2025"]
    M = len(real_post)
    ymax_s = 70000.0
    for xv in [0, 52, 104, 156, 208]:
        xp = lin_map(xv, 1, M, L2, R2)
        parts.append(f'<line x1="{xp:.1f}" y1="{T}" x2="{xp:.1f}" y2="{B}" stroke="#e2e8f0"/>')
        parts.append(f'<text x="{xp:.1f}" y="{B+19}" text-anchor="middle" font-size="12.5" fill="#334155">{xv}</text>')
    for yv in [0, 20000, 40000, 60000]:
        yp = lin_map(yv, 0, ymax_s, B, T)
        parts.append(f'<line x1="{L2}" y1="{yp:.1f}" x2="{R2}" y2="{yp:.1f}" stroke="#e2e8f0"/>')
        parts.append(f'<text x="{L2-8}" y="{yp+4:.1f}" text-anchor="end" font-size="12.5" fill="#334155">{fmt_k(yv)}</text>')

    pts_rp = " ".join(f"{lin_map(i+1, 1, M, L2, R2):.1f},{lin_map(v, 0, ymax_s, B, T):.1f}" for i, v in enumerate(real_post))
    pts_sp_sim = " ".join(f"{lin_map(i+1, 1, M, L2, R2):.1f},{lin_map(v, 0, ymax_s, B, T):.1f}" for i, v in enumerate(sim_post))
    parts.append(f'<polyline fill="none" stroke="#0f172a" stroke-width="2.1" points="{pts_rp}"/>')
    parts.append(f'<polyline fill="none" stroke="#059669" stroke-width="2.1" stroke-opacity="0.85" stroke-dasharray="5,3" points="{pts_sp_sim}"/>')

    parts.append(f'<rect x="{L2+10}" y="{T+8}" width="210" height="44" rx="6" fill="white" fill-opacity="0.92" stroke="#cbd5e1"/>')
    parts.append(f'<line x1="{L2+18}" y1="{T+23}" x2="{L2+44}" y2="{T+23}" stroke="#0f172a" stroke-width="2.4"/><text x="{L2+52}" y="{T+27}" font-size="12" font-weight="700" fill="#0f172a">Datos MINSA (μ=38.4k)</text>')
    parts.append(f'<line x1="{L2+18}" y1="{T+40}" x2="{L2+44}" y2="{T+40}" stroke="#059669" stroke-width="2.4" stroke-dasharray="5,3"/><text x="{L2+52}" y="{T+44}" font-size="12" font-weight="700" fill="#047857">EDE Itô (μ=34.7k)</text>')

    parts.append(f'<text x="{0.5*(L2+R2):.1f}" y="{H-12}" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">Semanas Post-COVID (2022–2025)</text>')
    parts.append(f'<text x="385" y="{0.5*(T+B):.1f}" transform="rotate(-90 385 {0.5*(T+B):.1f})" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">Casos semanales I(t)</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def svg_regional_lag(dep_rows):
    """Compact horizontal chart of regional IRA peak week & seasonal amplitude (2000-2019)."""
    regions = [
        ("UCAYALI", "Selva", "#059669"),
        ("LORETO", "Selva", "#059669"),
        ("LIMA", "Costa", "#2563eb"),
        ("LAMBAYEQUE", "Costa", "#2563eb"),
        ("PIURA", "Costa", "#2563eb"),
        ("HUANCAVELICA", "Sierra", "#d97706"),
        ("JUNIN", "Sierra", "#d97706"),
        ("AREQUIPA", "Sierra", "#d97706"),
        ("CUSCO", "Sierra", "#d97706"),
        ("PUNO", "Sierra", "#d97706"),
    ]
    by_dep_wk = defaultdict(lambda: [0.0] * 52)
    for r in dep_rows:
        y = int(r["ano"])
        if 2000 <= y <= 2019:
            by_dep_wk[r["departamento"]][int(r["semana"]) - 1] += float(r["ira_no_neumonia"]) / 20.0

    W, H = 720, 355
    L, R, T, B = 135, 25, 16, 56
    parts = [f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Arial, sans-serif">']
    parts.append(f'<rect x="{L}" y="{T}" width="{W-L-R}" height="{H-T-B}" fill="#fafafa" stroke="#64748b" stroke-width="1.3"/>')

    for wv in [14, 16, 18, 20, 22, 24, 26, 28]:
        xp = lin_map(wv, 14, 28, L, W - R)
        parts.append(f'<line x1="{xp:.1f}" y1="{T}" x2="{xp:.1f}" y2="{H-B}" stroke="#e2e8f0"/>')
        parts.append(f'<text x="{xp:.1f}" y="{H-B+20}" text-anchor="middle" font-size="13" fill="#334155">Sem. {wv}</text>')

    row_h = (H - T - B) / len(regions)
    for idx, (dep, zone, col) in enumerate(regions):
        prof = by_dep_wk[dep]
        pk = max(range(52), key=lambda i: prof[i]) + 1
        amp = max(prof) / max(1.0, min(prof))
        yc = T + (idx + 0.5) * row_h
        xp = lin_map(pk, 14, 28, L, W - R)
        parts.append(f'<line x1="{L}" y1="{yc:.1f}" x2="{xp:.1f}" y2="{yc:.1f}" stroke="{col}" stroke-width="3" stroke-opacity="0.45"/>')
        parts.append(f'<circle cx="{xp:.1f}" cy="{yc:.1f}" r="{min(10, 4 + amp*1.8):.1f}" fill="{col}"/>')
        parts.append(f'<text x="{L-10}" y="{yc+4:.1f}" text-anchor="end" font-size="12.5" font-weight="700" fill="#1e293b">{dep}</text>')
        parts.append(f'<text x="{xp+12:.1f}" y="{yc+4:.1f}" font-size="12" font-weight="600" fill="{col}">Sem.{pk} ({amp:.2f}×)</text>')

    parts.append(f'<text x="{0.5*(L+W-R):.1f}" y="{H-10}" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1e293b">Onda estacional: Selva (temprano) → Costa → Sierra (tardío y mayor amplitud)</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def svg_model_diagram():
    """Visual compartmental diagram for the Coupled Itô SDE System."""
    return """<svg viewBox="0 0 720 220" preserveAspectRatio="xMidYMid meet" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI, Arial, sans-serif">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1e293b"/>
    </marker>
    <marker id="arrRed" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#dc2626"/>
    </marker>
  </defs>
  <rect x="10" y="64" width="155" height="92" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
  <text x="87" y="90" text-anchor="middle" font-size="14" font-weight="700" fill="#1e40af">Forzado Bi-Armónico</text>
  <text x="87" y="112" text-anchor="middle" font-size="13" fill="#1e293b">r_I(t): 52s + 26s</text>
  <text x="87" y="133" text-anchor="middle" font-size="12.5" fill="#475569">Cresta estacional +</text>
  <text x="87" y="149" text-anchor="middle" font-size="13" fill="#7c3aed" font-weight="700">σ_I I^0.83 dW₁(t)</text>

  <line x1="165" y1="110" x2="210" y2="110" stroke="#1e293b" stroke-width="2.5" marker-end="url(#arr)"/>

  <rect x="214" y="50" width="166" height="120" rx="14" fill="#1e3a8a" stroke="#0f172a" stroke-width="2"/>
  <text x="297" y="83" text-anchor="middle" font-size="18" font-weight="800" fill="white">I(t)</text>
  <text x="297" y="106" text-anchor="middle" font-size="13.5" fill="#dbeafe">IRA no neumonía</text>
  <text x="297" y="128" text-anchor="middle" font-size="13" fill="#93c5fd">69.74M casos</text>
  <text x="297" y="150" text-anchor="middle" font-size="13" font-weight="700" fill="#fde047">b_Taylor ≈ 1.42</text>

  <path d="M 380 88 L 472 50" stroke="#1e293b" stroke-width="2.5" fill="none" marker-end="url(#arr)"/>
  <text x="415" y="52" text-anchor="middle" font-size="13" font-weight="700" fill="#0369a1">α₁(t) I</text>

  <path d="M 380 132 L 472 170" stroke="#dc2626" stroke-width="2.8" fill="none" marker-end="url(#arrRed)"/>
  <text x="412" y="192" text-anchor="middle" font-size="12.5" font-weight="700" fill="#b91c1c">α₂(t) I (×5)</text>

  <rect x="478" y="10" width="230" height="82" rx="12" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
  <text x="593" y="35" text-anchor="middle" font-size="15.5" font-weight="800" fill="#0c4a6e">N₁(t): Neumonías &lt;5</text>
  <text x="593" y="56" text-anchor="middle" font-size="12.5" fill="#0369a1">Salida: −γ₁ N₁ + σ₁ N₁^0.66 dW₂</text>
  <text x="593" y="77" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">933k casos | H₁/N₁=33–34%</text>

  <rect x="478" y="126" width="230" height="84" rx="12" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
  <text x="593" y="151" text-anchor="middle" font-size="15.5" font-weight="800" fill="#7f1d1d">N₂(t): Neumonías 60+</text>
  <text x="593" y="172" text-anchor="middle" font-size="12.5" fill="#991b1b">Salida: −γ₂ N₂ + σ₂ N₂^0.62 dW₃</text>
  <text x="593" y="193" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0f172a">350k casos | N₂&gt;N₁ post-2022</text>
</svg>"""


def main():
    nat_rows = read_csv(NAT_CSV)
    dep_rows = read_csv(DEP_CSV)
    ann_rows = read_csv(ANN_CSV)
    tay_rows = read_csv(TAY_CSV)
    sim_rows = read_csv(SIM_CSV)

    s_pipe = svg_pipeline_herramientas()
    s_diag = svg_model_diagram()
    s_ts = svg_timeseries_national(nat_rows)
    s_tay = svg_taylor_law(tay_rows)
    s_kmf = svg_kramers_and_fourier(nat_rows)
    s_ann = svg_annual_transition(ann_rows)
    s_phs = svg_phase_portrait_and_sim(nat_rows, sim_rows)
    s_reg = svg_regional_lag(dep_rows)

    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Póster A0 — Sobredispersión y Dinámica Estocástica No Lineal (IRAS Perú 2000–2025)</title>
<style>
  @page {{
    size: 841mm 1189mm;
    margin: 0;
  }}
  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}
  html, body {{
    width: 841mm;
    height: 1189mm;
    background: #f1f5f9;
    font-family: "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    color: #0f172a;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}
  .poster {{
    width: 841mm;
    height: 1189mm;
    padding: 10mm 13mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 5.5mm;
    background: #f8fafc;
    overflow: hidden;
  }}

  /* HEADER */
  .header {{
    background: linear-gradient(135deg, #0f172a 0%, #1e3a8a 55%, #1d4ed8 100%);
    color: white;
    border-radius: 8mm;
    padding: 8mm 14mm;
    display: grid;
    grid-template-columns: 1fr 220mm;
    gap: 10mm;
    align-items: center;
    box-shadow: 0 3mm 8mm rgba(15,23,42,0.18);
  }}
  .symposium-tag {{
    display: inline-block;
    background: rgba(255,255,255,0.16);
    border: 1px solid rgba(255,255,255,0.35);
    padding: 2mm 5mm;
    border-radius: 16mm;
    font-size: 12pt;
    font-weight: 700;
    margin-bottom: 2.5mm;
    color: #fde047;
  }}
  .header h1 {{
    font-size: 28pt;
    line-height: 1.13;
    font-weight: 800;
    margin-bottom: 2.5mm;
  }}
  .authors {{
    font-size: 13.5pt;
    color: #e2e8f0;
    font-weight: 500;
  }}
  .kpi-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 3.5mm;
  }}
  .kpi-box {{
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.28);
    border-radius: 4.5mm;
    padding: 3.5mm 5mm;
    text-align: center;
  }}
  .kpi-val {{
    font-size: 22pt;
    font-weight: 800;
    color: #fde047;
    line-height: 1.08;
  }}
  .kpi-lbl {{
    font-size: 10.5pt;
    color: #f1f5f9;
    margin-top: 1mm;
  }}

  /* 4-PILLAR INTRO (CONTEXTO / PROBLEMATICA / PROPUESTA / APORTE) */
  .pillar-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr 1fr 1.15fr;
    gap: 5.5mm;
  }}
  .pillar {{
    background: white;
    border: 1px solid #cbd5e1;
    border-top: 5px solid #1e3a8a;
    border-radius: 5mm;
    padding: 4mm 6mm;
    box-shadow: 0 1.5mm 4mm rgba(15,23,42,0.05);
  }}
  .pillar.prob {{ border-top-color: #dc2626; }}
  .pillar.prop {{ border-top-color: #059669; }}
  .pillar.apor {{ border-top-color: #d97706; background: #fffbeb; border-color: #fde68a; }}
  .pillar-head {{
    font-size: 13.5pt;
    font-weight: 800;
    color: #1e3a8a;
    margin-bottom: 1.8mm;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .pillar.prob .pillar-head {{ color: #b91c1c; }}
  .pillar.prop .pillar-head {{ color: #047857; }}
  .pillar.apor .pillar-head {{ color: #b45309; }}
  .pillar p {{
    font-size: 10.7pt;
    line-height: 1.3;
    color: #1e293b;
  }}
  .pill-tag {{
    font-size: 9pt;
    padding: 0.8mm 3mm;
    border-radius: 8mm;
    background: #eff6ff;
    color: #1d4ed8;
    font-weight: 700;
  }}
  .pillar.prob .pill-tag {{ background: #fef2f2; color: #b91c1c; }}
  .pillar.prop .pill-tag {{ background: #ecfdf5; color: #047857; }}
  .pillar.apor .pill-tag {{ background: #fef3c7; color: #b45309; }}

  /* CARDS */
  .card {{
    background: white;
    border: 1.2px solid #cbd5e1;
    border-radius: 6mm;
    padding: 5.5mm 8mm;
    box-shadow: 0 2mm 5mm rgba(15,23,42,0.05);
    display: flex;
    flex-direction: column;
    gap: 3mm;
  }}
  .card-title {{
    font-size: 15.5pt;
    font-weight: 800;
    color: #1e3a8a;
    border-bottom: 2px solid #e2e8f0;
    padding-bottom: 2mm;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}
  .badge {{
    font-size: 10.5pt;
    background: #eff6ff;
    color: #1d4ed8;
    border: 1px solid #bfdbfe;
    padding: 1mm 4mm;
    border-radius: 10mm;
    font-weight: 700;
  }}

  .row-2col {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8mm;
  }}
  .row-full {{
    width: 100%;
  }}

  .eq-box {{
    background: #f8fafc;
    border-left: 4px solid #2563eb;
    border-radius: 3mm;
    padding: 3mm 5mm;
    font-family: "Cambria Math", "Times New Roman", serif;
    font-size: 14pt;
    line-height: 1.42;
    color: #0f172a;
  }}
  .eq-sub {{
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 11pt;
    color: #334155;
    margin-top: 1.5mm;
  }}

  .mini-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 11.2pt;
  }}
  .mini-table th {{
    background: #1e3a8a;
    color: white;
    padding: 2mm 3mm;
    text-align: center;
    font-weight: 700;
  }}
  .mini-table td {{
    padding: 1.8mm 3mm;
    border-bottom: 1px solid #e2e8f0;
    text-align: center;
    font-weight: 600;
  }}
  .mini-table td:first-child {{
    text-align: left;
    font-weight: 700;
    color: #1e293b;
  }}
  .hl-red {{ color: #b91c1c; font-weight: 800; background: #fef2f2; }}
  .hl-green {{ color: #047857; font-weight: 800; background: #ecfdf5; }}

  /* CONCLUSIONS */
  .concl-wrap {{
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 7mm;
  }}
  .concl-card {{
    background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
    border-top: 5px solid #1e3a8a;
    border-radius: 5mm;
    padding: 4.5mm 7mm;
    border-left: 1px solid #cbd5e1;
    border-right: 1px solid #cbd5e1;
    border-bottom: 1px solid #cbd5e1;
  }}
  .concl-card.red {{ border-top-color: #dc2626; }}
  .concl-card.green {{ border-top-color: #059669; }}
  .concl-card h3 {{
    font-size: 13.5pt;
    font-weight: 800;
    margin-bottom: 1.5mm;
    color: #0f172a;
  }}
  .concl-card p {{
    font-size: 11.2pt;
    line-height: 1.32;
    color: #334155;
  }}

  /* REFERENCES */
  .refs-box {{
    background: white;
    border: 1px solid #cbd5e1;
    border-left: 5px solid #1e3a8a;
    border-radius: 4.5mm;
    padding: 3.5mm 7mm;
  }}
  .refs-title {{
    font-size: 11.5pt;
    font-weight: 800;
    color: #1e3a8a;
    margin-bottom: 1.2mm;
  }}
  .refs-cols {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1.5mm 10mm;
    font-size: 9.2pt;
    line-height: 1.25;
    color: #334155;
  }}
  .meta-foot {{
    display: flex;
    justify-content: space-between;
    font-size: 10pt;
    color: #475569;
    padding: 0 3mm;
  }}
</style>
</head>
<body>
<div class="poster">

  <!-- HEADER -->
  <div class="header">
    <div>
      <div class="symposium-tag">First International Symposium on Nonlinear Analysis and Differential Equations · UNMSM · 15 dic. 2026</div>
      <h1>Sobredispersión y dinámica estocástica no lineal en sistemas respiratorios acoplados: transición de fase antes y después de la COVID-19</h1>
      <div class="authors">Autor: <b>Jhovany Calixto</b> (jhovany.calixto@unmsm.edu.pe) · Facultad de Ciencias Matemáticas, Universidad Nacional Mayor de San Marcos · Área: EDO / Análisis No Lineal / Matemática Aplicada</div>
    </div>
    <div class="kpi-grid">
      <div class="kpi-box"><div class="kpi-val">2.34M</div><div class="kpi-lbl">Registros semanales (2000–25)</div></div>
      <div class="kpi-box"><div class="kpi-val">1,891</div><div class="kpi-lbl">Distritos · 25 departamentos</div></div>
      <div class="kpi-box"><div class="kpi-val">b ≈ 1.42</div><div class="kpi-lbl">Ley de Taylor (R² = 0.95)</div></div>
      <div class="kpi-box"><div class="kpi-val">×4.9</div><div class="kpi-lbl">Salto N₂/I Post-COVID</div></div>
    </div>
  </div>

  <!-- 1. CONTEXTO | 2. PROBLEMATICA | 3. PROPUESTA | 4. APORTE DEL AUTOR -->
  <div class="pillar-grid">
    <div class="pillar">
      <div class="pillar-head"><span>1. Contexto</span><span class="pill-tag">MINSA 2000–25</span></div>
      <p>La vigilancia de IRAS suma <b>2.34M</b> reportes semanales en <b>1,891 distritos</b> y <b>25 regiones</b> del Perú, con marcada estacionalidad Costa–Selva–Sierra y registro acoplado (&lt;5 y 60+) desde 2006.</p>
    </div>
    <div class="pillar prob">
      <div class="pillar-head"><span>2. Problemática</span><span class="pill-tag">Falla EDO clásica</span></div>
      <p>Los modelos deterministas/Poisson (<b>σ² = μ</b>) fallan por: <b>(i)</b> sobredispersión extrema (<b>VMR &gt; 3,200</b>), <b>(ii)</b> forzado bi-armónico (<b>52s+26s</b>) y <b>(iii)</b> quiebre no estacionario post-COVID.</p>
    </div>
    <div class="pillar prop">
      <div class="pillar-head"><span>3. Propuesta</span><span class="pill-tag">EDEs de Itô</span></div>
      <p>Formular un sistema acoplado <b>I(t) → N₁(t), N₂(t)</b> en EDEs de Itô con difusión estimada vía <b>Taylor</b> + <b>Kramers–Moyal</b>, midiendo transición de fase entre <b>Pre</b>, <b>COVID</b> y <b>Post</b>.</p>
    </div>
    <div class="pillar apor">
      <div class="pillar-head"><span>4. Aporte del Autor</span><span class="pill-tag">Contribución</span></div>
      <p><b>(a)</b> Deducción empírica de difusión híbrida (<b>p ≈ 0.83</b>) sin asumir Poisson; <b>(b)</b> detección de <b>transición crítica 2020</b> e <b>inversión N₂ &gt; N₁</b> (×4.9); <b>(c)</b> saneamiento de <b>164.9k</b> duplicados y código Euler–Maruyama reproducible.</p>
    </div>
  </div>

  <!-- 5. MODELO MATEMATICO | 6. HERRAMIENTAS Y RESOLUCION + TAYLOR -->
  <div class="row-2col" style="height: 254mm;">
    <div class="card">
      <div class="card-title">
        <span>5. Modelo Matemático: Sistema de EDEs de Itô Acoplado</span>
        <span class="badge">Ruido Multiplicativo Híbrido</span>
      </div>
      <div style="height: 82mm;">{s_diag}</div>
      <div class="eq-box">
        <i>dI</i> = [ <i>r</i><sub>I</sub>(<i>t</i>) <i>I</i>(1 − <i>I</i>/<i>K</i><sub>I</sub>) − (α₁ + α₂)<i>I</i> ] <i>dt</i> + σ<sub>I</sub> <i>I</i><sup><i>p</i><sub>I</sub></sup> <i>dW</i>₁<br>
        <i>dN</i>₁ = [ α₁<i>I</i> − γ₁<i>N</i>₁ ] <i>dt</i> + σ₁ <i>N</i>₁<sup><i>p</i>₁</sup> <i>dW</i>₂ &nbsp;&nbsp;|&nbsp;&nbsp;
        <i>dN</i>₂ = [ α₂<i>I</i> − γ₂<i>N</i>₂ ] <i>dt</i> + σ₂ <i>N</i>₂<sup><i>p</i>₂</sup> <i>dW</i>₃
        <div class="eq-sub"><b>Forzado bi-armónico:</b> <i>r</i><sub>I</sub>(<i>t</i>) = <i>r</i>₀[1 + ε₁cos(2π(<i>t</i>−φ)/52) + ε₂cos(4π(<i>t</i>−φ)/52)] &nbsp;|&nbsp; <b>Kramers–Moyal:</b> <i>M</i>₂(<i>x</i>) ∝ <i>x</i><sup>γ</sup> ⇒ <i>p</i> = γ/2</div>
      </div>
      <table class="mini-table">
        <thead>
          <tr><th>Indicador Nacional</th><th>Pre-COVID (06–19)</th><th>COVID (20–21)</th><th>Post-COVID (22–25)</th></tr>
        </thead>
        <tbody>
          <tr><td>Media I(t) / VMR(I)</td><td>58,685 / 3,297</td><td class="hl-red">15,580 / 4,606</td><td>38,359 / 1,941</td></tr>
          <tr><td>Dispersión NB k<sub>I</sub> / ACF₁(I)</td><td>17.80 / 0.896</td><td class="hl-red">3.38 / 0.952</td><td>19.77 / 0.917</td></tr>
          <tr><td>Intensidad σ̂<sub>I</sub> (p<sub>I</sub>=0.83)</td><td>0.689</td><td class="hl-red">0.803</td><td>0.543</td></tr>
          <tr><td>Razón N₂/I (60+) / D₂/N₂</td><td>0.358% / 6.56%</td><td class="hl-red">3.418% / 15.64%</td><td class="hl-green">1.756% / 7.10%</td></tr>
          <tr><td>Sincronización 25 dept. (ρ̄)</td><td>0.646</td><td class="hl-red">0.868 (2020: 0.957)</td><td class="hl-green">0.708</td></tr>
        </tbody>
      </table>
    </div>

    <div class="card">
      <div class="card-title">
        <span>6. Herramientas, Resolución y Ley de Taylor (1,891 Distritos)</span>
        <span class="badge">Python 3.15 · DFT · OLS · Euler–Maruyama</span>
      </div>
      <div style="height: 60mm;">{s_pipe}</div>
      <div style="flex: 1; min-height: 0;">{s_tay}</div>
    </div>
  </div>

  <!-- 7A. RESULTADOS: SERIE NACIONAL 2000-2025 -->
  <div class="card row-full" style="height: 184mm;">
    <div class="card-title">
      <span>7A. Resultados: Dinámica Nacional (2000–2025, 1,352 semanas) e Inversión por Edad</span>
      <span class="badge">Deduplicado por UBIGEO · N₂ &gt; N₁ desde 2020</span>
    </div>
    <div style="flex: 1; min-height: 0;">{s_ts}</div>
  </div>

  <!-- 7B. RESULTADOS: KRAMERS-MOYAL & FOURIER + SENALES CRITICAS -->
  <div class="row-2col" style="height: 196mm;">
    <div class="card">
      <div class="card-title">
        <span>7B. Difusión Kramers–Moyal y Espectro DFT</span>
        <span class="badge">g(x) ∝ x⁰·⁸³ &amp; Armónicos 52s / 26s</span>
      </div>
      <div style="flex: 1; min-height: 0;">{s_kmf}</div>
    </div>

    <div class="card">
      <div class="card-title">
        <span>7C. Señales de Transición Crítica (2006–2025)</span>
        <span class="badge">VMR · ACF₁ · Sincronización · Acoplamiento</span>
      </div>
      <div style="flex: 1; min-height: 0;">{s_ann}</div>
    </div>
  </div>

  <!-- 7D. RESULTADOS: FASE & VALIDACION + DESFASE REGIONAL -->
  <div class="row-2col" style="height: 186mm;">
    <div class="card">
      <div class="card-title">
        <span>7D. Retrato de Fase (I, N₂) y Validación Euler–Maruyama</span>
        <span class="badge">Separación de Atractores</span>
      </div>
      <div style="flex: 1; min-height: 0;">{s_phs}</div>
    </div>

    <div class="card">
      <div class="card-title">
        <span>7E. Heterogeneidad Espacial: Selva → Costa → Sierra</span>
        <span class="badge">2000–2019 · Amplitud máx/mín</span>
      </div>
      <div style="flex: 1; min-height: 0;">{s_reg}</div>
    </div>
  </div>

  <!-- 8. CONCLUSIONES E INTERPRETACION -->
  <div class="concl-wrap">
    <div class="concl-card">
      <h3>8A. Conclusión Matemática (Ruido Híbrido)</h3>
      <p>La Ley de Taylor (<b>b ≈ 1.42</b>) y Kramers–Moyal (<b>g(I) ∝ I⁰·⁸³</b>) convergen: la dinámica respira bajo <b>estocasticidad multiplicativa intermedia</b> (demográfica + climática), validando el marco de EDEs de Itô.</p>
    </div>
    <div class="concl-card red">
      <h3>8B. Transición de Fase Crítica (2020)</h3>
      <p>La pandemia indujo señales clásicas de bifurcación: desaceleración crítica (<b>ACF₁ = 0.957</b>), explosión de varianza (<b>VMR = 8,892</b>), colapso de <b>k<sub>I</sub> = 3.38</b> y sincronización forzada (<b>ρ̄ = 0.957</b>).</p>
    </div>
    <div class="concl-card green">
      <h3>8C. Interpretación Epidemiológica (2022–25)</h3>
      <p>El sistema migró a un <b>nuevo atractor</b> sin retorno: el acoplamiento adulto mayor <b>N₂/I creció ×4.9</b> (invirtiendo <b>N₂ &gt; N₁</b>), con mayor coherencia nacional (<b>ρ̄ = 0.708</b>) y desfase regional Selva → Sierra.</p>
    </div>
  </div>

  <!-- 9. REFERENCIAS BIBLIOGRAFICAS -->
  <div class="refs-box">
    <div class="refs-title">9. Referencias Bibliográficas</div>
    <div class="refs-cols">
      <div>
        [1] <b>MINSA – CDC Perú.</b> <i>Vigilancia Epidemiológica de Infecciones Respiratorias Agudas (IRA) 2000–2025</i>. Plataforma Nacional de Datos Abiertos del Perú (datosabiertos.gob.pe).<br>
        [2] <b>Taylor, L. R. (1961).</b> Aggregation, variance and the mean. <i>Nature</i>, 189, 732–735.<br>
        [3] <b>Friedrich, R., Peinke, J., Sahimi, M., &amp; Tabar, M. R. R. (2011).</b> Approaching complexity by stochastic methods: From biological systems to turbulence. <i>Physics Reports</i>, 506(4–5), 87–162. DOI: 10.1016/j.physrep.2011.05.003.
      </div>
      <div>
        [4] <b>Scheffer, M., Bascompte, J., Brock, W. A., et al. (2009).</b> Early-warning signals for critical transitions. <i>Nature</i>, 461(7260), 53–59.<br>
        [5] <b>Allen, L. J. S. (2017).</b> A primer on stochastic epidemic models: Formulation, numerical simulation, and analysis. <i>Infectious Disease Modelling</i>, 2(2), 128–142. DOI: 10.1016/j.idm.2017.03.001.<br>
        [6] <b>Kloeden, P. E., &amp; Platen, E. (1992).</b> <i>Numerical Solution of Stochastic Differential Equations</i>. Applications of Mathematics, Vol. 23, Springer. DOI: 10.1007/978-3-662-12616-5.
      </div>
    </div>
  </div>

  <div class="meta-foot">
    <span>Fuente: Datos Abiertos MINSA Perú — Vigilancia Epidemiológica de IRAS 2000–2025 (2,340,865 registros; 1,891 distritos).</span>
    <span>Implementación reproducible en Python puro (Euler–Maruyama Δt = 0.05 sem., DFT y Kramers–Moyal).</span>
  </div>

</div>
</body>
</html>
"""

    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)
    print("Poster HTML generado:", OUT_HTML)


if __name__ == "__main__":
    main()
