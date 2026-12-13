# Del promedio a la fluctuación
## Guía del póster para el congreso

**First International Symposium on Nonlinear Analysis and Differential Equations**
Universidad Nacional Mayor de San Marcos · 15 de diciembre de 2026

**Título del trabajo:**
> *Sobredispersión y dinámica estocástica no lineal en sistemas respiratorios acoplados: transición de fase antes y después de la COVID-19*

**Autor:** Jhovany Calixto · Facultad de Ciencias Matemáticas, UNMSM · jhovany.calixto@unmsm.edu.pe
**Área:** Ecuaciones Diferenciales Ordinarias / Análisis No Lineal / Matemática Aplicada

---

## Cómo leer este documento

Este texto explica el proyecto en tres capas:

1. **La historia corta** (resumen en 60 segundos): para cualquier persona.
2. **La problemática, la propuesta y el aporte** (secciones 2, 3 y 4): el corazón del póster.
3. **El detalle técnico y la trazabilidad** (anexos): ecuaciones, verificación de cifras, archivos y limitaciones.

No hace falta saber cálculo para entender las secciones 1 a 5. Las ecuaciones están siempre acompañadas de una traducción a lenguaje común.

---

## Resumen en 60 segundos

Cada semana, el Perú reporta cuántas personas tienen **infección respiratoria aguda (IRA)** y cuántas de ellas desarrollan **neumonía grave**, separando a los niños menores de 5 años y a los adultos de 60 y más. Visto como promedio, parece un sistema ordenado, con temporadas. Visto de cerca, es un sistema **muchísimo más irregular de lo que suponen los modelos clásicos**: la varianza real es miles de veces mayor que la que predice un modelo tipo Poisson.

La propuesta es un modelo matemático que no se limita a describir el promedio, sino que describe **cómo fluctúa** el sistema: un sistema de **ecuaciones diferenciales estocásticas (EDEs) de Itô** con tres componentes acoplados —IRA leve, neumonía grave en niños y neumonía grave en adultos mayores— y un ruido cuya intensidad crece con el número de casos. Los datos peruanos permiten estimar ese ruido en lugar de imponerlo: el exponente resulta **≈ 0.83**, un valor intermedio entre el ruido puramente demográfico (0.5) y el puramente ambiental (1.0).

Con ese modelo se comparan tres regímenes: antes, durante y después de la COVID-19. El resultado principal es que **2020 no fue un bajón pasajero**: fue una **transición crítica**, con las señales típicas de un sistema que cambia de estado (más memoria, más varianza, más sincronización entre regiones). Y el sistema **no regresó** en 2022–2025: quedó en un **nuevo equilibrio**, con menos IRA leve, más neumonía en adultos mayores y un acoplamiento hacia ese grupo casi **cinco veces mayor** que antes de la pandemia.

---

## Ficha rápida

| Elemento | Dato |
|---|---|
| **Fuente de datos** | Vigilancia Epidemiológica de IRAS, MINSA–CDC Perú (datos abiertos), 2000–2025 |
| **Volumen** | 2,340,865 registros semanales distritales |
| **Cobertura** | 1,891 distritos · 25 departamentos |
| **Ventana acoplada** | 2006–2025 (la serie de neumonía en 60+ empieza en 2006) |
| **Regímenes** | Pre-COVID 2006–2019 (728 semanas) · COVID 2020–2021 (104) · Post-COVID 2022–2025 (208) |
| **Herramientas** | EDEs de Itô, ley de Taylor, Kramers–Moyal, DFT, Euler–Maruyama, Python puro |
| **Hallazgo central** | 2020 actuó como transición crítica; 2022–2025 consolidó un nuevo régimen con inversión del acoplamiento hacia adultos mayores |

---

## 1. Contexto: qué se observó

### 1.1 El sistema que se estudia

Las **IRAs** son infecciones de las vías respiratorias: desde un resfriado hasta una neumonía. La vigilancia peruana las registra cada semana, distrito por distrito, y distingue dos desenlaces especialmente graves:

- **Neumonía en menores de 5 años** (`neumonias_men5`).
- **Neumonía en personas de 60 años o más** (`neumonias_60mas`).

Entre ambos extremos está el **reservorio de IRA leve o no neumónica** (`ira_no_neumonia`), que alimenta a los casos graves. La imagen útil es la de **tres depósitos conectados**: un depósito grande de casos leves que, en una fracción pequeña, se convierte en neumonía grave en niños o en adultos mayores.

### 1.2 Por qué estos datos son valiosos

- **Son largos:** 26 años (2000–2025), con 52 semanas por año.
- **Son finos:** 1,891 distritos, no solo promedios nacionales.
- **Son comparables:** la misma definición de vigilancia a lo largo del tiempo.
- **Incluyen un experimento natural trágico:** la irrupción de la COVID-19 en 2020, que alteró la circulación de virus, la atención médica, la notificación y el comportamiento de la población.

### 1.3 Lo que ya se sabía y lo que no

Se sabía que las IRAs tienen **estacionalidad** y que niños y adultos mayores son los grupos más vulnerables. No se sabía, con este nivel de detalle, **cómo escala la variabilidad** con el tamaño de la población, **qué tipo de ruido** gobierna el sistema ni **si la pandemia cambió de forma permanente** la relación entre los compartimentos.

Ese es el hueco que el trabajo intenta llenar.

---

## 2. Problemática: por qué el modelo clásico no alcanza

### 2.1 Tres síntomas que rompen el marco tradicional

**Síntoma 1 — Sobredispersión extrema.**
En un modelo de Poisson, la varianza es igual a la media: `varianza = media`. En los datos peruanos, la razón varianza/media (**VMR**) es del orden de **3,000 a 4,600**, y en 2020 llegó a **8,892**. Es decir, la varianza no es "parecida" a la media: es **miles de veces mayor**.

> **Ejemplo para una persona común.** Si en una semana el promedio nacional es de 58,685 casos de IRA, un modelo de Poisson predice una desviación típica de unos **242 casos**. La desviación real es de unos **13,900 casos**: unas **57 veces mayor**. El sistema no se comporta como una suma de casos independientes; se comporta como un sistema con brotes, memoria y shocks comunes.

**Síntoma 2 — Estacionalidad de dos ondas.**
El análisis espectral (DFT) de la serie 2000–2019 muestra dos picos dominantes: uno en **52 semanas** (ciclo anual) y otro en **26 semanas** (segunda onda semestral). Un modelo con una sola temporada sinusoidal no captura esa estructura. El modelo propuesto usa un forzado **bi-armónico**:

$$
r_I(t) = r_0\left[1 + \varepsilon_1\cos\!\left(\frac{2\pi(t-\phi)}{52}\right) + \varepsilon_2\cos\!\left(\frac{4\pi(t-\phi)}{52}\right)\right].
$$

En palabras simples: la "fuerza" con la que entran casos leves no es constante; sube y baja dos veces al año, con distinta amplitud.

**Síntoma 3 — Quiebre no estacionario en 2020.**
Los modelos clásicos suponen que los parámetros no cambian. Pero en 2020 el sistema cambió de nivel, de variabilidad, de memoria y de relación entre grupos de edad. Un modelo calibrado con 2006–2019 **falla** al aplicarse a 2020–2025, porque ya no describe el mismo sistema.

### 2.2 Por qué esto es un problema matemático, no solo descriptivo

Una EDO determinista (por ejemplo, un modelo SIR clásico) describe **trayectorias promedio**. Si la variabilidad real es enorme, el modelo puede acertar el promedio y, aun así, **subestimar gravemente el riesgo** de semanas extremas. En salud pública, las decisiones no se toman con el promedio: se toman con la probabilidad de que haya un pico que desborde camas, oxígeno o personal.

Además, la forma en que la variabilidad crece con el tamaño (**ley de Taylor**) y la forma del ruido (**exponente p**) son propiedades estructurales del sistema. Si no se estiman, cualquier simulación es arbitraria: se estaría inventando el ruido.

### 2.3 Por qué importa en la práctica

- **Planificación hospitalaria:** camas, oxígeno, ventiladores y turnos dependen de los picos, no de la media.
- **Alertas tempranas:** si el sistema se acerca a un cambio de régimen, la varianza y la autocorrelación suelen subir antes de que el cambio sea visible en el promedio.
- **Priorización por edad:** si el acoplamiento hacia adultos mayores se multiplicó, la respuesta (vacunación, control, comunicación) debe reflejarlo.
- **Desigualdad territorial:** la onda epidémica no llega al mismo tiempo a la selva, la costa y la sierra.

### 2.4 Las tres preguntas del trabajo

1. **¿Cómo escala la variabilidad con la media?** → ley de Taylor en 1,891 distritos.
2. **¿Qué tipo de ruido gobierna el sistema?** → exponente `p` vía Kramers–Moyal.
3. **¿Hubo un cambio de régimen en 2020 y el sistema regresó?** → indicadores de transición crítica (varianza, memoria, sincronización, acoplamiento) en tres ventanas.

---

## 3. Propuesta: un modelo con "ruido que depende del tamaño"

### 3.1 La idea en una imagen

Imagínese **tres tanques conectados**:

- **Tanque I:** IRA leve o no neumónica. Es el reservorio grande. Recibe casos por contagio y estacionalidad, y pierde casos porque la gente se recupera o porque una fracción progresa a neumonía.
- **Tanque N₁:** neumonía grave en menores de 5 años. Se llena desde `I` a una tasa `α₁` y se vacía a una tasa `γ₁`.
- **Tanque N₂:** neumonía grave en personas de 60+. Se llena desde `I` a una tasa `α₂` y se vacía a una tasa `γ₂`.

La novedad no es el dibujo, sino **cómo se mueve el agua**: además del flujo determinista, cada tanque recibe **golpes aleatorios** cuya intensidad depende de cuántos casos haya. No es un ruido fijo: es un **ruido multiplicativo** (también llamado ruido de estado), porque un sistema con más casos tiene más margen para fluctuar.

### 3.2 El sistema de EDEs de Itô

Para el público matemático, el modelo es:

$$
\begin{aligned}
dI(t) &= \Big[ r_I(t)\,I(t)\Big(1-\frac{I(t)}{K_I}\Big) - (\alpha_1+\alpha_2)\,I(t) \Big]\,dt
        + \sigma_I\, I(t)^{p_I}\, dW_1(t),\\[2mm]
dN_1(t) &= \big[ \alpha_1\, I(t) - \gamma_1\, N_1(t) \big]\,dt
          + \sigma_1\, N_1(t)^{p_1}\, dW_2(t),\\[2mm]
dN_2(t) &= \big[ \alpha_2\, I(t) - \gamma_2\, N_2(t) \big]\,dt
          + \sigma_2\, N_2(t)^{p_2}\, dW_3(t).
\end{aligned}
$$

donde `W₁, W₂, W₃` son procesos de Wiener estándar (ruido blanco), `K_I` es la capacidad de carga del reservorio, `α₁, α₂` son las tasas de progresión hacia neumonía y `γ₁, γ₂` las tasas de salida.

> **Traducción a lenguaje común.** El cambio semana a semana de los casos leves depende de tres cosas: cuánto crece la infección, cuánto se frena al acercarse al límite de susceptibles y cuánto se va hacia neumonía. A eso se le suma un **golpe aleatorio** cuyo tamaño es proporcional a los casos elevados a `p_I`. Las neumonías graves ganan casos desde la IRA leve y pierden por recuperación o egreso, cada una con su propio ruido.

### 3.3 El corazón de la propuesta: estimar `p` en vez de suponerlo

El exponente `p` es la pieza clave. Distingue dos extremos conocidos:

| Valor de `p` | Interpretación | Ejemplo |
|---|---|---|
| `p = 0.5` | Ruido **demográfico** puro (tipo Poisson/Feller) | Muchos individuos independientes; la varianza crece como la media |
| `p = 1.0` | Ruido **ambiental** puro (multiplicativo) | Clima, contaminación, shocks comunes; la varianza crece como el cuadrado de la media |
| `0.5 < p < 1` | Ruido **híbrido** | Mezcla de ambos mecanismos |

El trabajo estima `p` por **dos caminos independientes** y comprueba que convergen:

**Camino A — Ley de Taylor (escala espacial).**
En los 1,891 distritos (con media y varianza positivas) se ajusta `varianza = a · media^b`. Si `b = 1`, el sistema es poissoniano; si `b = 2`, es multiplicativo puro. El resultado es `b ≈ 1.42` para IRA leve, con `R² = 0.95`. Es decir, al duplicar la media distrital, la varianza se multiplica por `2^1.42 ≈ 2.68` (no por 2, como en Poisson, ni por 4, como en el caso multiplicativo puro).

**Camino B — Kramers–Moyal (escala temporal).**
A partir de los incrementos semanales `ΔX_t = X_{t+1} - X_t` se calcula el segundo momento condicional:

$$
M_2(x) = \mathbb{E}\big[(\Delta X_t)^2 \mid X_t \approx x\big] \propto x^{\gamma}
\quad\Longrightarrow\quad
g(x) = \sigma\, x^{\gamma/2}, \quad p = \frac{\gamma}{2}.
$$

Los exponentes estimados son:

| Variable | `γ` (2006–2025) | `p = γ/2` | `R²` |
|---|---|---|---|
| IRA leve `I` | 1.657 | **0.83** | 0.969 |
| Neumonía <5 `N₁` | 1.320 | **0.66** | 0.921 |
| Neumonía 60+ `N₂` | 1.247 | **0.62** | 0.958 |

Que dos métodos distintos —uno espacial (Taylor) y otro temporal (Kramers–Moyal)— den exponentes compatibles es la **evidencia central** de que el ruido es híbrido y no poissoniano.

> **Idea para explicarlo en el congreso:** "No elegimos el ruido. Lo medimos. Y al medirlo por dos caminos independientes, ambos nos dicen lo mismo: el sistema está entre el ruido demográfico y el ambiental."

### 3.4 Cómo se comprueba el modelo

Se simula el sistema con el método de **Euler–Maruyama** (el equivalente estocástico del método de Euler), con paso `Δt = 0.05` semanas (20 subpasos por semana) y un *burn-in* de 104 semanas para eliminar el efecto de las condiciones iniciales.

La validación compara cuatro estadísticos entre datos reales y simulados: **media, VMR, parámetro de dispersión `k` y autocorrelación `ACF₁`**. El modelo reproduce el orden de magnitud y los patrones cualitativos; subestima parte de la dispersión extrema (ver sección 11, Limitaciones). Eso es esperable en un modelo fenomenológico calibrado por régimen, y se reporta con transparencia.

### 3.5 Qué es y qué no es esta propuesta

**Es:**
- Un modelo **fenomenológico** calibrado con datos: describe cómo fluctúa el sistema y cómo cambia entre regímenes.
- Un marco **interpretable**: cada parámetro tiene un significado (crecimiento, acoplamiento, salida, intensidad del ruido).
- Una herramienta de **diagnóstico de régimen** y de simulación de escenarios.

**No es:**
- Un modelo mecanístico completo de COVID-19 (no incluye vacunación, contactos, variantes ni movilidad).
- Un pronosticador de corto plazo semana a semana.
- Una prueba causal: es un estudio observacional. La pandemia **coincide** con el cambio; no se puede aislar experimentalmente.

---

## 4. Aporte del autor

### 4.1 Los tres aportes

**(a) Deducción empírica de una difusión híbrida (`p ≈ 0.83`), sin asumir Poisson.**
La literatura suele imponer un tipo de ruido. Aquí se **estima** a partir de los datos, con dos estimadores independientes (ley de Taylor y Kramers–Moyal) y se reportan estimaciones específicas por régimen y por compartimento. El resultado —ruido intermedio entre lo demográfico y lo ambiental— es una caracterización nueva del sistema respiratorio peruano.

**(b) Detección de una transición crítica en 2020 y de una inversión estructural posterior.**
Se combinan varias señales de alerta temprana: aumento de la varianza (`VMR` hasta 8,892), aumento de la memoria (`ACF₁` hasta 0.957), colapso del parámetro de dispersión (`k` de 17.8 a 3.38) y sincronización forzada de los 25 departamentos (`ρ̄` hasta 0.957). Además, se documenta que el sistema **no retorna**: en 2022–2025 se consolida un nuevo régimen con **N₂ > N₁** (adultos mayores por encima de niños) y un acoplamiento `N₂/I` **×4.9** respecto al pre-COVID.

**(c) Un pipeline reproducible y auditable.**
- Consolidación de **2,340,865** registros por la clave ubigeo-año-semana, integrando **164,900 filas adicionales** que el archivo original trae desagregadas por `sub_reg_nt`.
- Series nacionales y departamentales limpias, métricas anuales, tabla de Taylor distrital y simulación Euler–Maruyama.
- Código en **Python puro** (sin dependencias externas), póster en HTML/SVG editable y PDF listo para impresión.

### 4.2 La originalidad en una frase

> **Pasar de un modelo que describe el promedio a un modelo que describe la fluctuación, y usar esa fluctuación como instrumento para detectar el cambio de régimen del sistema respiratorio peruano.**

### 4.3 Qué no es aporte propio (para no sobreprometer)

Las EDEs de Itô, la ley de Taylor, la expansión de Kramers–Moyal, las señales de alerta temprana y el método de Euler–Maruyama son herramientas establecidas. El aporte es **la calibración empírica de esas herramientas al caso peruano**, la **integración de escalas** (distrito, departamento, país) y los **hallazgos específicos** sobre la transición y el nuevo régimen. Delimitar esto con honestidad fortalece la exposición.

### 4.4 Por qué encaja en un simposio de análisis no lineal

- La no linealidad no está solo en la deriva (crecimiento logístico y acoplamiento), sino en la **difusión dependiente del estado** (`I^p`).
- El trabajo conecta la teoría (Fokker–Planck, Kramers–Moyal, bifurcaciones) con **datos reales de gran escala**.
- La transición de 2020 es un ejemplo concreto de **cambio de régimen** en un sistema biológico acoplado, con señales observables de desaceleración crítica y sincronización.

---

## 5. Resultados clave en lenguaje simple

### 5.1 La tabla de los tres regímenes

| Indicador | Pre-COVID 2006–2019 | COVID 2020–2021 | Post-COVID 2022–2025 |
|---|---:|---:|---:|
| Semanas analizadas | 728 | 104 | 208 |
| Media semanal de IRA leve `I` | 58,685 | 15,580 | 38,359 |
| `VMR` de `I` (varianza/media) | 3,297 | **4,606** (pico 2020: **8,892**) | 1,941 |
| Dispersión binomial negativa `k_I` | 17.80 | **3.38** | 19.77 |
| Autocorrelación `ACF₁(I)` | 0.896 | **0.952** (2020: 0.957) | 0.917 |
| Intensidad estimada `σ̂_I` (`p=0.83`) | 0.689 | **0.803** | 0.543 |
| Media de neumonía <5 `N₁` | 639.1 | 161.9 | 542.0 |
| Media de neumonía 60+ `N₂` | 210.1 | 532.6 | **673.6** |
| Acoplamiento `N₁/I` | 1.089 % | 1.039 % | 1.413 % |
| Acoplamiento `N₂/I` | 0.358 % | **3.418 %** | **1.756 %** (2025: 2.426 %) |
| Letalidad `D₂/N₂` (60+) | 6.56 % | **15.64 %** | 7.10 % |
| Sincronización media `ρ̄` (25 dept.) | 0.646 | **0.868** (2020: **0.957**) | 0.708 |
| Eigenvalor líder normalizado `λ₁/25` | 0.672 | **0.876** | 0.729 |

> **Cómo leer la tabla.** `VMR > 1` indica sobredispersión: hay más variabilidad de la que permite Poisson. `k` más pequeño indica colas más pesadas y más agrupamiento. `ACF₁` mide cuánto se parece una semana a la anterior: más alto = más memoria. `ρ̄` mide cuánto se mueven juntas las 25 regiones: más alto = más sincronización. `λ₁/25` es el eigenvalor líder normalizado de la matriz de correlaciones entre departamentos; también se acerca a 1 cuando todos se mueven juntos.

### 5.2 La ley de Taylor en los 1,891 distritos

Ajuste `σ² = a · μ^b` por régimen (con todos los distritos con media y varianza positivas):

| Variable | Pre-COVID | COVID | Post-COVID |
|---|---|---|---|
| IRA leve | **b = 1.418** (R² = 0.950) | **b = 1.460** (R² = 0.927) | **b = 1.385** (R² = 0.955) |
| Neumonía <5 | b = 1.149 (R² = 0.967) | b = 1.178 (R² = 0.966) | b = 1.158 (R² = 0.973) |
| Neumonía 60+ | b = 1.115 (R² = 0.977) | b = 1.216 (R² = 0.973) | b = 1.155 (R² = 0.962) |

Los tres regímenes quedan entre `b = 1` (Poisson) y `b = 2` (multiplicativo puro), más cerca de 1.4 para la IRA leve. La relación es notablemente estable: la pandemia movió el nivel, pero no destruyó la ley de escala.

### 5.3 Cinco hallazgos, explicados sin tecnicismos

**1. El sistema es mucho más variable de lo que dice Poisson.**
La desviación típica real es decenas de veces mayor (y la varianza, miles de veces). Consecuencia: un modelo determinista puede acertar el promedio y, aun así, fallar en la gestión del riesgo.

**2. El ruido es híbrido, no puro.**
`p ≈ 0.83` para IRA leve, `0.66` para neumonía infantil y `0.62` para neumonía en adultos mayores. Hay una mezcla de mecanismos demográficos (muchos individuos) y ambientales (shocks comunes, clima, circulación viral).

**3. 2020 fue una transición crítica.**
Se observaron simultáneamente las señales clásicas: la varianza explotó, la memoria aumentó (el sistema "recuerda" más su estado anterior), la dispersión se concentró y las 25 regiones se sincronizaron. Ese conjunto de señales es consistente con un sistema que se acerca a un punto de cambio y lo cruza.

**4. El sistema no volvió: quedó en un nuevo régimen.**
En 2022–2025 la IRA leve es ~35 % menor que antes de la pandemia; la neumonía en 60+ supera a la de niños; el acoplamiento `N₂/I` es ~4.9 veces el pre-COVID; y la sincronización sigue por encima del nivel previo. El retrato de fase `(I, N₂)` muestra dos nubes separadas: pre y post no son el mismo atractor.

**5. La geografía importa y es accionable.**
La onda epidémica no llega al mismo tiempo a todo el país: los picos van de la **selva** (semanas 16-19) a la **costa** (20-23) y luego a la **sierra** (24-27), con una diferencia de **9 a 11 semanas** según la región y amplitudes que crecen de ~1.7× a ~2.6×. Eso permite preparar capacidad hospitalaria de forma escalonada.

### 5.4 Guía rápida de las figuras del póster

| Figura | Qué muestra | Qué debe mirar el público |
|---|---|---|
| **7A** | Serie nacional 2000–2025 e inversión por edad | El quiebre de 2020 y el cruce `N₂ > N₁` desde 2020 |
| **7B** | Kramers–Moyal y espectro DFT | La recta `M₂ ∝ x^1.66` y los picos en 52 y 26 semanas |
| **7C** | Señales de transición (VMR, ACF₁, acoplamiento) | El salto simultáneo de las tres señales en 2020 |
| **7D** | Retrato de fase y validación Euler–Maruyama | Dos atractores separados; simulación vs. datos |
| **7E** | Desfase regional selva → costa → sierra | Las semanas de pico y la amplitud creciente |
| **6** | Ley de Taylor distrital | Rectas con pendiente ~1.4, entre Poisson (1) y multiplicativo (2) |

---

## 6. Conclusiones

1. **Conclusión matemática (ruido híbrido).**
   La ley de Taylor (`b ≈ 1.42`) y Kramers–Moyal (`g(I) ∝ I^0.83`) convergen: la dinámica respiratoria está gobernada por **estocasticidad multiplicativa intermedia** (demográfica + ambiental). Esto valida el uso de EDEs de Itô con difusión dependiente del estado y descarta el supuesto poissoniano.

2. **Transición de fase crítica (2020).**
   La pandemia coincidió con señales clásicas de bifurcación: desaceleración crítica (`ACF₁ = 0.957`), explosión de varianza (`VMR = 8,892`), colapso de la dispersión (`k_I = 3.38`) y sincronización forzada (`ρ̄ = 0.957`).

3. **Nuevo atractor post-COVID (2022–2025).**
   El sistema no retornó al régimen previo: consolidó un equilibrio con menor IRA leve, mayor sincronización nacional y una **inversión estructural del acoplamiento hacia neumonía en adultos mayores** (`N₂/I` casi 5 veces mayor). La vigilancia y la planificación deben actualizarse a ese nuevo régimen.

---

## 7. Para qué sirve (aplicaciones)

- **Gestión de camas y oxígeno:** simular escenarios con la variabilidad real, no solo con el promedio.
- **Alertas tempranas:** monitorear `VMR`, `ACF₁` y sincronización como indicadores de estrés del sistema.
- **Campañas por edad:** el nuevo régimen prioriza a los adultos mayores, no solo a los niños.
- **Planificación territorial:** escalonar la respuesta de selva a sierra según el desfase observado.
- **Docencia e investigación:** un caso reproducible que conecta EDO/EDE, Fokker–Planck, Kramers–Moyal y datos abiertos.

---

## 8. Glosario para público general

| Término | Qué significa | Analogía |
|---|---|---|
| **IRA** | Infección respiratoria aguda | Desde un resfriado hasta una neumonía |
| **Neumonía** | Infección grave del pulmón | El "desenlace severo" de una IRA |
| **EDO** | Ecuación diferencial ordinaria | Receta determinista: dado el estado de hoy, predice el de mañana |
| **EDE** | Ecuación diferencial estocástica | La misma receta, pero con sacudidas aleatorias |
| **Proceso de Wiener** | Ruido blanco continuo | El "temblor" aleatorio del sistema |
| **Itô** | Convención para integrar ruido | Regla que evita que el ruido "adivine" el futuro |
| **Ruido multiplicativo** | Ruido cuya intensidad depende del estado | Cuantos más casos, más grande puede ser la sacudida |
| **`p`** | Exponente del ruido | `0.5` = demográfico; `1.0` = ambiental; `0.83` = híbrido |
| **VMR** | Varianza dividida por la media | `1` = Poisson; `>1` = sobredispersión |
| **Sobredispersión** | Más variabilidad de la esperada | Un bus que a veces lleva 10 y a veces 1,000 pasajeros |
| **Ley de Taylor** | `varianza ∝ media^b` | Cómo crece la dispersión al crecer el sistema |
| **Kramers–Moyal** | Expansión de los saltos semanales | Cómo se deduce el ruido a partir de los incrementos |
| **Fokker–Planck** | Ecuación de la densidad de probabilidad | La versión "en manchas" de la EDE |
| **`ACF₁`** | Autocorrelación de orden 1 | Cuánto se parece una semana a la anterior |
| **Transición de fase** | Cambio cualitativo de estado | El agua que hierve: el sistema cambia de régimen |
| **Atractor** | Región a la que el sistema tiende | El "valle" donde el sistema suele quedarse |
| **Sincronización** | Regiones que se mueven juntas | Coro que canta al unísono |
| **Binomial negativa `k`** | Modelo de conteos agrupados | `k` pequeño = más brotes y colas pesadas |
| **Euler–Maruyama** | Método numérico para EDEs | El "Euler" de las ecuaciones con ruido |
| **DFT** | Transformada de Fourier | Descompone la serie en ciclos (52 y 26 semanas) |
| **Letalidad `D₂/N₂`** | Defunciones entre casos graves | Qué proporción de neumonías graves en 60+ fallece |

---

## 9. Guion oral de dos minutos y preguntas del jurado

### 9.1 Guion (2 minutos)

> "El Perú registra cada semana, distrito por distrito, cuántas personas tienen infección respiratoria y cuántas desarrollan neumonía grave. Son 2.34 millones de registros, 1,891 distritos, 26 años.
>
> Si uno mira el promedio, el sistema parece ordenado. Si mira la varianza, descubre que es miles de veces mayor de lo que predice Poisson. Ese es el problema: los modelos clásicos describen el promedio, pero no el riesgo.
>
> La propuesta es un modelo de ecuaciones diferenciales estocásticas de Itô con tres compartimentos acoplados —IRA leve, neumonía en niños y neumonía en adultos mayores— y un ruido que crece con el número de casos. No imponemos el ruido: lo medimos con dos métodos independientes, la ley de Taylor en 1,891 distritos y Kramers–Moyal en el tiempo. Ambos coinciden: el exponente es 0.83, un ruido híbrido entre lo demográfico y lo ambiental.
>
> Con ese modelo comparamos tres regímenes. En 2020 aparecen todas las señales de una transición crítica: la varianza se dispara, la memoria aumenta, la dispersión se concentra y las 25 regiones se sincronizan. Y el sistema no vuelve: en 2022–2025 queda en un nuevo equilibrio, con menos IRA leve, más neumonía en adultos mayores y un acoplamiento casi cinco veces mayor hacia ese grupo.
>
> El aporte es triple: estimar el ruido sin supuestos, detectar la transición y demostrar que el nuevo régimen es estructural. Todo con datos abiertos y código reproducible."

### 9.2 Preguntas probables y respuestas breves

**¿Por qué no usar machine learning?**
Porque aquí interesa **entender el mecanismo y la incertidumbre**, no solo predecir. Una EDE da parámetros interpretables (crecimiento, acoplamiento, ruido) y permite simular escenarios. ML puede complementar, por ejemplo para pronóstico de corto plazo, pero no reemplaza el diagnóstico de régimen.

**¿Cómo sabe que el cambio de 2020 fue una transición y no un cambio de registro?**
Porque **varias señales independientes** cambian juntas y de forma persistente: varianza, memoria, dispersión y sincronización. Además, la inversión `N₂ > N₁` se mantiene cinco años. Aun así, es un estudio observacional: no se puede separar por completo el cambio real del cambio de notificación. Es una limitación explícita.

**¿Por qué `p = 0.83` y no `0.5`?**
Porque dos estimadores independientes —Taylor (`b = 1.42`) y Kramers–Moyal (`γ = 1.657`, `p = γ/2`) — dan valores compatibles, y el ajuste es alto (`R² ≈ 0.95–0.97`). Si el sistema fuera poissoniano, esperaríamos `b ≈ 1` y `p ≈ 0.5`. No es el caso.

**¿El modelo predice el futuro?**
No es un pronosticador de corto plazo. Es un modelo de **regímenes**: describe cómo fluctúa el sistema, diagnostica cuándo se acerca a un cambio y permite simular escenarios ("¿qué pasa si la varianza sube como en 2020?"). Para pronóstico se puede acoplar a filtros Bayesianos o a datos en tiempo real.

**¿Qué es exactamente el VMR?**
Varianza dividida por la media. Si `VMR = 1`, el sistema se comporta como Poisson. Si `VMR = 3,297`, la varianza es 3,297 veces la media: hay brotes y shocks que Poisson no puede representar.

**¿Los datos son confiables?**
Son datos abiertos oficiales del MINSA, con 26 años y cobertura distrital. Tienen limitaciones de notificación, y el archivo original trae filas desagregadas por `sub_reg_nt` que el pipeline consolida. La transparencia sobre esas decisiones es parte del aporte.

**¿Cuál es la novedad matemática?**
No es un teorema nuevo: es la **calibración empírica de una EDE con difusión dependiente del estado** a un sistema real de gran escala, con detección de transición crítica y caracterización de un nuevo atractor. El valor está en la conexión teoría–datos.

**¿Y si el cambio se debe a la vacunación o a las medidas no farmacológicas?**
Es posible que ambos contribuyan. El modelo no separa mecanismos; documenta el **cambio de régimen** y su persistencia. Atribuir causalidad requiere datos de vacunación, movilidad y circulación viral, que son trabajo futuro.

---

## 10. Inventario del proyecto y reproducibilidad

### 10.1 Archivos

| Archivo | Contenido | Filas / tamaño |
|---|---|---|
| `datos_abiertos_vigilancia_iras_2000_2025.csv` | Datos crudos del MINSA, delimitados por `;`, UTF-8 con BOM | 2,340,865 filas · 141.6 MB |
| `analisis_y_modelo_ede.py` | Pipeline completo: consolidación, series, métricas anuales, Taylor y simulación | ~10.8 KB |
| `simular_ede.py` | Recalibración rápida y simulación Euler–Maruyama con `σ` estimado de los datos | ~3.9 KB |
| `serie_nacional_semanal_2000_2025.csv` | Serie nacional semanal con régimen y ratios | 1,352 filas |
| `serie_departamental_semanal_2000_2025.csv` | Serie semanal por departamento | 33,800 filas |
| `metricas_anuales_transicion_2006_2025.csv` | Métricas anuales (VMR, `k`, ACF₁, acoplamiento, sincronización) | 20 filas |
| `taylor_distrital_regimenes.csv` | Media y varianza por distrito y régimen | 5,673 filas |
| `simulacion_ede_regimenes.csv` | Trayectorias simuladas por régimen | 1,040 filas |
| `generar_poster_a0.py` | Genera el póster HTML con SVG embebido | ~55 KB |
| `poster_A0.html` | Póster editable | 320 KB |
| `poster_A0.pdf` | Póster listo para impresión A0 | 2.2 MB |
| `poster_A0_vista_previa.png` | Vista previa | 677 KB |
| `estructura_poster.md` | Esquema y tablas del póster | 7.2 KB |

### 10.2 Cómo regenerar los resultados

```powershell
cd "C:\Users\sloty\Desktop\Nueva carpeta (14)\poster_congreso"

# 1) Pipeline completo (consolida 2.34M de filas; puede tardar unos minutos)
python analisis_y_modelo_ede.py

# 2) Simulación usada en la Figura 7D (rápida, < 1 s)
#    IMPORTANTE: ejecutar después del paso 1, porque ambos escriben
#    el mismo archivo simulacion_ede_regimenes.csv
python simular_ede.py

# 3) Póster HTML (luego imprimir el HTML en A0 para obtener el PDF)
python generar_poster_a0.py
```

> **Nota de orden:** `analisis_y_modelo_ede.py` y `simular_ede.py` escriben ambos `simulacion_ede_regimenes.csv`. La figura del póster (media post ≈ 34.7k) corresponde a la salida de `simular_ede.py`, que estima `σ` de los datos (`0.689`, `0.803`, `0.543`). Si se ejecuta solo el primer script, la simulación se sobrescribe con otra parametrización.

---

## 11. Limitaciones y trabajo futuro

### 11.1 Limitaciones (declararlas fortalece el trabajo)

1. **Estudio observacional.** No se puede afirmar causalidad: la pandemia coincide con el cambio, pero también cambiaron la notificación, la demanda de atención y las medidas de control.
2. **Calidad del dato.** El archivo original no es una tabla única por distrito-semana: contiene **164,900 filas adicionales** (117,852 claves con más de una fila) asociadas a distintos códigos `sub_reg_nt`. El pipeline las suma; conviene confirmar con el diccionario del MINSA que la suma es la operación correcta. Además, se excluyen las semanas 0 y 53 (8,012 filas, 0.34 %).
3. **Agregación semanal y nacional.** El modelo no resuelve la dinámica diaria ni una metapoblación espacial explícita; la geografía se analiza por correlación y desfase, no por acoplamiento mecanístico.
4. **Parámetros por régimen.** La calibración es por ventana, no continua. No se reportan intervalos de credibilidad bayesianos para todos los parámetros.
5. **Dispersión extrema.** La simulación reproduce la media y la memoria, pero **subestima el VMR**: por ejemplo, 2,314 frente a 3,297 en pre-COVID, y 960 frente a 1,941 en post-COVID. El modelo captura el mecanismo, no todos los extremos.
6. **Factores ausentes.** No incluye vacunación, movilidad, variantes, clima ni contactos por edad. El ruido es fenomenológico, no descompuesto por causa.
7. **Año 2015.** La letalidad anual en 60+ cae a 0.97 % (frente a 4.7–8.9 % en años vecinos), lo que sugiere subregistro de defunciones. No cambia las conclusiones, pero conviene revisarlo.
8. **Cambio de régimen y notificación.** La caída de IRA leve en 2020–2021 y su nivel post-COVID pueden reflejar tanto incidencia real como cambios de conducta y registro.

### 11.2 Trabajo futuro

- Inferencia bayesiana de parámetros con intervalos de credibilidad.
- Modelos con **cambio de régimen** (switching) o difusión dependiente del tiempo.
- Metapoblación espacial con acoplamiento entre departamentos.
- Incorporar vacunación, clima, movilidad y variantes como covariables.
- Pronóstico operativo con filtros de partículas y datos en tiempo real.
- Validación con otras fuentes (hospitalizaciones, defunciones, vigilancia centinela).

---

## 12. Referencias

1. **MINSA – CDC Perú.** *Vigilancia Epidemiológica de Infecciones Respiratorias Agudas (IRA) 2000–2025.* Plataforma Nacional de Datos Abiertos del Perú (datosabiertos.gob.pe).
2. **Taylor, L. R. (1961).** Aggregation, variance and the mean. *Nature*, 189, 732–735.
3. **Friedrich, R., Peinke, J., Sahimi, M., & Tabar, M. R. R. (2011).** Approaching complexity by stochastic methods: From biological systems to turbulence. *Physics Reports*, 506(4–5), 87–162. DOI: 10.1016/j.physrep.2011.05.003.
4. **Scheffer, M., Bascompte, J., Brock, W. A., et al. (2009).** Early-warning signals for critical transitions. *Nature*, 461(7260), 53–59.
5. **Allen, L. J. S. (2017).** A primer on stochastic epidemic models: Formulation, numerical simulation, and analysis. *Infectious Disease Modelling*, 2(2), 128–142. DOI: 10.1016/j.idm.2017.03.001.
6. **Kloeden, P. E., & Platen, E. (1992).** *Numerical Solution of Stochastic Differential Equations.* Applications of Mathematics, Vol. 23, Springer. DOI: 10.1007/978-3-662-12616-5.

---

## Anexo A. Verificación numérica y notas de trazabilidad

Las cifras del póster se verificaron contra los CSV del proyecto. Resultados de la auditoría:

| Verificación | Resultado |
|---|---|
| Filas del archivo crudo | 2,340,865 |
| Ubigeos distintos | 1,891 |
| Departamentos | 25 |
| Rango de años | 2000–2025 |
| Claves únicas ubigeo-año-semana | 2,175,965 |
| Filas adicionales por clave repetida | 164,900 (en 117,852 claves) |
| Duplicados exactos (misma clave + mismo `sub_reg_nt`) | 0 |
| Semanas 0 y 53 excluidas | 1 + 8,011 = 8,012 filas (0.34 %) |
| Semanas en la serie nacional | 1,352 |
| Semanas en la ventana acoplada | 1,040 (728 + 104 + 208) |
| Filas de la tabla de Taylor | 5,673 (3 × 1,891) |
| Filas de la simulación | 1,040 |

**Verificación de Taylor.** Para la IRA leve se reproducen exactamente con el criterio "media > 0 y varianza > 0" (1,873–1,890 distritos según el régimen, de los 1,891). Para neumonías el número de distritos incluidos es menor (hay distritos sin casos). Con filtros más restrictivos (por ejemplo, media > 0.5) las pendientes cambian; por eso conviene declarar el criterio en la leyenda de la figura.

**Verificación de ACF₁.** El valor 0.952 de COVID se reproduce al calcular la autocorrelación **solo entre semanas del mismo año** (0.9532), excluyendo el salto de la semana 52 a la semana 1. Con la serie concatenada completa el valor es 0.921. Es una decisión metodológica legítima, pero debe explicitarse.

**Verificación de VMR, `k` y medias.** Coinciden exactamente: 3,297.1 / 4,605.7 / 1,940.9; `k` = 17.80 / 3.38 / 19.77; medias 58,685.1 / 15,579.9 / 38,359.4.

**Verificación de acoplamiento y letalidad.** Coinciden: `N₂/I` = 0.358 % / 3.418 % / 1.756 %; `D₂/N₂` = 6.56 % / 15.64 % / 7.10 %.

**Verificación de la simulación.** La salida actual de `simular_ede.py` da medias de `I` de 55,562 / 9,873 / 34,683 y `σ̂` de 0.689 / 0.803 / 0.543. La figura 7D cita 34.7k para el período post, consistente con esta salida. El modelo reproduce bien pre y post en nivel, y subestima la caída de 2020 y la dispersión extrema; reportarlo así es más sólido que ocultarlo.

**Sobre `sub_reg_nt`.** No son duplicados exactos: son filas del mismo ubigeo-año-semana con distinto código de sub-registro (35 códigos distintos). La consolidación por suma es una decisión de diseño del pipeline. En el póster conviene hablar de **"consolidación de filas desagregadas"** más que de "duplicados", para ser preciso.

---

## Anexo B. Checklist para el día del congreso

- [ ] PDF A0 impreso o cargado en el sistema del congreso (revisar márgenes y legibilidad a 1 m).
- [ ] Vista previa en el celular para consulta rápida.
- [ ] Guion de 2 minutos ensayado (sección 9.1).
- [ ] Tres frases de respaldo: (i) `b ≈ 1.42` y `p ≈ 0.83`; (ii) `VMR` 3,297 → 8,892 → 1,941; (iii) `N₂/I` ×4.9.
- [ ] Aclarar siempre que es un estudio **observacional** y que "coincide con", no "demuestra que".
- [ ] Tener a mano la tabla de los tres regímenes y el glosario.
- [ ] QR o enlace al HTML/CSV si se quiere compartir (opcional).
- [ ] Llegar 15 minutos antes; probar el puntero y la resolución del proyector.

---

*Documento de apoyo preparado a partir de los archivos del proyecto (`poster_congreso`). Las cifras fueron verificadas contra los CSV generados; las decisiones metodológicas y sus límites se detallan en el Anexo A.*
