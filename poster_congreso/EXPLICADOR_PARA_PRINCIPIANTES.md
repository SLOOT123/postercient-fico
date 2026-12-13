# Por qué el promedio te miente

## (y cómo un matemático peruano le puso números al azar de la tos)

**En una frase:** el promedio de casos de una enfermedad dice muy poco si no se sabe **cuánto se mueve** ese número semana a semana, y este trabajo mide ese movimiento con 26 años de datos del Perú para descubrir que el país entró en un estado nuevo después de la pandemia.

> **Cómo leer este documento (sin marearse).** Los capítulos 1, 2 y 3 no tienen ni una fórmula: son la historia, el vocabulario y las analogías. El capítulo 4 es la caja de herramientas matemática, desarmada tornillo por tornillo, y puedes saltarlo la primera vez. El capítulo 5 vuelve a contar todo de corrido, con números reales. Si eres periodista, médico, autoridad o simplemente curioso, con los capítulos 1 a 3 y el 5 ya tienes el 90 % de la idea.

---

## 1. ¿Por qué me importa esto?

Cada mañana tú ya usas este tema sin saberlo. Sales de casa a las 7:40 porque "normalmente" el camino al trabajo toma 20 minutos. Y casi todos los días llegas bien. Pero un día hay un accidente y tardas 50 minutos. Tú no planeaste con el **promedio** (20 minutos): planeaste con el **peor caso razonable** (salir con margen). Eso es exactamente lo que este trabajo hace con la salud pública: en vez de preguntar "¿cuál es el promedio de enfermos?", pregunta "¿qué tan grande puede ser la mala semana?".

Ahora cambia de escala. Imagina que eres el director de un hospital. Te dicen: "el promedio es 10 pacientes respiratorios por día". ¿Compras 10 camas? Si un día llegan 3 y otro día llegan 40, el promedio sigue siendo 10, pero el día de 40 el hospital se desborda, el oxígeno no alcanza y el personal se quiebra. El promedio, solo, es un dato peligrosamente incompleto.

Eso es lo que le pasa al Perú con las infecciones respiratorias. Antes de la pandemia el promedio semanal era de **58,685 casos leves**, y un modelo clásico predecía que las semanas se alejarían de ese promedio unos **242 casos**. En la realidad se alejaban unos **13,900**. Es decir: el desorden real era **57 veces mayor** de lo que el modelo estándar permite. Y en 2020 fue casi **100 veces** mayor.

Este documento explica, sin dar nada por sabido, cómo se mide ese "desorden", qué significan los números que aparecen en el póster (**0.83**, **1.42**, **3,297**, **4.9 veces**) y por qué la conclusión —que el Perú **no volvió** al estado anterior a la pandemia— es una afirmación matemática, no una impresión.

---

## 2. La caja de símbolos: todo lo que va a aparecer, en voz alta

Antes de cualquier fórmula, aquí está el alfabeto. Si en algún momento ves un símbolo raro, vuelve a esta tabla. **Nada de esto se da por sabido.**

| Símbolo | Se lee en voz alta | Qué es, en palabras llanas | Analogía |
|---|---|---|---|
| `x_i` | "equis sube i" | El dato número *i* de una lista. Si *i* = 3, es el tercer dato | La tercera boleta de la fila del supermercado |
| `n` | "ene" | Cuántos datos hay en total | Cuántas boletas hay en la fila |
| `Σ` | "sumatoria" | Sumar **todo** lo que venga después | Vaciar la canasta entera en el mostrador de una sola vez, en vez de ir uno por uno |
| `μ` | "mu" | El promedio (la media) | El gasto típico por boleta |
| `σ²` | "sigma cuadrado" | La varianza: el tamaño del desorden al cuadrado | Cuánto se desvían las boletas del gasto típico |
| `σ` | "sigma" | La desviación típica: la raíz de la varianza, ya en las mismas unidades que los datos | El "margen de error habitual", en soles y no en soles cuadrados |
| `√` | "raíz cuadrada" | El número que multiplicado por sí mismo da lo de adentro | Si el área de un cuadrado es 9, su lado es 3 |
| `×` | "por" | Multiplicar | — |
| `≈` | "aproximadamente igual" | Casi, redondeando | "Me debe como 20 soles" |
| `∝` | "proporcional a" | Crece en la misma dirección, con un factor fijo de por medio | Más harina, más pan: la receta no cambia |
| `log` | "logaritmo" | La operación que responde "¿a qué potencia hay que elevar 10 para obtener esto?" | Preguntar "¿cuántos ceros tiene este número?" |
| `e` | "e" | Un número fijo, 2.71828…, la base del crecimiento natural | El "número de la naturaleza" para crecimientos suaves |
| `π` | "pi" | 3.14159…, la razón entre el borde de un círculo y su diámetro | Una vuelta completa = 2π radianes |
| `cos` | "coseno" | Una onda que sube y baja suavemente entre 1 y −1 | La sombra de un punto que gira sobre un disco |
| `Δ` | "delta" | Un cambio pequeño: lo de después menos lo de antes | La diferencia entre el marcador del primer tiempo y el final |
| `d` | "de" (en `dI`) | Un cambio **infinitamente** pequeño | Un paso tan corto que ya no se puede dividir |
| `∫` | "integral" | Sumar infinitos pedacitos infinitamente pequeños | Rebanar el pan en lonchas de grosor cero y sumar el área de todas |
| `∂` | "de parcial" | Como `d`, pero cuando hay varias cosas que cambian a la vez y solo miras una | Subir la temperatura del horno sin tocar el tiempo de cocción |
| `E[…]` | "esperanza de" | El valor promedio que saldría si repitieras el experimento infinitas veces | El resultado promedio de lanzar un dado un millón de veces |
| `\|` | "dado que" | "Sabiendo que esto es cierto" | "Si sé que hoy es feriado, ¿cuánto gastaré?" |
| `∞` | "infinito" | Más grande que cualquier número que se te ocurra | Una carretera sin final |
| `→` | "tiende a" | Se acerca cada vez más a | Un carro que frena junto al semáforo |
| `Z` | "zeta" | Un número al azar sacado de una campana de Gauss (media 0, desviación 1) | Tirar un dado continuo, con la mayoría de tiros cerca de 0 |
| `W(t)` | "doble ve de te" | El "temblor" aleatorio acumulado en el tiempo | El camino que hace una persona mareada |
| `t` | "te" | El tiempo, medido en semanas | La semana número 1, 2, 3… |

Un aviso importante sobre `Σ`: cuando veas `Σ` con letras chiquitas debajo (`i = 1`) y arriba (`n`), se lee "suma desde el primer dato hasta el último". Es la orden de echar todo a la olla, no una operación misteriosa.

---

## 3. Los conceptos, uno por uno

### 3.1 El cuaderno gigante: qué son estos datos

Cada centro de salud del Perú anota, semana a semana, cuántas personas atendió por infección respiratoria. Alguien toma todos esos cuadernos y los junta en un archivo: eso es la **vigilancia epidemiológica**. El trabajo usa el registro oficial del Ministerio de Salud, abierto para cualquiera:

- **2,340,865** registros semanales (dos millones trescientos cuarenta mil).
- **1,891 distritos** de las **25 regiones** del país.
- Años **2000 a 2025**, con 52 semanas por año.

Tres detalles que importan:

**Está separado en tres grupos, y eso es a propósito.** El archivo distingue infección leve (el resfriado, la bronquitis: la mayoría se cura en casa), neumonía grave en niños menores de 5 años, y neumonía grave en personas de 60 años o más. ¿Por qué no sumar todo? Porque un niño y un abuelo no tienen las mismas defensas ni la misma suerte. Si los mezclas en un solo número, pierdes justo la información que sirve para decidir a quién proteger.

> **Analogía de la cocina.** Es como tener una olla grande de caldo, un plato para el niño y un plato para el abuelo. Si sirves todo en un mismo bol, no sabes a quién le tocó qué. El póster mantiene los tres recipientes separados y además estudia **cómo se pasa el caldo de uno a otro**.

**El archivo venía "en pedazos".** A veces el mismo distrito y la misma semana aparecían en dos filas, separadas por un código interno del sistema de registro. Eran **164,900 filas adicionales**. Unirlas sin contar dos veces ni perder casos es parte del trabajo, aunque no se vea en el póster. (Es el equivalente a descubrir que tu lista del mercado tiene "2 kilos de papa" y "2 kilos de papa" otra vez, y decidir si son dos sacos o el mismo anotado dos veces.)

**La serie de adultos mayores empieza en 2006.** Por eso, cuando el trabajo compara "antes, durante y después de la pandemia", la ventana "antes" arranca en 2006 y no en 2000. Comparar peras con peras exige que los tres grupos existan en los tres períodos.

### 3.2 El promedio: el número que todos miran y que casi nunca basta

**El promedio es el reparto justo.** Si en cinco semanas hubo 60 casos en total, el promedio es 12 por semana. Punto. Es el número que sale si "igualas" todas las semanas.

Su virtud: resume muchísimo en un solo número. Su defecto: **borra el desorden**. Un hospital que atiende 12, 12, 12, 12 y 12 pacientes está tranquilo. Otro que atiende 0, 0, 0, 0 y 60 tiene el mismo promedio y es un desastre. El promedio no distingue entre esos dos hospitales.

> **Analogía del río.** El promedio es la **profundidad media** del río. Un río de 1 metro de profundidad media puede ahogar a un niño si en la orilla hay un pozo de 3 metros. Cruzar guiándote por el promedio es la forma más rápida de descubrir que el promedio no era el problema.

### 3.3 La varianza y la desviación típica: el tamaño del desorden

Si el promedio es "dónde está el centro", la **varianza** es "cuánto se alejan los datos del centro". Se calcula así, en palabras: miras cuánto se aleja cada semana del promedio, elevas esa distancia al cuadrado (para que los alejamientos hacia arriba y hacia abajo no se cancelen), y promedias. El resultado es un número que **crece muy rápido** cuando hay semanas extremas.

Como queda en "unidades al cuadrado" (casos al cuadrado, que no significan nada físicamente), se le saca raíz cuadrada y se obtiene la **desviación típica**: el alejamiento "típico", ya en casos normales y corrientes.

> **Analogía del blanco de tiro.** El promedio es el centro del blanco. La varianza es qué tan dispersos están los tiros. Dos tiradores pueden tener el mismo centro y uno agrupar los tiros en 5 centímetros y el otro regarlos por toda la pared. Para el hospital, el segundo tirador es el peligroso.

**El dato que rompe el molde:** con un promedio de 58,685 casos, la desviación típica "esperable" sería 242. La real era 13,900. El desorden es 57 veces mayor. Y la varianza, como es el cuadrado, es **miles** de veces mayor. Guarda ese número.

### 3.4 El VMR: la varianza comparada con el promedio

Para no andar comparando números gigantes, los estadísticos usan un solo indicador: **VMR**, que es simplemente **varianza dividida por el promedio**.

- Si **VMR = 1**, el desorden es exactamente el que predice el modelo más simple (Poisson). Sistema "bien portado".
- Si **VMR > 1**, hay **sobredispersión**: hay más brotes, más picos y más colas gordas de lo que el modelo simple permite.
- Si **VMR < 1**, hay menos desorden del esperado (datos demasiado regulares, sospechosamente regulares).

En el Perú, el VMR de la infección leve fue **3,297** antes de la pandemia, subió a **4,606** en promedio durante 2020–2021 (con un pico anual de **8,892** en 2020) y bajó a **1,941** después. Traducido: en 2020, la varianza era casi **nueve mil veces** la media. No es "un poco más variable". Es otro planeta.

> **Analogía del bus.** Un bus "poissoniano" lleva 40 pasajeros, a veces 35, a veces 45. Un bus con VMR de 8,892 a veces lleva 3 pasajeros y a veces 3,000. La empresa que planifica flota con el promedio de 40 quiebra el día del colegio.

### 3.5 Poisson: el mundo ordenado en el que NO vivimos

**Poisson** es el nombre de un modelo de conteo que supone que cada caso es **independiente** de los demás, como lanzar una moneda muchas veces. Bajo ese supuesto, la varianza es igual a la media (VMR = 1). Es el modelo por defecto en muchísimos cálculos de salud.

¿Cuándo funciona? Cuando de verdad los eventos son independientes: llamadas a una central telefónica en hora tranquila, desintegraciones de átomos, errores de tipeo al azar.

¿Cuándo falla? Cuando hay **causas comunes**: un invierno fuerte, la vuelta al colegio, la contaminación del aire, un virus nuevo que entra al país. Esas cosas empujan a **todos** al mismo tiempo. Ahí los casos no llegan "de a uno": llegan **de a montón**.

> **Analogía del estadio.** Poisson es contar cuánta gente llega al estadio si cada persona decide por su cuenta. La realidad es que llegan en microbuses: 40 de golpe. El conteo total puede ser el mismo, pero el desorden es incomparablemente mayor.

Este trabajo no supone Poisson. Lo **pone a prueba** con los datos, y lo rechaza con evidencia.

### 3.6 La ley de Taylor: ¿cómo crece el desorden cuando crece el sistema?

Aquí viene una idea elegante. Si comparas **1,891 distritos** entre sí, puedes preguntarte: un distrito que tiene el doble de casos que otro, ¿tiene el doble de desorden, o más?

Esa relación se resume en una **pendiente** (un número que llamaremos `b`):

- `b = 1` → el desorden crece **igual** que el promedio. Mundo Poisson.
- `b = 2` → el desorden crece con el **cuadrado** del promedio. Mundo de shocks ambientales puros: si duplicas la gente, cuadruplicas la variación.
- `1 < b < 2` → mezcla.

En el Perú, para la infección leve, `b ≈ 1.42`. Al duplicar el promedio de un distrito, su varianza se multiplica por **2.68**, no por 2 ni por 4. En palabras: **el sistema es más desordenado cuanto más grande es, pero no de forma explosiva**. La relación es tan estable que se mantiene en los tres períodos (1.418 antes, 1.460 durante, 1.385 después), con una calidad de ajuste altísima (R² ≈ 0.95).

> **Analogía del equipo de fútbol.** Un equipo chico tiene jugadas simples. Un equipo grande no solo tiene más jugadas: tiene **más formas de equivocarse juntas**. El desorden crece, pero no al doble exacto.

Ese `1.42` es la primera de las dos pruebas independientes. La segunda viene ahora.

### 3.7 Kramers–Moyal y el exponente `p`: el tamaño de las sorpresas

Cambiemos de pregunta. En vez de comparar distritos (espacio), miremos **los saltos semana a semana** (tiempo): cuánto cambió el número de una semana a la siguiente.

Si el sistema es grandísimo, los saltos son grandes. ¿Pero **cuánto** más grandes? Esa relación se resume en un exponente, `p`, que funciona como una **perilla** entre dos extremos:

| Valor de `p` | Qué significa | Ejemplo cotidiano |
|---|---|---|
| `p = 0.5` | Ruido **demográfico**: cada persona es un caso independiente. Las sorpresas crecen como la raíz del tamaño | Mucha gente lanzando una moneda cada una |
| `p = 1.0` | Ruido **ambiental**: todo empuja a la vez. Las sorpresas crecen igual que el tamaño | Un aguacero que moja a toda la ciudad |
| `0.5 < p < 1` | Ruido **híbrido**: mezcla de los dos | Lo que se encontró en el Perú |

Los valores medidos: **0.83** para infección leve, **0.66** para neumonía en niños, **0.62** para neumonía en adultos mayores. Los tres están entre 0.5 y 1, y el más alto es el de la infección leve: tiene sentido, porque es el grupo más grande y el más expuesto a causas ambientales comunes.

Kramers–Moyal es el nombre del procedimiento que permite **deducir** ese exponente a partir de los datos, en vez de adivinarlo. La idea es: agrupa los momentos en que el sistema tenía "x" casos, mira cuánto saltó en promedio al día siguiente, y observa cómo ese salto depende de "x". Es como descubrir la receta de un plato probándolo en distintas cantidades.

> **Analogía del terremoto.** Si un edificio tiembla poco con un sismo pequeño y muchísimo con uno grande, la relación entre "tamaño del sismo" y "tamaño del temblor" te dice si el edificio es rígido, flexible o si está en riesgo de resonar. Aquí el "edificio" es el sistema respiratorio del país y el "sismo" es el tamaño de la epidemia.

**La prueba de fuego:** dos caminos completamente distintos —Taylor (espacial) y Kramers–Moyal (temporal)— dieron exponentes compatibles (1.42 y 0.83). Si el sistema fuera Poisson, ambos habrían dado 1 y 0.5. No fue así. Esa convergencia es el hallazgo central del trabajo.

### 3.8 Los tres tanques: qué es una ecuación diferencial estocástica

Imagina **tres tanques de agua conectados**:

- **Tanque grande (I):** infección leve. Es el reservorio. Recibe agua por contagio y temporada, y pierde por recuperación.
- **Tanque mediano (N₁):** neumonía grave en niños. Se llena desde el tanque grande a una tasa `α₁` y se vacía a una tasa `γ₁`.
- **Tanque mediano (N₂):** neumonía grave en adultos mayores. Igual, con `α₂` y `γ₂`.

Una **ecuación diferencial** es una receta que dice: "dado el nivel de agua de hoy, así estará mañana". Una **ecuación diferencial estocástica** (EDE) es la misma receta **más un temblor aleatorio**: además del flujo normal, a cada tanque le dan empujones impredecibles.

Aquí está la clave, y es la razón del título del póster: **los empujones no son siempre del mismo tamaño**. Si el tanque tiene 10 litros, el empujón es pequeño; si tiene 10,000, el empujón es enorme. Eso se llama **ruido multiplicativo** o **ruido de estado**: la intensidad del azar depende del estado del sistema. Y el exponente `p` que medimos antes es justamente el que dice **cuánto** depende.

> **Analogía del barco.** Un bote pequeño en el mar recibe olas pequeñas; un carguero recibe olas gigantes. No es que el mar sea más bravo para el carguero: es que un barco grande **atrapa más mar**. Así funciona el ruido multiplicativo. Y `p` dice si el barco atrapa "la raíz" del mar (0.5) o "todo el mar" (1).

Un detalle de honestidad intelectual: el modelo del póster es **fenomenológico**. Eso significa que describe **cómo** se comporta el sistema, sin pretender explicar cada mecanismo biológico (vacunas, variantes, movilidad, contacto entre personas). Es un mapa, no el terreno.

### 3.9 Euler–Maruyama: cómo se hace correr esto en una computadora

Una EDE es continua: el tiempo fluye sin parar. Una computadora no puede dar pasos infinitamente pequeños, así que **trocea el tiempo** en pedacitos (por ejemplo, 20 pedacitos por semana) y avanza pedacito a pedacito, sumando en cada uno el flujo normal más un golpe aleatorio.

Ese método se llama **Euler–Maruyama**, y es al mundo del azar lo que el método de Euler es al mundo determinista. Con él se construye un "Perú de mentira" que corre 26 años y luego se compara con el Perú real: si el de mentira reproduce el nivel, el ritmo de las olas y el tamaño del desorden, el modelo pasa la prueba.

> **Analogía del GPS.** El GPS no calcula tu ruta de forma perfecta y continua: te va diciendo "avanza 30 metros, gira". Si los pasos son muy grandes, te pasas de la esquina. Si son muy chicos, tardas una eternidad. Euler–Maruyama es elegir el tamaño de paso del GPS del azar.

Un detalle precioso: en el ruido, el paso se suma multiplicado por la **raíz** del tiempo, no por el tiempo. Por eso el azar "se acumula como la raíz": al cuadrado crece proporcional al tiempo. Es la razón matemática de que el error de una medición repetida mil veces mejore solo unas 31 veces (√1000) y no mil.

### 3.10 La memoria: ACF₁

¿Se parece la semana de hoy a la semana pasada? La **autocorrelación de orden 1** (ACF₁) mide exactamente eso, en una escala de −1 a 1:

- `ACF₁ ≈ 1`: el sistema tiene mucha memoria. Si hoy hay 1,000 casos, mañana habrá un número parecido.
- `ACF₁ ≈ 0`: no hay memoria. Hoy 1,000, mañana lo que sea.
- `ACF₁ < 0`: anticorrelación, patrón de diente de sierra (alto, bajo, alto, bajo).

El Perú tenía **0.896** antes de la pandemia y **0.957** en 2020. Parece un cambio pequeño, pero en esta escala es enorme: significa que el sistema se volvió **mucho más pegajoso**, más lento para cambiar de dirección.

> **Analogía del termostato.** Un sistema con memoria alta es un termostato lento: si prendes la calefacción, la casa sigue caliente un buen rato. Uno con memoria baja es una ducha vieja: mueves la llave y pasas de hielo a quemadura en un segundo.

Esta subida de la memoria es una de las **señales de alerta temprana** de un cambio de estado.

### 3.11 La sincronización: cuando las 25 regiones se vuelven un coro

Perú tiene 25 regiones. Normalmente cada una tiene su propia temporada: la selva empieza antes, la costa después, la sierra al final. Pero en 2020 **todas se movieron casi al mismo tiempo**. A eso se le llama **sincronización**, y se mide con la correlación promedio entre regiones (`ρ̄`, la letra griega "rho") y con un indicador relacionado, el **eigenvalor líder normalizado** (`λ₁/25`).

- `ρ̄ ≈ 0`: cada región baila su propia música.
- `ρ̄ ≈ 1`: las 25 regiones cantan al unísono, como un coro.

El valor pasó de **0.646** antes de la pandemia a **0.868** durante ella, con un pico de **0.957** en 2020. Traducción: el país dejó de tener 25 epidemias locales y tuvo **una sola epidemia nacional**.

> **Analogía del coro.** Si cada cantante sigue su propio ritmo, el coro suena a desastre pero es "libre". Cuando todos siguen al mismo director, suena potente y a la vez **frágil**: un error del director arruina todo. La sincronización alta es eficiente para el virus y peligrosa para el sistema de salud.

### 3.12 La binomial negativa y el parámetro `k`: medir los brotes

Hay un modelo de conteo que sí admite agrupamiento: la **binomial negativa**. Su parámetro `k` mide cuán "agrupados" vienen los casos:

- `k` grande (o infinito) → comportamiento casi Poisson, casos sueltos.
- `k` pequeño → **colas pesadas**: la mayoría de semanas son tranquilas y de vez en cuando hay un pico brutal. Es el mundo de los brotes.

El Perú pasó de `k = 17.80` antes de la pandemia a **`k = 3.38`** durante ella, y volvió a `19.77` después. Durante la pandemia el sistema se volvió **mucho más propenso a brotes extremos**.

> **Analogía de la piñata.** Con `k` grande, los caramelos caen de a uno, parejo. Con `k` chico, casi no cae nada y de pronto se rompe el palo y caen todos de golpe. El hospital necesita saber cuál de los dos mundos habita.

### 3.13 Las dos ondas del año

Si descompones la serie en ciclos (con una herramienta llamada **transformada de Fourier**, que separa la música en instrumentos), no aparece una sola temporada: aparecen **dos picos**, uno cada 52 semanas (anual) y otro cada 26 semanas (semestral). El sistema recibe **dos empujones estacionales al año**, no uno.

Por eso el modelo no usa una temporada de juguete, sino un **forzado bi-armónico**: una fórmula con dos ondas coseno sumadas. Si el modelo tuviera una sola onda, se perdería la mitad de la estacionalidad y las simulaciones quedarían desfasadas.

> **Analogía de la marea.** Una sola onda es la marea diaria. Dos ondas superpuestas son la marea más la corriente del río: a veces se suman (pleamar peligrosa) y a veces se restan.

### 3.14 Transición de fase y atractor: el agua que hierve y el valle donde se queda

**Transición de fase** es el nombre elegante para "cambio de estado". El agua no se convierte en hielo gradualmente: en un punto preciso cambia de estado. En un sistema complejo, la transición se reconoce porque **varias señales cambian juntas y de forma persistente**.

**Atractor** es el "valle" al que el sistema tiende a volver. Una canica en un bol siempre regresa al fondo. Si mueves el bol, la canica encuentra otro fondo.

La tesis del trabajo: en 2020 el sistema **cruzó** una transición (varianza explosiva, memoria alta, sincronización forzada, dispersión colapsada) y en 2022–2025 **no regresó** al valle anterior, sino que se instaló en uno nuevo: menos casos leves, más neumonía en adultos mayores, más sincronización. En el póster esto se ve como **dos nubes separadas** en el gráfico de retrato de fase: pre y post no son el mismo atractor.

> **Analogía del río que cambia de cauce.** Un río puede desbordarse una vez y volver a su cauce. O puede, tras una crecida enorme, **abrirse un cauce nuevo** y no volver nunca. El trabajo sostiene lo segundo, y lo sostiene porque cinco años después el cauce nuevo sigue ahí.

### 3.15 Señales de alerta temprana: el semáforo antes del choque

Los sistemas complejos suelen avisar antes de cambiar: la varianza sube, la memoria sube, la sincronización aumenta, el sistema se vuelve "lento" para recuperarse de los empujones. Ese fenómeno se llama **desaceleración crítica**.

Es como el motor de un carro que empieza a ratear antes de fundirse: no es el accidente, es el aviso. Si se monitorean esas señales, se puede tener un semáforo. Ese es el uso práctico más valioso del trabajo: no predecir el número exacto de la próxima semana, sino saber **en qué estado está el sistema**.

---

## 4. La matemática, desarmada pieza por pieza

> **Cómo está armada esta sección.** Cada ecuación trae: (1) la fórmula, (2) una tabla con **todos** sus símbolos, unidades y de dónde salen, (3) su traducción a una frase en español, (4) un ejemplo numérico con números redondos y toda la aritmética a la vista, y (5) qué pasa si un valor se va a cero, a negativo o a enorme. Nada se salta.

### 4.1 La media (el promedio)

**La ecuación:**

```
μ = (1/n) · Σ x_i
```

**Los símbolos:**

| Símbolo | Significa | Unidades | De dónde sale |
|---|---|---|---|
| `μ` | Media o promedio | casos por semana | Se calcula |
| `n` | Número de datos | adimensional (conteo) | Se cuenta |
| `x_i` | El dato número *i* | casos por semana | Del archivo del MINSA |
| `Σ` | Sumar todos los `x_i`, desde `i = 1` hasta `i = n` | casos | Operación |
| `1/n` | Repartir en partes iguales | adimensional | Operación |

**Traducción:** "Suma todos los casos de todas las semanas y repártelos en partes iguales entre las semanas". Dicho de otro modo: si todas las semanas hubieran tenido el mismo número, este sería `μ`.

**Ejemplo numérico.** Cinco semanas con 10, 12, 14, 11 y 13 casos.

1. Sumo: 10 + 12 + 14 + 11 + 13 = 60.
2. Cuento: `n = 5`.
3. Divido: 60 ÷ 5 = 12.
4. Resultado: **μ = 12 casos por semana**.

**Si un valor se va a los extremos:**

- **Cero casos todas las semanas:** μ = 0. Correcto, pero ojo: más adelante aparecerán divisiones por μ, y ahí el cero rompe todo (por eso el trabajo usa solo distritos con media positiva).
- **Valores negativos:** matemáticamente dan una media negativa, pero los casos no pueden ser negativos. Un negativo en la base sería **un error de digitación**, no un dato.
- **Un valor enorme:** si las semanas fueran 10, 12, 14, 11 y **10,000**, la media salta a 2,009.4. Un solo dato extremo arrastra el promedio. Esa fragilidad es una de las razones por las que el promedio solo no sirve.

### 4.2 La varianza y la desviación típica (el tamaño del desorden)

**Las ecuaciones:**

```
σ² = (1/n) · Σ (x_i − μ)²
σ  = √σ²
```

**Los símbolos:**

| Símbolo | Significa | Unidades | De dónde sale |
|---|---|---|---|
| `σ²` | Varianza | casos² (casos al cuadrado) | Se calcula |
| `σ` | Desviación típica | casos | Raíz de la varianza |
| `x_i − μ` | Cuánto se aleja cada semana del promedio | casos | Resta |
| `(…)²` | Elevar al cuadrado para que los alejamientos no se cancelen | casos² | Operación |
| `1/n` | Promediar esos cuadrados | adimensional | Operación |

**Traducción:** "Mide cuánto se aleja cada semana del promedio, eleva cada alejamiento al cuadrado, y promedia. La raíz te devuelve el alejamiento típico en casos normales". Dicho simple: **si σ crece, el sistema es más impredecible**.

**Ejemplo numérico.** Con los mismos datos (10, 12, 14, 11, 13) y μ = 12:

1. Alejamientos: 10−12 = −2; 12−12 = 0; 14−12 = +2; 11−12 = −1; 13−12 = +1.
2. Al cuadrado: 4; 0; 4; 1; 1.
3. Sumo: 4 + 0 + 4 + 1 + 1 = 10.
4. Divido: 10 ÷ 5 = **σ² = 2**.
5. Raíz: **σ = √2 ≈ 1.41 casos**.

Interpretación: las semanas se alejan del promedio "típicamente" 1.41 casos. Sistema muy ordenado.

Ahora el caso peruano, con las cifras reales del período pre-pandemia:

1. Media: μ = 58,685.
2. VMR = 3,297 (el dato del archivo), entonces σ² = 3,297 × 58,685 = **193,484,445**.
3. σ = √193,484,445 ≈ **13,910 casos**.
4. Comparación con Poisson: √58,685 ≈ **242 casos**.
5. Cociente: 13,910 ÷ 242 ≈ **57.5**.

De ahí sale el famoso "57 veces". Y como la varianza es el cuadrado, la razón de varianzas es 57.5² ≈ 3,306, que coincide con el VMR. **Los números del póster son consistentes entre sí**, y eso se puede verificar a mano.

**Si un valor se va a los extremos:**

- **Todas las semanas iguales:** todos los alejamientos son 0, entonces σ² = 0 y σ = 0. Cero desorden. El sistema es una máquina perfecta.
- **Valores negativos:** no aplica al cuadrado (siempre da positivo). Pero si la **media** es negativa, la fórmula sigue funcionando y el resultado es absurdo para conteos: señal de datos malos.
- **Un valor enorme:** con 10,000 entre los datos, σ² pasa de 2 a casi 16 millones. La varianza es **hipersensible** a los valores extremos: por eso es justo la herramienta adecuada para detectar picos, y también por eso hay que vigilar los errores de digitación antes de calcularla.

### 4.3 El VMR (varianza sobre media)

**La ecuación:**

```
VMR = σ² / μ
```

**Los símbolos:**

| Símbolo | Significa | Unidades | De dónde sale |
|---|---|---|---|
| `VMR` | Razón varianza-media (*variance-to-mean ratio*) | adimensional | Se calcula |
| `σ²` | Varianza | casos² | De 4.2 |
| `μ` | Media | casos | De 4.1 |

**Traducción:** "Cuántas veces más grande es el desorden que el promedio". Si el VMR vale 1, el sistema se comporta como Poisson. Si vale 3,297, la varianza es 3,297 veces la media.

**Ejemplo numérico.** Dos semanas: 50 y 150 casos.

1. μ = (50 + 150) ÷ 2 = 100.
2. Alejamientos: 50 − 100 = −50; 150 − 100 = +50.
3. Cuadrados: 2,500 y 2,500.
4. σ² = (2,500 + 2,500) ÷ 2 = 2,500.
5. VMR = 2,500 ÷ 100 = **25**.

Interpretación: el desorden es 25 veces el promedio. Ya es muchísimo para dos datos. El Perú real está en miles.

**Si un valor se va a los extremos:**

- **μ = 0:** división por cero. Indefinido. Por eso se excluyen distritos con media cero: no es un capricho estadístico, es que la fórmula **no existe** ahí.
- **VMR < 1:** menos desorden del esperado. Puede pasar por datos agregados o suavizados, y es una **bandera roja** de que algo se promedió de más.
- **VMR enorme (8,892):** el sistema está en régimen de brotes extremos. Es la firma de 2020.

### 4.4 La ley de Taylor (cómo escala el desorden con el tamaño)

**La ecuación:**

```
σ² = a · μ^b
```

y su versión "para dibujar una recta", tomando logaritmos:

```
log(σ²) = log(a) + b · log(μ)
```

**Los símbolos:**

| Símbolo | Significa | Unidades | De dónde sale |
|---|---|---|---|
| `σ²` | Varianza de un distrito | casos² | De los datos distritales |
| `μ` | Media de ese distrito | casos | De los datos distritales |
| `a` | Constante de escala (el "punto de partida") | casos^(2−b) | Se ajusta con los datos |
| `b` | **Pendiente de Taylor**: cómo crece el desorden | adimensional | Se ajusta con los datos |
| `μ^b` | Media elevada a la potencia `b` | casos^b | Operación |
| `log` | Logaritmo: convierte potencias en rectas | adimensional | Operación |

**Traducción:** "La varianza de un distrito crece como una potencia de su promedio. Si `b = 1`, crece igual (Poisson); si `b = 2`, crece al cuadrado (shocks ambientales); si está entre 1 y 2, hay mezcla". En la práctica, al tomar logaritmos la curva se vuelve una **recta**, y `b` es su pendiente: por eso el póster muestra "rectas con pendiente ~1.4".

**Ejemplo numérico.** Supongamos `a = 1` (para que la cuenta sea limpia) y `b = 1.42`, con un distrito de `μ = 100` casos.

1. `log(100) = 2` (porque 10² = 100).
2. Multiplico por la pendiente: 2 × 1.42 = 2.84.
3. Vuelvo a la escala normal: 10^2.84 = 10^2 × 10^0.84 = 100 × 6.92 ≈ **691.8**.
4. Entonces σ² ≈ 692 y σ = √692 ≈ **26.3 casos**.

Ahora la pregunta clave: si el distrito tuviera el **doble** de casos (μ = 200), ¿cuánto crece la varianza?

1. Razón de medias: 200 ÷ 100 = 2.
2. Razón de varianzas: 2^1.42.
3. Cuenta: 1.42 × log(2) = 1.42 × 0.693 = 0.984; e^0.984 ≈ **2.68**.
4. Conclusión: al duplicar el tamaño, la varianza se multiplica por **2.68**. Ni por 2 (Poisson) ni por 4 (ambiental puro).

**Si un valor se va a los extremos:**

- **b = 0:** la varianza es constante, no importa el tamaño del distrito. Un distrito de 10 y uno de 10,000 tendrían el mismo desorden. Biológicamente absurdo, y descartado por los datos.
- **b < 0:** los distritos grandes serían **más ordenados**. Nada en epidemiología sugiere eso; si aparece, es señal de un problema de datos o de una escala mal elegida.
- **b = 2:** varianza proporcional al cuadrado de la media. Es el techo del ruido ambiental puro.
- **b enorme (b = 5):** un distrito el doble de grande tendría 32 veces más varianza. El sistema sería ingobernable: cualquier brote local se convertiría en catástrofe. Los datos peruanos están lejos de eso, y eso es una buena noticia.

### 4.5 Kramers–Moyal y el exponente `p` (el tamaño de las sorpresas)

**Las ecuaciones:**

```
M₂(x) = E[ (ΔX)² | X ≈ x ]  ∝  x^γ
g(x)  = σ · x^(γ/2)
p     = γ / 2
```

**Los símbolos:**

| Símbolo | Significa | Unidades | De dónde sale |
|---|---|---|---|
| `M₂(x)` | Segundo momento: el salto al cuadrado promedio, **cuando** el sistema tenía `x` casos | casos² | Se calcula por tramos de `x` |
| `ΔX` | Salto semanal: casos de esta semana menos los de la anterior | casos | Resta de la serie |
| `E[· \| ·]` | Promedio sobre todos los casos que cumplen la condición | casos² | Promedio |
| `X ≈ x` | "Cuando el sistema tenía aproximadamente `x` casos" | casos | Agrupación en tramos |
| `∝` | "Es proporcional a": hay una constante multiplicando | adimensional | Relación |
| `γ` | Exponente de escala del segundo momento | adimensional | Se ajusta con los datos |
| `g(x)` | Intensidad del ruido cuando hay `x` casos | casos^(1−p) por √semana | Derivada de `M₂` |
| `σ` | Amplitud del ruido (constante) | depende de `p` | Se ajusta |
| `p` | **Exponente del ruido**: la perilla 0.5 → 1.0 | adimensional | `γ/2` |

**Traducción:** "El tamaño típico de las sorpresas semanales crece como una potencia del número de casos. `γ` mide ese crecimiento; `p = γ/2` lo traduce a la intensidad del ruido, en la escala donde 0.5 es demográfico y 1.0 es ambiental".

**Ejemplo numérico.** Con el valor peruano para infección leve, `γ = 1.657` (redondeemos a 1.66) y `σ` tomado como 0.689 (el valor estimado del póster). Sistema con `x = 1,000` casos:

1. `p = γ/2 = 1.657 ÷ 2 = 0.8285 ≈` **0.83**.
2. `x^p = 1000^0.83`. Cuenta: `log(1000) = 3`; `3 × 0.83 = 2.49`; `10^2.49 = 10² × 10^0.49 = 100 × 3.09 ≈` **309**.
3. Intensidad: `g = 0.689 × 309 ≈` **213** (casos por √semana).
4. Verificación del segundo momento: `x^γ = 1000^1.66`; `3 × 1.66 = 4.98`; `10^4.98 ≈` **95,500** casos².

Ahora la intuición: si el sistema **duplica** (x = 2,000):

1. `2^0.83 = e^(0.83 × 0.693) = e^0.575 ≈` **1.78**.
2. Las sorpresas crecen **78 %** cuando el sistema crece 100 %. Ni 41 % (que sería con `p = 0.5`) ni 100 % (con `p = 1`). Está en el medio, más cerca del extremo ambiental.

**Si un valor se va a los extremos:**

- **x = 0:** `0^0.83 = 0`, la intensidad del ruido se anula. Tiene sentido: si no hay casos, no hay nada que fluctuar. Es la razón de que el modelo no "invente" casos de la nada.
- **p = 0:** ruido constante, independiente del tamaño. Un pueblo de 10 y Lima tendrían el mismo temblor absoluto. Irreal.
- **p = 1:** ruido proporcional al tamaño (ambiental puro). Es el techo razonable.
- **p > 1:** las sorpresas crecerían **más rápido** que el sistema. Matemáticamente posible, pero llevaría a explosiones: el sistema podría saltar a infinito en tiempo finito. Los datos peruanos (0.62 a 0.83) están cómodamente por debajo.
- **p < 0:** los sistemas chicos serían más ruidosos que los grandes. Absurdo para conteos.

### 4.6 La binomial negativa y el parámetro `k` (medir los brotes)

**La ecuación:**

```
k = μ² / (σ² − μ)
```

**Los símbolos:**

| Símbolo | Significa | Unidades | De dónde sale |
|---|---|---|---|
| `k` | Parámetro de dispersión de la binomial negativa | adimensional | Se calcula |
| `μ` | Media | casos | De 4.1 |
| `σ²` | Varianza | casos² | De 4.2 |
| `σ² − μ` | El "exceso" de varianza sobre Poisson | casos² | Resta |

**Traducción:** "Cuánto exceso de varianza hay por encima de lo que Poisson permite. Si `k` es grande, los casos vienen sueltos; si `k` es pequeño, vienen en brotes con colas pesadas".

**Ejemplo numérico.** Con μ = 100 y σ² = 250 (un sistema moderadamente agrupado):

1. Numerador: 100² = 10,000.
2. Denominador: 250 − 100 = 150.
3. `k = 10,000 ÷ 150 =` **66.7**.

Y el caso peruano pre-pandemia:

1. `μ² = 58,685² ≈ 3,443,929,225`.
2. `σ² − μ = 193,484,445 − 58,685 ≈ 193,425,760`.
3. `k = 3,443,929,225 ÷ 193,425,760 ≈` **17.80**. Coincide con la tabla del póster. En 2020, con más varianza, `k` cayó a **3.38**.

**Si un valor se va a los extremos:**

- **σ² = μ (Poisson perfecto):** el denominador es cero, `k` se va a infinito. Correcto: "ningún agrupamiento".
- **σ² < μ (subdispersión):** `k` sale negativo, lo que no tiene interpretación en este modelo. Es una señal de que la binomial negativa no aplica.
- **σ² enorme:** `k` se acerca a 0. El sistema es puro brote. Con `k = 0.1`, la mayoría de las semanas serían casi vacías y de vez en cuando habría una catástrofe.

### 4.7 El sistema de tres ecuaciones (el corazón del modelo)

**Las ecuaciones:**

```
dI  = [ r_I(t)·I·(1 − I/K_I) − (α₁ + α₂)·I ] dt + σ_I·I^p_I · dW₁
dN₁ = [ α₁·I − γ₁·N₁ ] dt                     + σ₁·N₁^p₁ · dW₂
dN₂ = [ α₂·I − γ₂·N₂ ] dt                     + σ₂·N₂^p₂ · dW₃
```

(Si tu visor no dibuja bien las fórmulas, esto es literalmente: "el cambio de I es igual a su crecimiento menos lo que se va a neumonía, por el tiempo, más ruido; y lo mismo para N₁ y N₂".)

**Los símbolos:**

| Símbolo | Significa | Unidades | De dónde sale |
|---|---|---|---|
| `I` | Casos leves (reservorio) | casos | Variable de estado |
| `N₁` | Neumonía grave en menores de 5 | casos | Variable de estado |
| `N₂` | Neumonía grave en 60 y más | casos | Variable de estado |
| `dI`, `dN₁`, `dN₂` | Cambio instantáneo de cada tanque | casos | Incógnita |
| `t` | Tiempo | semanas | Variable independiente |
| `dt` | Pedacito de tiempo | semanas | Diferencial |
| `r_I(t)` | Tasa de crecimiento de la infección, **que cambia con la temporada** | 1/semana | Ver 4.11 |
| `K_I` | Capacidad de carga del reservorio (techo de susceptibles) | casos | Parámetro |
| `1 − I/K_I` | Freno logístico: cuanto más cerca del techo, menos crece | adimensional | Término |
| `α₁, α₂` | Tasas de progresión de leve a neumonía (niños / adultos) | 1/semana | Parámetro |
| `γ₁, γ₂` | Tasas de salida de neumonía (recuperación o egreso) | 1/semana | Parámetro |
| `σ_I, σ₁, σ₂` | Amplitud del ruido de cada tanque | según `p` | Se estima |
| `p_I, p₁, p₂` | Exponentes del ruido (0.83, 0.66, 0.62) | adimensional | De 4.5 |
| `W₁, W₂, W₃` | Procesos de Wiener: el "temblor" aleatorio acumulado | √semana | Azar |
| `dW` | Incremento infinitesimal de ese temblor | √semana | Azar |

**Traducción en una frase:** "El cambio de los casos leves es igual a cuánto crece la infección (con un freno cuando se acerca al techo) menos lo que se va a neumonía, todo multiplicado por el tiempo, **más un golpe aleatorio cuyo tamaño depende de cuántos casos haya**; y las neumonías ganan lo que sale del reservorio y pierden lo que se recupera, cada una con su propio golpe aleatorio".

**Ejemplo numérico.** Números redondos **inventados para que la cuenta se pueda seguir a mano** (no son los calibrados con datos): `I = 1,000`, `K_I = 50,000`, `r = 0.3`, `α₁ = 0.01`, `α₂ = 0.003`, `σ_I = 0.69`, `p_I = 0.83`, `dt = 1` semana.

1. **Crecimiento:** `r·I·(1 − I/K)` = 0.3 × 1,000 × (1 − 0.02) = 300 × 0.98 = **294**.
2. **Salida hacia neumonía:** `(α₁ + α₂)·I` = (0.01 + 0.003) × 1,000 = 0.013 × 1,000 = **13**.
3. **Deriva neta:** 294 − 13 = **+281 casos** por semana.
4. **Intensidad del ruido:** `σ_I · I^p` = 0.69 × 1,000^0.83 = 0.69 × 309 ≈ **213**.
5. **Si el azar sale neutro (`Z = 0`):** I pasa a 1,000 + 281 = **1,281**.
6. **Si sale un mal golpe (`Z = −1`):** 1,281 − 213 = **1,068**.
7. **Si sale un buen golpe (`Z = +1`):** 1,281 + 213 = **1,494**.

Eso es todo lo que hace la ecuación: un empujón fijo más un temblor. La magia está en que el temblor **crece con `I`**.

**Si un valor se va a los extremos:**

- **I = 0:** el crecimiento se anula, la salida se anula y el ruido también (`0^0.83 = 0`). El sistema **se queda en cero para siempre**. Traducción epidemiológica: sin casos no hay epidemia; el modelo no inventa brotes de la nada.
- **I > K_I:** el paréntesis `(1 − I/K)` se vuelve **negativo** y el crecimiento se convierte en decrecimiento. El sistema se autorregula: no puede crecer indefinidamente. Es el freno logístico.
- **α₁ + α₂ ≥ r:** toda la entrada se va a neumonía y el reservorio se apaga. Matemáticamente válido, epidemiológicamente extremo.
- **I enorme (10⁶):** el crecimiento es logístico (frena), pero el ruido crece como `I^0.83`, que es **casi lineal**. En sistemas gigantes, el azar domina sobre la tendencia. Eso explica por qué los países grandes tienen brotes más difíciles de controlar.
- **Parámetro negativo (α < 0):** significado imposible (una tasa de contagio negativa curaría gente). Si el ajuste lo sugiere, el modelo está mal especificado.

### 4.8 Euler–Maruyama (cómo se simula en la computadora)

**La ecuación:**

```
X(t + Δt) = X(t) + f(X(t))·Δt + g(X(t))·√Δt·Z
```

**Los símbolos:**

| Símbolo | Significa | Unidades | De dónde sale |
|---|---|---|---|
| `X(t)` | Estado en el paso actual | casos | Simulación |
| `X(t + Δt)` | Estado en el paso siguiente | casos | Se calcula |
| `Δt` | Tamaño del paso de tiempo (el póster usa 0.05 semanas = 20 pasos por semana) | semanas | Se elige |
| `f(X)` | La parte determinista (la "deriva": crecimiento menos salidas) | casos/semana | Del modelo |
| `g(X)` | La intensidad del ruido (`σ·X^p`) | casos/√semana | Del modelo |
| `√Δt` | La raíz del paso de tiempo | √semana | Operación |
| `Z` | Número al azar de una campana de Gauss (media 0, desviación 1) | adimensional | Generador aleatorio |

**Traducción:** "Avanza un pasito sumando la tendencia multiplicada por el tiempo, más el ruido multiplicado por la **raíz** del tiempo y por un número al azar". La raíz es la clave: hace que el azar se acumule como una caminata, no como una flecha.

**Ejemplo numérico.** Con los valores del ejemplo anterior y `Δt = 0.05` (un vigésimo de semana):

1. `√Δt = √0.05 ≈ 0.2236`.
2. Aporte de la tendencia: 281 × 0.05 ≈ **14.05**.
3. Aporte del ruido con `Z = 1`: 213 × 0.2236 ≈ **47.6**.
4. Cambio total del paso: 14.05 + 47.6 ≈ **+61.7**.
5. Nuevo estado: 1,000 + 61.7 = **1,061.7**.

Y la verificación de que la raíz tiene sentido: en 20 pasos de 0.05, el tiempo total es 1 semana, y la varianza del ruido acumulada es 20 × (213² × 0.05) = 213² × 1, exactamente la del paso semanal. **La raíz reparte el azar sin inflarlo**.

**Si un valor se va a los extremos:**

- **Δt → 0:** la simulación se vuelve exacta (y eterna). Es el límite teórico.
- **Δt demasiado grande (por ejemplo 10 semanas):** el sistema puede "saltar" a valores negativos o explotar. El método pierde estabilidad. Por eso se usan 20 subpasos: compromiso entre precisión y tiempo.
- **Z = 0:** paso puramente determinista. Sirve para comparar "con azar" vs. "sin azar".
- **Z muy grande (±4):** eventos rarísimos pero posibles; son justamente las colas que el hospital teme. En una simulación de 26 años, aparecen.

### 4.9 La memoria: ACF₁ (autocorrelación de orden 1)

**La ecuación:**

```
ρ₁ = Σ (x_t − μ)(x_{t+1} − μ) / √[ Σ (x_t − μ)² · Σ (x_{t+1} − μ)² ]
```

**Los símbolos:**

| Símbolo | Significa | Unidades | De dónde sale |
|---|---|---|---|
| `ρ₁` | Autocorrelación de orden 1 (memoria) | adimensional, entre −1 y 1 | Se calcula |
| `x_t` | Casos en la semana `t` | casos | Serie |
| `x_{t+1}` | Casos en la semana siguiente | casos | Serie |
| `μ` | Media de la serie | casos | De 4.1 |
| `Σ` | Suma sobre todas las parejas de semanas consecutivas | — | Operación |
| `(x_t − μ)(x_{t+1} − μ)` | Producto de los alejamientos: si ambos están del mismo lado del promedio, suma | casos² | Operación |

**Traducción:** "Compara cada semana con la siguiente. Si cuando una está arriba del promedio la siguiente también suele estarlo, hay memoria y `ρ₁` se acerca a 1. Si no hay relación, `ρ₁` se acerca a 0".

**Ejemplo numérico.** Serie de cinco semanas: 10, 11, 12, 13, 14.

1. Media: (10+11+12+13+14) ÷ 5 = 60 ÷ 5 = **12**.
2. Alejamientos: −2, −1, 0, +1, +2.
3. Parejas consecutivas y sus productos: (−2)(−1) = 2; (−1)(0) = 0; (0)(1) = 0; (1)(2) = 2. Suma = **4**.
4. Suma de cuadrados de las primeras cuatro: 4 + 1 + 0 + 1 = 6. De las últimas cuatro: 1 + 0 + 1 + 4 = 6.
5. Denominador: √(6 × 6) = 6.
6. `ρ₁ = 4 ÷ 6 =` **0.667**.

Interpretación: memoria moderada-alta. El sistema "recuerda" su nivel anterior.

**Si un valor se va a los extremos:**

- **ρ₁ = 1:** memoria perfecta. Mañana será exactamente como hoy.
- **ρ₁ = 0:** ruido puro, sin memoria. Como lanzar un dado cada semana.
- **ρ₁ negativo (por ejemplo −0.8):** patrón alternante, diente de sierra. Una semana alta, la siguiente baja, y así. En epidemiología puede aparecer por la forma de notificación (se reporta cada dos semanas).
- **Serie constante:** el denominador se hace cero (no hay alejamientos). La fórmula no aplica: no se puede medir memoria donde no hay variación.

### 4.10 Sincronización entre regiones (`ρ̄` y `λ₁/N`)

**Las ecuaciones:**

```
ρ̄ = [ 2 / (N(N−1)) ] · Σ_{i<j} ρ_ij
λ₁/N  (eigenvalor líder normalizado de la matriz de correlaciones)
```

**Los símbolos:**

| Símbolo | Significa | Unidades | De dónde sale |
|---|---|---|---|
| `ρ̄` | Correlación promedio entre todos los pares de regiones | adimensional | Se calcula |
| `N` | Número de regiones (25 en el Perú) | conteo | Datos |
| `ρ_ij` | Correlación entre la región `i` y la región `j` | adimensional | Se calcula por pares |
| `i < j` | Contar cada pareja una sola vez (no contar A-B y B-A por separado) | — | Convención |
| `2 / (N(N−1))` | Factor para promediar: hay `N(N−1)/2` parejas distintas | adimensional | Combinatoria |
| `λ₁` | Eigenvalor más grande de la matriz de correlaciones: cuánto explica "una sola ola común" | adimensional | Álgebra lineal |
| `λ₁/N` | Ese eigenvalor dividido por el número de regiones, para que quede entre 0 y 1 | adimensional | Normalización |

**Traducción:** "Mide cuánto se parecen las regiones entre sí. Si todas suben y bajan juntas, `ρ̄` y `λ₁/N` se acercan a 1; si cada una va por su lado, se acercan a 0".

**Ejemplo numérico.** Tres regiones con correlaciones por pares: 0.9 (A-B), 0.8 (A-C), 0.7 (B-C).

1. Hay `N(N−1)/2 = 3×2/2 = 3` parejas.
2. Suma: 0.9 + 0.8 + 0.7 = 2.4.
3. `ρ̄ = 2.4 ÷ 3 =` **0.8**.

Para el eigenvalor: si las 25 regiones estuvieran **perfectamente** sincronizadas, la matriz sería de unos, con `λ₁ = 25`, y `λ₁/N = 1`. Si fueran **independientes**, `λ₁ ≈ 1` y `λ₁/N ≈ 1/25 = 0.04`. El Perú pasó de **0.672** (pre) a **0.876** (pandemia) y quedó en **0.729** (post): no volvió al nivel anterior.

**Si un valor se va a los extremos:**

- **ρ̄ = 1:** coro perfecto. Todo el país es una sola epidemia. Muy eficiente para el virus, muy malo para la planificación territorial (no hay aviso previo).
- **ρ̄ = 0:** cada región independiente. Se puede escalonar la respuesta.
- **ρ̄ negativo:** regiones en contrafase (cuando una sube, otra baja). Puede pasar con climas opuestos (costa/sierra).
- **N = 1:** el denominador `N(N−1)` se hace cero. No tiene sentido hablar de sincronización con una sola región: hace falta al menos dos para "sincronizar".

### 4.11 El forzado bi-armónico (las dos ondas del año)

**La ecuación:**

```
r_I(t) = r₀ · [ 1 + ε₁·cos(2π(t − φ)/52) + ε₂·cos(4π(t − φ)/52) ]
```

**Los símbolos:**

| Símbolo | Significa | Unidades | De dónde sale |
|---|---|---|---|
| `r_I(t)` | Tasa de crecimiento de la infección en la semana `t` | 1/semana | Se calcula |
| `r₀` | Tasa base, sin temporada | 1/semana | Parámetro |
| `ε₁` | Amplitud de la onda anual (cuánto pesa la temporada de 52 semanas) | adimensional | Se estima del espectro |
| `ε₂` | Amplitud de la onda semestral (la de 26 semanas) | adimensional | Se estima del espectro |
| `t` | Semana del año (1 a 52) | semanas | Variable |
| `φ` | Desfase: en qué semana "arranca" la temporada | semanas | Se estima |
| `52` | Semanas por año: el período de la onda anual | semanas | Calendario |
| `4π/52` | Frecuencia del segundo armónico (el doble de rápido: período 26) | 1/semana | Operación |
| `cos` | Onda suave que va de +1 a −1 | adimensional | Función trigonométrica |
| `2π` | Una vuelta completa en radianes | radianes | Constante |

**Traducción:** "La fuerza con la que entran casos no es constante: sube y baja una vez al año (la onda grande) y además tiene un vaivén extra dos veces al año (la onda chica). El desfase `φ` dice en qué semana del calendario ocurre el pico".

**Ejemplo numérico.** Con `r₀ = 0.3`, `ε₁ = 0.4`, `ε₂ = 0.15`, `φ = 4` (la temporada arranca en la semana 4):

- **Semana 4:** `(t − φ) = 0`, entonces `cos(0) = 1` en ambas ondas. `r = 0.3 × (1 + 0.4 + 0.15) = 0.3 × 1.55 =` **0.465**. Máximo del año: las dos ondas se suman.
- **Semana 17:** `(t − φ) = 13`, y `13/52 = 0.25`. Primera onda: `cos(2π × 0.25) = cos(π/2) = 0`. Segunda: `cos(4π × 0.25) = cos(π) = −1`. `r = 0.3 × (1 + 0 − 0.15) = 0.3 × 0.85 =` **0.255**. Un valle intermedio.
- **Semana 30:** `(t − φ) = 26`, y `26/52 = 0.5`. Primera: `cos(π) = −1`. Segunda: `cos(2π) = +1`. `r = 0.3 × (1 − 0.4 + 0.15) = 0.3 × 0.75 =` **0.225**. Segundo valle, distinto del primero.

Ahí se ve la gracia: **dos bajones y dos subidas por año, de distinta profundidad**. Una sola onda no puede producir ese patrón.

**Si un valor se va a los extremos:**

- **ε₁ = ε₂ = 0:** no hay temporada. `r_I` es constante todo el año. El modelo pierde las dos ondas.
- **ε₁ + ε₂ > 1:** en la semana del pico, `r_I` se vuelve **negativa**. Traducción: la infección decrecería en plena temporada alta, lo cual es biológicamente posible en un pico ya pasado, pero como forzado estacional es una señal de que las amplitudes están sobreestimadas.
- **ε enormes:** oscilaciones salvajes; el sistema pasaría de explosión a colapso cada pocas semanas.
- **φ mal elegido:** el modelo predice la temporada en el mes equivocado. Todo el ajuste se desalinea aunque los números "se vean bonitos".

---

## 5. Un caso completo, de la primera fila del archivo a la conclusión

Vamos a recorrer el proyecto entero como si lo hiciéramos juntos, con los números que están en el póster.

**Paso 0 — El cuaderno.** Abrimos el archivo del MINSA: 2,340,865 filas, una por distrito y semana. Vemos que hay filas repetidas por un código interno (`sub_reg_nt`): 164,900 filas de más. Las consolidamos sumando, no promediando: son pedazos de la misma semana, no semanas distintas.

**Paso 1 — Las tres series.** Construimos tres series nacionales semanales: infección leve (`I`), neumonía en menores de 5 (`N₁`) y neumonía en 60+ (`N₂`). La de `N₂` solo existe desde 2006, así que las comparaciones empiezan ahí.

**Paso 2 — El promedio, que no alcanza.** En el período 2006–2019, `I` promedia **58,685** casos por semana. Si el sistema fuera Poisson, las semanas se alejarían ±242. Se alejan ±13,900. El VMR es **3,297**. Ya sabemos que el modelo estándar no sirve.

**Paso 3 — ¿Cómo escala el desorden?** Comparamos los 1,891 distritos entre sí. Ajustamos `σ² = a·μ^b` y sale **b = 1.418** con R² = 0.950. Al duplicar el tamaño de un distrito, su varianza se multiplica por 2.68. El sistema es "sobredisperso de forma ordenada": hay una ley, y es estable (1.418 / 1.460 / 1.385 en los tres períodos).

**Paso 4 — ¿Qué tipo de ruido lo gobierna?** Miramos los saltos semanales. El segundo momento crece como `x^1.657`, de donde **p = 0.83**. Para neumonía infantil, 0.66; para adultos, 0.62. Dos caminos independientes (espacial y temporal), misma conclusión: **ruido híbrido**, entre lo demográfico (0.5) y lo ambiental (1.0).

**Paso 5 — El modelo.** Escribimos las tres ecuaciones acopladas con ese ruido, estimamos `σ` de los propios datos (0.689 para `I` en el período pre) y simulamos 26 años con Euler–Maruyama (paso 0.05, 104 semanas de calentamiento). El "Perú de mentira" reproduce el nivel y el ritmo; se queda corto en los extremos, y eso se declara.

**Paso 6 — Las tres ventanas.** Partimos la historia en antes (728 semanas), durante (104) y después (208). Miramos seis indicadores a la vez:

| Indicador | Antes | Durante | Después | Lectura |
|---|---:|---:|---:|---|
| Media de `I` | 58,685 | 15,580 | 38,359 | Los casos leves cayeron y no volvieron |
| VMR de `I` | 3,297 | 4,606 (pico 8,892) | 1,941 | El desorden explotó y luego bajó, pero a otro nivel |
| `k` de `I` | 17.80 | 3.38 | 19.77 | Más brotes durante; recuperación aparente después |
| ACF₁ | 0.896 | 0.952 (2020: 0.957) | 0.917 | Más memoria; no regresó del todo |
| `ρ̄` (25 regiones) | 0.646 | 0.868 (2020: 0.957) | 0.708 | El país se sincronizó y quedó más sincronizado |
| `N₂/I` | 0.358 % | 3.418 % | 1.756 % | **El acoplamiento hacia adultos mayores se multiplicó por 4.9** |

**Paso 7 — La inversión silenciosa.** Antes de la pandemia había más neumonía grave en niños (639 por semana) que en adultos mayores (210). Desde 2020 se invierte: en 2022–2025 los adultos mayores promedian **673.6** y los niños **542.0**. La letalidad en 60+ pasó de 6.56 % a 15.64 % durante la pandemia y se quedó en 7.10 %.

**Paso 8 — La conclusión.** Varias señales **independientes** cambiaron juntas (varianza, memoria, dispersión, sincronización, acoplamiento) y **siguen cambiadas cinco años después**. Eso es la firma de una transición de fase con nuevo atractor, no de un mal año. En el retrato de fase `(I, N₂)` se ven dos nubes separadas: pre y post no son el mismo sistema.

**Paso 9 — Lo que no se puede decir.** No se puede probar que la pandemia fue *la* causa (es un estudio observacional: también cambiaron la notificación, la demanda y las medidas de control). No se puede predecir el número exacto de la próxima semana. No se puede separar el efecto de vacunas, clima o variantes. El trabajo lo dice antes de que se lo pregunten, y eso lo hace más fuerte, no más débil.

**El mensaje para llevarse:** el promedio dice cuánto duele un día normal. La varianza dice cuánto puede doler el peor día. Y la forma en que la varianza crece con el tamaño —esa pendiente de 1.42, ese 0.83— es una **propiedad del sistema**, tan real como el promedio, y hasta 2026 nadie la había medido para el Perú completo.

---

## 6. Errores típicos de principiante

**1. Confundir "varianza" con "error".**
La varianza no es un defecto de los datos ni un fallo del modelo: es una **propiedad del sistema**. Un río con corrientes variables no está "mal medido"; es variable. Aquí la varianza es el objeto de estudio, no el enemigo.

**2. Creer que un VMR alto significa que los datos están mal.**
Es al revés: un VMR de 3,297 es el hallazgo. Lo sospechoso sería un VMR de 0.3 (demasiado ordenado), porque sugiere que alguien promedió de más o suavizó la serie.

**3. Pensar que `p = 0.83` es "un porcentaje".**
No es 83 %. Es un exponente en una escala donde 0.5 es el mínimo razonable (demográfico) y 1.0 el máximo (ambiental). Decir "el ruido es de 83 %" es como decir que el 2 de una potencia es "200 %".

**4. Interpretar `b = 1.42` como "crece 1.42 veces".**
Es una **pendiente en escala logarítmica**. Al duplicar la media, la varianza se multiplica por 2^1.42 ≈ 2.68. El número 1.42 no es un multiplicador directo: hay que elevarlo.

**5. Suponer que correlación alta entre regiones significa "mismo número de casos".**
Sincronización mide que las curvas **suben y bajan juntas**, no que tengan el mismo tamaño. Lima y Madre de Dios pueden estar perfectamente sincronizadas con 10,000 y 50 casos.

**6. Olvidar el denominador.**
El VMR, `k`, `p`, la ACF₁: todas esas fórmulas se rompen cuando `μ = 0` o cuando la varianza es igual a la media. Si un resultado sale infinito o negativo, casi siempre es porque el denominador llegó a cero, no porque haya un descubrimiento.

**7. Confundir "no volvió" con "empeoró".**
El nuevo régimen tiene **menos** casos leves (−35 %) y **más** neumonía en adultos mayores. No es ni mejor ni peor en bloque: es **distinto**, y por eso la planificación debe cambiar de foco.

---

## 7. Mini-glosario

| Término | Significado llano | Dónde aparece |
|---|---|---|
| **IRA** | Infección respiratoria aguda: del resfriado a la neumonía | Datos, serie `I` |
| **Neumonía** | Infección grave del pulmón | Series `N₁` y `N₂` |
| **Media (`μ`)** | El reparto justo: suma de todo dividida entre cuántos hay | §4.1 |
| **Varianza (`σ²`)** | El tamaño del desorden, al cuadrado | §4.2 |
| **Desviación típica (`σ`)** | El desorden en casos normales (raíz de la varianza) | §4.2 |
| **VMR** | Varianza dividida por la media; 1 = Poisson, >1 = brotes | §4.3 |
| **Sobredispersión** | Más variabilidad de la que el modelo simple permite | §3.4 |
| **Poisson** | Modelo de casos independientes; varianza = media | §3.5 |
| **Ley de Taylor** | Regla de cómo crece la varianza con la media entre distritos | §4.4 |
| **`b` (pendiente de Taylor)** | 1 = Poisson, 2 = ambiental puro, 1.42 = Perú | §4.4 |
| **Kramers–Moyal** | Procedimiento para deducir el ruido a partir de los saltos | §4.5 |
| **`p` (exponente del ruido)** | Perilla 0.5 → 1.0; Perú = 0.83 | §4.5 |
| **Ruido multiplicativo** | Azar cuya intensidad depende del tamaño del sistema | §3.8 |
| **Proceso de Wiener (`W`)** | El temblor aleatorio acumulado en el tiempo | §4.7 |
| **EDE** | Ecuación diferencial estocástica: receta con azar | §3.8 |
| **EDO** | Ecuación diferencial ordinaria: receta sin azar | §3.8 |
| **Euler–Maruyama** | Método para simular una EDE paso a paso | §4.8 |
| **ACF₁** | Memoria: cuánto se parece una semana a la anterior | §4.9 |
| **Sincronización (`ρ̄`)** | Cuánto se mueven juntas las 25 regiones | §4.10 |
| **Eigenvalor líder (`λ₁`)** | Cuánto explica una sola ola común a todo el país | §4.10 |
| **Binomial negativa (`k`)** | Modelo de conteos agrupados; `k` chico = brotes | §4.6 |
| **Transición de fase** | Cambio de estado, como el agua que hierve | §3.14 |
| **Atractor** | El "valle" al que el sistema tiende a volver | §3.14 |
| **Desaceleración crítica** | El sistema se pone lento y ruidoso antes de cambiar | §3.15 |
| **Retrato de fase** | Gráfico de dos variables que muestra "a qué valle va" el sistema | §3.14 |
| **DFT** | Transformada de Fourier: separa la serie en ciclos (52 y 26 semanas) | §3.13 |
| **Letalidad** | De cada 100 neumonías graves, cuántas terminan en muerte | §5 |
| **Fenomenológico** | Que describe **cómo** se comporta, sin explicar cada mecanismo | §3.8 |

---

## 8. Si quieres seguir

**1. Juega con los números antes de leer más teoría.**
Toma una hoja de cálculo, escribe 20 semanas inventadas de casos, calcula media, varianza, VMR y ACF₁ a mano. Vas a descubrir que la intuición aparece **después** de hacer las cuentas, no antes. Es el camino más rápido para que "sobredispersión" deje de ser una palabra rara.

**2. Aprende una sola herramienta matemática a fondo: la ecuación diferencial estocástica.**
No hace falta un curso completo. Con entender la idea de "deriva + difusión" (tendencia + temblor) y saber simular con Euler–Maruyama, ya puedes leer la mitad de la literatura de sistemas complejos aplicada a salud, finanzas o clima. Es la misma matemática del precio de las acciones y del movimiento de una partícula en un fluido.

**3. Abre los datos y el código del proyecto.**
Todo está en la carpeta: `datos_abiertos_vigilancia_iras_2000_2025.csv` (2.34 millones de filas), `analisis_y_modelo_ede.py` (el análisis completo), `simular_ede.py` (la simulación), y las series limpias en CSV. Python puro, sin dependencias. Puedes cambiar una ventana de tiempo, recalcular `p` y ver si tu resultado se parece al del póster. Ese es el mejor examen posible: **replicar**.

---

### De dónde sale todo esto

Trabajo: *Sobredispersión y dinámica estocástica no lineal en sistemas respiratorios acoplados: transición de fase antes y después de la COVID-19*.
Autor: **Jhovany Calixto**, Facultad de Ciencias Matemáticas, UNMSM.
Presentado en el *First International Symposium on Nonlinear Analysis and Differential Equations*, UNMSM, 15 de diciembre de 2026.
Datos: Vigilancia Epidemiológica de IRAS, MINSA–CDC Perú (datos abiertos), 2000–2025.

La versión con ecuaciones completas, verificación de cifras y limitaciones detalladas está en `RESUMEN_TECNICO.md`. La versión para hablar en público, sin fórmulas, está en `RESUMEN_PARA_CONGRESO.md`.

---

*Si al terminar de leer puedes explicarle a alguien, en una servilleta, por qué el promedio de un hospital no basta y qué significa 0.83, este documento cumplió su función.*
