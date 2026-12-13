# Guion por escenas
## Cómo explicar el póster, parte por parte

**Congreso:** First International Symposium on Nonlinear Analysis and Differential Equations · UNMSM · 15 de diciembre de 2026
**Trabajo:** *Sobredispersión y dinámica estocástica no lineal en sistemas respiratorios acoplados: transición de fase antes y después de la COVID-19*
**Autor:** Jhovany Calixto

> **Cómo usar este guion.** Cada escena indica dónde pararse, qué señalar, qué decir y cómo pasar a la siguiente. El texto entre comillas es una propuesta: no hay que memorizarlo, sino decirlo con palabras propias. La ruta completa dura entre 8 y 9 minutos; al final hay una ruta corta de 4 minutos y una versión de 30 segundos.

---

## Mapa del póster

```
┌──────────────────────────────────────────────────────────────┐
│  TÍTULO + 4 NÚMEROS                                  [1]     │
├──────────────────────────────────────────────────────────────┤
│ 1 Contexto │ 2 Problema │ 3 Propuesta │ 4 Aporte    [2,3,5,12]│
├───────────────────────────┬──────────────────────────────────┤
│ 5 Modelo (tres tanques)   │ 6 Herramientas + Ley de Taylor   │
│                    [5,6]  │                            [7]   │
├───────────────────────────┴──────────────────────────────────┤
│ 7A Serie nacional y cruce por edad                    [2,4]  │
├───────────────────────────┬──────────────────────────────────┤
│ 7B Difusión y espectro    │ 7C Señales del cambio            │
│                    [7]    │                            [3,9] │
├───────────────────────────┼──────────────────────────────────┤
│ 7D Retrato de fase y      │ 7E La ola por regiones           │
│    validación      [8,10] │                            [11]  │
├───────────────────────────┴──────────────────────────────────┤
│ 8A / 8B / 8C Conclusiones                            [12]    │
└──────────────────────────────────────────────────────────────┘
```

Los números entre corchetes indican qué escena trabaja cada zona.

---

# Ruta completa: 12 escenas

## Escena 1 — La entrada
**Tiempo:** 30 segundos · **Dónde:** título y los cuatro recuadros de arriba a la derecha.

**Objetivo:** captar la atención y dar el mapa general antes de entrar en detalles.

**Qué decir:**
> "Este trabajo nace de una pregunta muy práctica: si usted tiene que decidir cuántas camas y cuánto oxígeno preparar para la temporada respiratoria, ¿le basta con el promedio? La respuesta es no. Estudiamos 26 años de vigilancia del Perú: 2.34 millones de reportes, 1,891 distritos. Y encontramos que el sistema no solo cambió de nivel con la pandemia: cambió de estado. Estos cuatro números resumen el trabajo: el tamaño de los datos, la cobertura, la regla que describe cómo varía el sistema y el cambio más importante: el peso de la neumonía grave en adultos mayores, comparado con los casos leves, se multiplicó casi cinco veces."

**Frase para recordar:** "El promedio no basta."

**Transición:** "Le muestro primero el contexto."

**Si preguntan:** "¿Qué es el 1.42?" → "Es la regla que describe cómo crece la variación cuando crece el número de casos; la explico en la escena 7."

---

## Escena 2 — El contexto
**Tiempo:** 40 segundos · **Dónde:** primer recuadro de la fila superior y parte de arriba de la Figura 7A.

**Objetivo:** que el público entienda qué se midió y por qué los tres grupos son distintos.

**Qué decir:**
> "Cada semana, cada centro de salud anota cuántas personas atendió por infección respiratoria. Son 26 años, 1,891 distritos y 25 regiones. El sistema separa tres grupos: casos leves, neumonía grave en niños menores de 5 años y neumonía grave en adultos de 60 y más. ¿Por qué separarlos? Porque un niño y un adulto mayor no tienen las mismas defensas ni la misma respuesta. En la parte de arriba de la Figura 7A está la serie de casos leves: no es una línea plana, tiene dos oleadas por año, una cada 52 semanas y otra cada 26."

**Frase para recordar:** "Dos oleadas por año, no una."

**Transición:** "Pero la estacionalidad no explica los picos."

**Si preguntan:** "¿Por qué empieza en 2006 la serie de adultos mayores?" → "Porque antes de 2006 ese registro no estaba completo; para comparar los tres grupos usamos 2006–2025."

---

## Escena 3 — El problema
**Tiempo:** 45 segundos · **Dónde:** segundo recuadro de la fila superior y panel A de la Figura 7C.

**Objetivo:** que se entienda por qué el promedio es insuficiente, con una cifra contundente.

**Qué decir:**
> "El modelo tradicional supone que cada caso es independiente, como lanzar una moneda. Con ese supuesto, si el promedio semanal es 58,685, las semanas deberían alejarse unos 242 casos. En la realidad se alejan 13,900: 57 veces más. Ese es el problema. Y no es constante: en 2020 la variación llegó a 8,892 veces el promedio. Mire el pico rojo de la Figura 7C-A. El promedio no cuenta la historia de los días malos."

**Frase para recordar:** "La realidad varía 57 veces más de lo que el modelo simple permite."

**Transición:** "Y en 2020 no solo cambió el nivel: cambió el estado."

**Si preguntan:** "¿Qué es el modelo tradicional?" → "El más simple: el que trata cada caso como si no tuviera relación con los demás."

---

## Escena 4 — El cruce de 2020
**Tiempo:** 40 segundos · **Dónde:** parte de abajo de la Figura 7A (las dos líneas, azul y roja).

**Objetivo:** mostrar el hallazgo más llamativo sin hablar todavía de matemática.

**Qué decir:**
> "Antes de la pandemia, por semana había 639 neumonías graves en niños y 210 en adultos mayores. En 2020 las líneas se cruzan: los adultos mayores pasan al frente. En 2022–2025 hay 542 en niños y 674 en adultos mayores. Esa inversión no se había visto antes, y se mantiene cinco años después. No es un rebote: es un cambio estructural."

**Frase para recordar:** "Los adultos mayores pasan al frente."

**Transición:** "Para entender por qué, necesitamos un modelo que describa los picos."

**Si preguntan:** "¿Pudo deberse a un cambio de registro?" → "Puede influir. Por eso no miramos una sola señal: miramos varias y vemos si el cambio persiste."

---

## Escena 5 — La propuesta
**Tiempo:** 45 segundos · **Dónde:** tercer recuadro de la fila superior y el diagrama de los tres tanques de la sección 5.

**Objetivo:** explicar la idea central del modelo con una imagen cotidiana.

**Qué decir:**
> "Imagínese tres tanques de agua conectados. El grande tiene los casos leves. Los otros dos tienen las neumonías graves: niños y adultos mayores. El agua entra con la temporada, una parte pasa a los otros tanques y todos pierden agua cuando la gente se recupera. La novedad es que, además del flujo normal, cada tanque recibe golpes impredecibles. El modelo sigue el nivel de los tres, semana a semana. Eso es lo que nos permite describir los picos, no solo el promedio."

**Frase para recordar:** "Tres tanques, no un solo número."

**Transición:** "Pero ¿cómo sabemos qué tan grandes son esos golpes?"

**Si preguntan:** "¿Por qué tres grupos?" → "Porque son los tres grupos que el sistema de salud ya separa y los que tienen riesgos distintos."

---

## Escena 6 — La receta con incertidumbre
**Tiempo:** 40 segundos · **Dónde:** caja de ecuaciones de la sección 5 y la tabla pequeña de abajo.

**Objetivo:** explicar qué aporta una ecuación con azar, sin leer la fórmula.

**Qué decir:**
> "Una ecuación normal dice 'mañana habrá 100'. La nuestra dice 'habrá alrededor de 100, pero podría haber 60 o 160, y la probabilidad de un pico de 300 es esta'. Eso es lo que necesita un hospital. Y el tamaño de los golpes no lo inventamos: lo medimos. El resultado es 0.83, en una escala donde 0.5 significa 'cada persona por su cuenta' y 1 significa 'todo el ambiente a la vez'. 0.83 está más cerca del ambiente, pero con una parte individual clara. La tabla de abajo muestra cómo cambian los parámetros en las tres etapas."

**Frase para recordar:** "No elegimos el 0.83: salió de los datos."

**Transición:** "Y lo medimos por dos caminos distintos."

**Si preguntan:** "¿Por qué 0.83 y no otro número?" → "Porque dos métodos independientes dieron el mismo resultado."

---

## Escena 7 — La prueba
**Tiempo:** 45 segundos · **Dónde:** sección 6 (los cinco pasos) y el gráfico de dispersión con las tres rectas.

**Objetivo:** mostrar que el resultado no es una suposición, sino una medición.

**Qué decir:**
> "Primero comparamos distritos. Si un distrito tiene el doble de casos que otro, ¿tiene el doble de variación? En los datos tiene casi el triple: 2.7 veces. Eso es la firma de un sistema de brotes. Segundo, miramos los saltos de una semana a otra: cuanto más grande el sistema, más grandes los saltos. Los dos métodos dieron el mismo 0.83. Por eso decimos que el azar es híbrido: no es solo individual ni solo ambiental. Y la relación se mantiene en las tres etapas, aunque la pandemia movió el nivel."

**Frase para recordar:** "Dos métodos, un mismo resultado."

**Transición:** "Con eso, probamos el modelo contra la realidad."

**Si preguntan:** "¿Qué es la Ley de Taylor?" → "Una regla que compara la variación con el promedio entre muchos distritos; si la variación crece más rápido que el promedio, hay brotes."

---

## Escena 8 — La validación
**Tiempo:** 35 segundos · **Dónde:** panel derecho de la Figura 7D ("Validación EDE").

**Objetivo:** mostrar que el modelo se probó y que sus límites se declaran.

**Qué decir:**
> "Construimos un país de mentira con las reglas del modelo y lo hicimos correr 26 años. La línea negra son los datos reales; la verde punteada, la simulación. El modelo acierta el nivel y el ritmo de las olas. Se queda corto en las semanas más extremas, y lo decimos: no es una bola de cristal, es un mapa. Un mapa no es el territorio, pero sirve para decidir."

**Frase para recordar:** "Acierta el nivel y el ritmo; se queda corto en los extremos."

**Transición:** "Ahora veamos qué encontró ese mapa."

**Si preguntan:** "¿Sirve para predecir?" → "No para el número exacto de la próxima semana; sí para saber en qué estado está el sistema y qué tan probable es un pico."

---

## Escena 9 — Las tres señales
**Tiempo:** 45 segundos · **Dónde:** Figura 7C, paneles A, B y C.

**Objetivo:** explicar por qué decimos que 2020 fue un cambio de estado y no un mal año.

**Qué decir:**
> "Cuando un sistema se acerca a un cambio de estado, la teoría dice que aparecen tres señales: sube la variación, sube la memoria y sube la sincronización. En 2020 aparecieron las tres al mismo tiempo. La variación llegó a 8,892; la memoria, a 0.96; y las 25 regiones se movieron casi al unísono. Mire los tres paneles de la Figura 7C: los tres tienen su salto en la misma zona sombreada. Eso es lo que hace pensar que no fue casualidad, sino un cambio de estado."

**Frase para recordar:** "Tres señales al mismo tiempo."

**Transición:** "Y si fue un cambio de estado, el sistema no debería volver."

**Si preguntan:** "¿Qué es la memoria?" → "Cuánto se parece una semana a la anterior. Cuando sube, el sistema tarda más en recuperarse de un golpe."

---

## Escena 10 — Dos estados separados
**Tiempo:** 40 segundos · **Dónde:** panel izquierdo de la Figura 7D ("Retrato de fase").

**Objetivo:** mostrar visualmente que el sistema no volvió al estado anterior.

**Qué decir:**
> "Este es el retrato de fase. Cada punto es una semana: en el eje horizontal, los casos leves; en el vertical, las neumonías graves en adultos mayores. Azul es antes, rojo es pandemia, verde es después. Hay dos nubes separadas. El sistema no volvió al mismo lugar: quedó en un estado nuevo. Eso es lo que quiere decir 'no volvió'."

**Frase para recordar:** "Dos nubes, dos estados."

**Transición:** "Y ese estado nuevo no es igual en todo el país."

**Si preguntan:** "¿Qué es un atractor?" → "El estado al que el sistema vuelve por costumbre. Antes volvía a uno; ahora vuelve a otro."

---

## Escena 11 — La ola viaja
**Tiempo:** 45 segundos · **Dónde:** Figura 7E (las regiones y las semanas de pico).

**Objetivo:** cerrar los hallazgos con una aplicación concreta y territorial.

**Qué decir:**
> "La ola no llega al mismo tiempo a todo el país. Empieza en la selva, pasa por la costa y termina en la sierra. Mire las semanas: Ucayali en la 16, Lima en la 20, Puno en la 24. Nueve semanas de diferencia. Y la amplitud crece: de 1.7 veces en la selva a 2.6 en la sierra. Eso es accionable: si se prepara la costa y la sierra cuando la selva empieza a subir, se gana tiempo."

**Frase para recordar:** "La ola viaja de la selva a la sierra."

**Transición:** "Con esto llegamos al aporte."

**Si preguntan:** "¿Por qué la selva primero?" → "Es el patrón que muestran los datos; no lo impusimos. Puede tener que ver con clima, circulación y calendario escolar, pero aquí solo documentamos el desfase."

---

## Escena 12 — El cierre
**Tiempo:** 50 segundos · **Dónde:** cuarto recuadro de la fila superior y las tres conclusiones 8A, 8B y 8C.

**Objetivo:** resumir el aporte y abrir el diálogo.

**Qué decir:**
> "El aporte es triple. Primero, medimos el tamaño de las sorpresas con datos peruanos, sin asumir cómo se comporta el azar. Segundo, detectamos el cambio de estado de 2020 y mostramos que el país no volvió. Tercero, ordenamos y abrimos los datos y el código para que cualquiera lo repita. La conclusión para el país es simple: no basta con el promedio; hay que vigilar la variación, y los adultos mayores son el nuevo grupo crítico. Gracias. ¿Qué le gustaría profundizar?"

**Frase para recordar:** "Medimos el azar, detectamos el cambio y abrimos todo."

**Cierre:** "¿Qué le gustaría profundizar?"

**Si preguntan:** "¿Qué sigue?" → "Incluir vacunas, clima y movilidad; estimar la incertidumbre de los parámetros; y probar el modelo para pronóstico en tiempo real."

---

# Ruta corta: 4 minutos

Si hay poco tiempo o el público es general, use solo estas seis escenas:

| Orden | Escena | Tiempo | Idea que no puede faltar |
|---|---|---|---|
| 1 | La entrada | 30 s | "El promedio no basta" |
| 2 | El problema | 45 s | "57 veces más variación" |
| 3 | La propuesta | 45 s | "Tres tanques conectados" |
| 4 | La receta | 40 s | "0.83 medido, no inventado" |
| 5 | Las tres señales | 45 s | "2020 fue un cambio de estado" |
| 6 | El cierre | 50 s | "No volvió; los adultos mayores al frente" |

**Total:** ~4 minutos y 15 segundos.

Si solo hay **3 minutos**, quite la cuarta fila de la ruta corta ("La receta") y una las ideas de "tres tanques" y "0.83" en una sola frase.

---

# Versión de 30 segundos

> "El Perú tiene 2.34 millones de reportes respiratorios de 1,891 distritos. Los modelos normales solo miran el promedio, pero la realidad tiene picos gigantes: la variación es 57 veces mayor de lo que esos modelos permiten. Hicimos un modelo que mide esos picos con los datos, en vez de inventarlos. Descubrimos que la pandemia cambió el estado del sistema y que no volvió: por cada 100 casos leves, hay casi cinco veces más neumonías graves en adultos mayores que antes. Eso cambia cómo se planifica la salud."

---

# Tabla resumen de escenas

| Escena | Zona del póster | Tiempo | Idea clave | ¿Esencial? |
|---|---|---|---|---|
| 1. La entrada | Título + 4 números | 30 s | El promedio no basta | Sí |
| 2. El contexto | Pilar 1 + 7A arriba | 40 s | 26 años, 3 grupos, 2 oleadas | Sí |
| 3. El problema | Pilar 2 + 7C-A | 45 s | 57 veces más variación | Sí |
| 4. El cruce | 7A abajo | 40 s | Adultos mayores al frente | Sí |
| 5. La propuesta | Pilar 3 + sección 5 | 45 s | Tres tanques conectados | Sí |
| 6. La receta | Sección 5 | 40 s | 0.83 medido, no inventado | Sí |
| 7. La prueba | Sección 6 | 45 s | Dos métodos, un resultado | Ampliación |
| 8. La validación | 7D derecha | 35 s | Acierta el nivel, no los extremos | Ampliación |
| 9. Las señales | 7C | 45 s | Tres señales al mismo tiempo | Sí |
| 10. Dos estados | 7D izquierda | 40 s | El sistema no volvió | Sí |
| 11. La ola | 7E | 45 s | Selva → costa → sierra | Ampliación |
| 12. El cierre | Pilar 4 + 8A/B/C | 50 s | Medimos, detectamos, abrimos | Sí |

---

# Consejos para exponer

1. **Empiece por el problema, no por la ecuación.** La ecuación es el medio; el problema es lo que engancha.
2. **Una cifra por escena.** Si dice demasiados números, el público no recuerda ninguno.
3. **Señale la figura con la mano abierta**, no con el dedo. Acompañe el recorrido de la línea o del pico.
4. **Haga una pausa después de la frase clave.** "El promedio no basta." (pausa) "Y aquí está la prueba."
5. **No lea el póster.** Mírelo de vez en cuando y hable mirando al público.
6. **Use el traductor de palabras.** Si iba a decir "sobredispersión", diga "los casos varían mucho más de lo normal".
7. **Diga lo que no sabe.** "Eso no lo medimos; es una limitación" transmite más credibilidad que improvisar.
8. **No prometa predicciones.** El modelo describe estados y probabilidades, no el número exacto de la próxima semana.
9. **Cierre con las tres ideas**, no con los agradecimientos: medimos el azar, detectamos el cambio, abrimos todo.
10. **Tenga la versión de 30 segundos en el bolsillo.** Sirve para el pasillo, el café o la persona que llega tarde.

---

# Errores que conviene evitar

| Mejor no decir... | Mejor decir... |
|---|---|
| "Este es un modelo de EDEs de Itô con ruido multiplicativo" | "Es una receta matemática que incluye el azar" |
| "Hay sobredispersión extrema" | "Los casos varían mucho más de lo normal" |
| "El atractor cambió" | "El estado al que el sistema vuelve cambió" |
| "La ACF₁ subió a 0.96" | "La memoria del sistema subió" |
| "El VMR llegó a 8,892" | "La variación llegó a 8,892 veces el promedio" |
| "Hubo una transición de fase" | "Hubo un cambio de estado, como el agua que hierve" |
| "El modelo predice..." | "El modelo describe estados y probabilidades" |

---

# Preguntas por escena

| Si preguntan... | Responda... |
|---|---|
| "¿Por qué 26 años?" | "Porque permite comparar antes, durante y después de la pandemia con la misma fuente." |
| "¿Por qué 1,891 distritos?" | "Es la cobertura completa del registro de vigilancia." |
| "¿Qué es una infección respiratoria?" | "Desde un resfriado hasta una neumonía; la mayoría son leves." |
| "¿Qué es el modelo tradicional?" | "El más simple: trata cada caso como independiente." |
| "¿Por qué la variación importa?" | "Porque las camas y el oxígeno se necesitan en los picos, no en el promedio." |
| "¿Cómo saben que fue la pandemia?" | "Varias señales cambiaron juntas y siguen cambiadas cinco años después; no podemos probar causalidad." |
| "¿Por qué 0.83?" | "Dos mediciones independientes dieron lo mismo." |
| "¿El modelo sirve para predecir?" | "Para describir estados y probabilidades; no para el número exacto de la próxima semana." |
| "¿Qué sigue?" | "Incluir vacunas, clima y movilidad; estimar la incertidumbre; probar el pronóstico en tiempo real." |

---

# Checklist antes de empezar

- [ ] PDF A0 impreso o cargado en el sistema del congreso.
- [ ] Vista previa en el celular.
- [ ] Guion de 4 minutos ensayado (ruta corta).
- [ ] Versión de 30 segundos memorizada.
- [ ] Tres frases de respaldo: "57 veces", "0.83", "4.9 veces".
- [ ] Agua y puntero (si hay).
- [ ] Llegar 15 minutos antes y probar la ubicación.
- [ ] Sonreír y empezar con la pregunta del hospital.

---

*Guion de apoyo para la exposición del póster. La explicación general está en `RESUMEN_PARA_CONGRESO.md` y el detalle técnico en `RESUMEN_TECNICO.md`.*
