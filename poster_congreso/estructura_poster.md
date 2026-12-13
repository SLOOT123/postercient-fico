# Póster Científico — First International Symposium on Nonlinear Analysis and Differential Equations (UNMSM, 15 de diciembre de 2026)

**Título:**
> **Sobredispersión y dinámica estocástica no lineal en sistemas respiratorios acoplados: transición de fase antes y después de la COVID-19**

---

## 1. Resumen / Planteamiento del Problema
Los modelos epidemiológicos deterministas clásicos (EDO con incidencia de Poisson implícita) subestiman severamente la variabilidad observada en sistemas de vigilancia respiratoria real, donde la razón varianza/media ($\mathrm{VMR} = \sigma^2/\mu$) supera el orden de $10^3$. A partir de **2,340,865** registros semanales de vigilancia de IRAS en el Perú (`2000–2025`, **1,891 distritos** y **25 departamentos**; ventana acoplada completa `2006–2025` con grupos `<5` años y `60+` años), caracterizamos la **ley de escalamiento del ruido estocástico**, el **acoplamiento no lineal entre compartimentos respiratorios** y la **transición de fase inducida por la pandemia de COVID-19** en tres regímenes:
1. **Pre-COVID (`2006–2019`, 728 semanas)**
2. **Disrupción pandémica (`2020–2021`, 104 semanas)**
3. **Post-COVID (`2022–2025`, 208 semanas)**

---

## 2. Formulación Matemática: Sistema de EDEs de Itô Acoplado
Modelamos la dinámica semanal nacional mediante un sistema no autónomo de **Ecuaciones Diferenciales Estocásticas (EDEs) de Itô** acoplando el reservorio respiratorio leve $I(t)$ (`ira_no_neumonia`) con los compartimentos de neumonía severa pediátrica $N_1(t)$ (`neumonias_men5`) y en adultos mayores $N_2(t)$ (`neumonias_60mas`):

$$
\begin{aligned}
dI(t) &= \Big[ r_I(t)\, I(t)\Big(1 - \frac{I(t)}{K_I}\Big) - (\alpha_1 + \alpha_2)\, I(t) \Big]\, dt + \sigma_I\, I(t)^{p_I}\, dW_1(t), \\
dN_1(t) &= \big[ \alpha_1\, I(t) - \gamma_1\, N_1(t) \big]\, dt + \sigma_1\, N_1(t)^{p_1}\, dW_2(t), \\
dN_2(t) &= \big[ \alpha_2\, I(t) - \gamma_2\, N_2(t) \big]\, dt + \sigma_2\, N_2(t)^{p_2}\, dW_3(t),
\end{aligned}
$$

donde $W_1, W_2, W_3$ son procesos de Wiener estándar, $\alpha_1, \alpha_2$ representan las tasas de progresión/acoplamiento de IRA hacia neumonía severa, y el forzado estacional bi-armónico (identificado por DFT en la serie `2000–2019` con picos dominantes en **52** y **26 semanas**) viene dado por:

$$
r_I(t) = r_0 \left[ 1 + \varepsilon_1 \cos\!\left(\frac{2\pi(t - \phi)}{52}\right) + \varepsilon_2 \cos\!\left(\frac{4\pi(t - \phi)}{52}\right) \right].
$$

### Conexión con Fokker–Planck y Kramers–Moyal
A partir del segundo momento condicional de incrementos semanales $\Delta X_t = X_{t+1} - X_t$:

$$
M_2(x) = \mathbb{E}\big[(\Delta X_t)^2 \mid X_t \approx x\big] \propto x^{\gamma}, \qquad g(x) = \sigma\, x^{\gamma/2} \implies p = \frac{\gamma}{2},
$$

se distingue ruido demográfico puro ($p = 0.5$, tipo Poisson/Feller) de ruido ambiental multiplicativo puro ($p = 1.0$). Los exponentes estimados empíricamente (`2006–2025`) son intermedios, demostrando **ruido híbrido no lineal**:
* $I(t)$: $\gamma = 1.657$ ($R^2 = 0.969$) $\implies p_I \approx \mathbf{0.83}$
* $N_1(t)$: $\gamma = 1.320$ ($R^2 = 0.921$) $\implies p_1 \approx \mathbf{0.66}$ (en pre-COVID $\gamma = 1.776$, $p_1 \approx 0.89$)
* $N_2(t)$: $\gamma = 1.247$ ($R^2 = 0.958$) $\implies p_2 \approx \mathbf{0.62}$ (en pre-COVID $\gamma = 1.065$, $p_2 \approx 0.53$)

---

## 3. Resultados Empíricos Principales

### A. Ley de Potencia de Taylor en los 1,891 Distritos ($\sigma_u^2 = a\,\mu_u^b$)
| Variable | Pre-COVID (`2006–2019`) | COVID (`2020–2021`) | Post-COVID (`2022–2025`) |
|---|---|---|---|
| `ira_no_neumonia` | $b = 1.418$ ($R^2 = 0.950$) | **$b = 1.460$** ($R^2 = 0.927$) | $b = 1.385$ ($R^2 = 0.955$) |
| `neumonias_men5` | $b = 1.149$ ($R^2 = 0.967$) | $b = 1.178$ ($R^2 = 0.966$) | $b = 1.158$ ($R^2 = 0.973$) |
| `neumonias_60mas` | $b = 1.115$ ($R^2 = 0.977$) | **$b = 1.216$** ($R^2 = 0.973$) | $b = 1.155$ ($R^2 = 0.962$) |

### B. Transición de Fase Nacional: Sobredispersión, Memoria Crítica y Acoplamiento
| Indicador | Pre-COVID (`2006–2019`) | COVID (`2020–2021`) | Post-COVID (`2022–2025`) |
|---|---|---|---|
| Media semanal $I$ (`ira_no_neumonia`) | `58,685.1` | `15,579.9` | `38,359.4` |
| $\mathrm{VMR}_I$ / Dispersión Binomial Neg. $k_I$ | `3,297.1` / `17.80` | **`4,605.7` / `3.38`** *(pico `8,892` en 2020)* | `1,940.9` / `19.77` |
| Autocorrelación $\mathrm{ACF}_1(I)$ | `0.896` | **`0.952`** *(en 2020: `0.957`)* | `0.917` |
| Intensidad estocástica $\hat{\sigma}_I$ ($p_I=0.83$) | `0.689` | **`0.803`** | `0.543` |
| Media $N_1$ (`men5`) vs. $N_2$ (`60mas`) | `639.1` vs. `210.1` | `161.9` vs. `532.6` | **`542.0` vs. `673.6`** *(inversión)* |
| Acoplamiento $N_1/I$ y $N_2/I$ | `1.089%` / `0.358%` | `1.039%` / **`3.418%`** | `1.413%` / **`1.756%`** *(en 2025: `2.426%`)* |
| Letalidad $D_2/N_2$ (`60mas`) | `6.56%` | **`15.64%`** | `7.10%` |
| Sincronización 25 dept. ($\bar{\rho}$ / $\lambda_1/25$) en $I$ | `0.646` / `0.672` | **`0.868` / `0.876`** *(en 2020: `0.957`)* | `0.708` / `0.729` |

---

## 4. Cuatro Figuras Recomendadas para el Póster (con los CSV generados)
1. **Figura 1 — Serie temporal y transición de fase (`2000–2025`):** Graficar `ira_no_neumonia`, `neumonias_men5` y `neumonias_60mas` desde `serie_nacional_semanal_2000_2025.csv`, sombreando los tres regímenes y destacando la inversión $N_2 > N_1$ desde 2020–2025.
2. **Figura 2 — Ley de Taylor distrital ($\log_{10}\sigma^2$ vs. $\log_{10}\mu$):** Graficar desde `taylor_distrital_regimenes.csv` comparando las rectas de regresión ($b \approx 1.38\text{--}1.46$) frente a la referencia Poisson ($b=1$) y multiplicativa pura ($b=2$).
3. **Figura 3 — Indicadores de alerta temprana y sincronización espacial (`2006–2025`):** Graficar `ira_vmr`, `ira_acf1`, `n60_ira_pct` y `lambda1_norm_25dept` desde `metricas_anuales_transicion_2006_2025.csv` mostrando el salto crítico de 2020 y el nuevo atractor post-2022.
4. **Figura 4 — Validación del sistema EDE acoplado (Euler–Maruyama):** Comparar trayectorias reales (`serie_nacional_semanal_2000_2025.csv`) vs. simuladas (`simulacion_ede_regimenes.csv`) y retrato de fase $(I(t), N_2(t))$ antes y después de la COVID-19.

---

## 5. Conclusiones Clave para la Defensa Oral
* La vigilancia respiratoria peruana exhibe **sobredispersión no poissoniana robusta** gobernada por ruido multiplicativo intermedio ($p_I \approx 0.83$, exponente de Taylor $b \approx 1.42$), validando la necesidad de modelado mediante **EDEs no lineales**.
* La perturbación de 2020 indujo una **transición de fase crítica**: desaceleración crítica ($\mathrm{ACF}_1 \to 0.957$), explosión de varianza ($\mathrm{VMR} \to 8,892$), colapso del parámetro de dispersión ($k_I: 17.8 \to 3.38$) y sincronización forzada de los 25 departamentos ($\bar{\rho} \to 0.957$).
* El sistema **no retornó al atractor pre-pandémico** en `2022–2025`: consolidó un nuevo equilibrio con menor volumen leve ($I$ ~35% menor), mayor sincronización interdepartamental ($\bar{\rho} = 0.708$) y una **inversión estructural del acoplamiento hacia neumonía en adultos mayores** ($N_2/I$ casi 5 veces mayor que antes de la pandemia).
