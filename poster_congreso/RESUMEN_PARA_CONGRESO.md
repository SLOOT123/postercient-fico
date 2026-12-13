# El sistema respiratorio del Perú no es un promedio
### Guía para explicar el proyecto a cualquier persona

**Congreso:** First International Symposium on Nonlinear Analysis and Differential Equations
Universidad Nacional Mayor de San Marcos · 15 de diciembre de 2026

**Trabajo:** *Sobredispersión y dinámica estocástica no lineal en sistemas respiratorios acoplados: transición de fase antes y después de la COVID-19*

**Autor:** Jhovany Calixto · Facultad de Ciencias Matemáticas, UNMSM

> **Cómo usar esta guía.** Está escrita para hablar con alguien que no sabe matemática: periodistas, autoridades, médicos, estudiantes de otras carreras o público general. **No contiene fórmulas.** Al final hay un guion de dos minutos, preguntas frecuentes y un "traductor" de palabras técnicas. Si alguien del jurado pide el detalle matemático, está en el archivo `RESUMEN_TECNICO.md`.

---

## La historia en 30 segundos

> "El Perú anota cada semana cuántas personas tienen infección respiratoria y cuántas desarrollan neumonía grave. Son 2.34 millones de reportes de 1,891 distritos durante 26 años. El problema es que los modelos tradicionales solo miran el promedio, y el promedio no sirve para preparar un hospital: la realidad tiene picos enormes. Hicimos un modelo que describe esos picos y los mide con los datos, en lugar de inventarlos. Descubrimos que la pandemia cambió el estado del sistema y que el país no volvió al estado anterior: ahora la neumonía grave en adultos mayores pesa casi cinco veces más que antes. Eso cambia cómo se planifica la salud."

---

## 1. De qué estamos hablando

### 1.1 Un cuaderno gigante

Cada centro de salud del Perú anota, semana a semana, cuántas personas atendió por infección respiratoria. Sumando ese cuaderno durante 26 años se obtiene la base de este trabajo:

- **2.34 millones** de registros semanales.
- **1,891 distritos** de las **25 regiones** del país.
- Años **2000 a 2025**, con 52 semanas por año.

No es una encuesta ni una muestra: es el registro oficial de vigilancia del Ministerio de Salud, puesto a disposición de cualquiera en la plataforma de datos abiertos.

### 1.2 Tres grupos que no se pueden mezclar

El sistema separa tres cosas:

1. **Infección respiratoria leve.** Desde un resfriado hasta una bronquitis. La mayoría de la gente se recupera en casa. Es el grupo más grande, como un depósito de agua.
2. **Neumonía grave en niños menores de 5 años.** Cuando la infección llega al pulmón y el niño necesita atención seria.
3. **Neumonía grave en personas de 60 años o más.** El mismo problema, pero en el otro extremo de la vida.

¿Por qué separarlos? Porque un niño y un adulto mayor no responden igual, no tienen las mismas defensas y no reciben la misma atención. Si se mezclan todos en un solo número, se pierde justo la información que sirve para decidir.

### 1.3 Un detalle importante: el archivo venía "en pedazos"

A veces, el mismo distrito y la misma semana aparecían en más de una fila, separados por un código interno del sistema de registro. Eran **164,900 filas adicionales**. Las unimos para no contar dos veces ni dejar casos fuera. Ese trabajo de limpieza es parte del proyecto, aunque no se vea en el póster.

---

## 2. El problema: el promedio no cuenta toda la historia

### 2.1 La historia del hospital

Imagine que usted dirige un hospital y le dicen: "el promedio es 10 pacientes por día". ¿Compra 10 camas? El problema es que un día pueden llegar 3 y otro día 40. El promedio sigue siendo 10, pero el día de 40 el hospital se desborda.

Con las infecciones respiratorias pasa exactamente eso. El promedio semanal antes de la pandemia era de **58,685 casos leves**. Ese número, solo, no dice si las semanas son tranquilas o si hay picos capaces de colapsar la atención.

### 2.2 Los números que muestran el tamaño del problema

Los modelos más simples, los que se usan por defecto, suponen que cada caso es independiente: como lanzar una moneda muchas veces. Con ese supuesto, si el promedio es 58,685, las semanas deberían alejarse de ese promedio unos **242 casos**.

En la realidad se alejan unos **13,900 casos**. Es decir, la variación real es **57 veces mayor** de lo que predice el modelo simple.

En 2020 fue peor: la variación llegó a ser casi **100 veces** mayor de lo que predice el modelo simple.

> **En palabras simples:** el sistema no se comporta como una suma de casos sueltos. Se comporta como un sistema de brotes, con semanas que se parecen entre sí y picos que el modelo tradicional no puede explicar.

### 2.3 Hay dos tipos de "sorpresas"

- **Sorpresas de a una.** Cada persona es un caso aparte. Si hay mucha gente, el azar se reparte y las variaciones son pequeñas.
- **Sorpresas de a montón.** Un invierno fuerte, la vuelta al colegio, la contaminación, un virus nuevo. Esas cosas empujan a todos al mismo tiempo y producen olas grandes.

El modelo tradicional solo contempla las primeras. Los datos peruanos muestran una **mezcla de las dos**. Esa mezcla es una de las cosas que este trabajo mide.

### 2.4 Dos oleadas al año

Si uno descompone la serie en ciclos, no aparece una sola temporada: aparecen **dos picos**, uno cada 52 semanas (una vez al año) y otro cada 26 semanas (dos veces al año). El sistema recibe dos empujones estacionales, no uno.

### 2.5 El año en que el sistema cambió de estado

En 2020 pasaron tres cosas al mismo tiempo:

- Los casos leves se desplomaron.
- La variación se disparó.
- Las 25 regiones empezaron a moverse casi al unísono, como un coro.

No fue solo "un año malo". Fue un **cambio de estado**.

> **La comparación del agua:** el agua no se convierte en hielo poco a poco; en un punto cambia de estado. Al sistema respiratorio del país le pasó algo parecido: dejó de comportarse como antes y pasó a otro estado.

### 2.6 Por qué esto importa

- **Camas y oxígeno.** Las decisiones se toman con los picos, no con el promedio.
- **Alertas tempranas.** Cuando el sistema se acerca a un cambio, la variación y la "memoria" suelen subir antes de que el cambio se vea en el promedio.
- **Edad.** Si el peso de la enfermedad se movió hacia los adultos mayores, la respuesta debe moverse también.
- **Territorio.** La ola no llega al mismo tiempo a la selva, la costa y la sierra.

---

## 3. La propuesta: un mapa con incertidumbre

### 3.1 Un mapa no es el territorio

Un mapa no es el terreno, pero sirve para decidir por dónde caminar. Un modelo matemático es eso: un mapa. No es la realidad, pero ayuda a tomar decisiones. La diferencia es que este mapa no solo dibuja el promedio: también dibuja **los días malos**.

### 3.2 Tres tanques conectados

Imagine **tres tanques de agua conectados**:

- Un **tanque grande** con los casos leves.
- Un **tanque mediano** con las neumonías graves de los niños.
- Un **tanque mediano** con las neumonías graves de los adultos mayores.

El agua entra al tanque grande con la temporada. Una parte pequeña pasa a los otros dos tanques. Y todos pierden agua cuando la gente se recupera.

El modelo sigue, semana a semana, el nivel de los tres tanques. La novedad no es el dibujo: es que además del flujo normal, cada tanque recibe **golpes de agua** impredecibles. Y esos golpes no son siempre del mismo tamaño.

### 3.3 Una receta con incertidumbre

Una ecuación normal dice: "mañana habrá 100 casos". Una ecuación con incertidumbre dice: "mañana habrá alrededor de 100, pero podría haber 60 o 160; y la probabilidad de un pico de 300 es esta".

Eso es lo que necesita un hospital: no un número exacto, sino **el rango y la probabilidad de los días malos**. Los matemáticos llaman a esto "ecuación diferencial estocástica"; en la práctica, es una receta que incluye el azar.

### 3.4 No inventamos las sorpresas: las medimos

Hay dos formas independientes de medir qué tan grandes son las sorpresas:

**Forma 1 — Comparar distritos.**
Si un distrito tiene el doble de casos que otro, ¿tiene el doble de variación? En los datos peruanos tiene **casi el triple**. Esa es la firma de un sistema que funciona en brotes, no de casos sueltos.

**Forma 2 — Mirar los saltos semana a semana.**
Medimos cuánto salta el número de una semana a otra. Cuanto más grande es el sistema, más grandes son los saltos. El resultado se puede resumir en una "perilla" que va de 0.5 a 1:

- En **0.5**, cada persona es un caso independiente y las sorpresas crecen poco.
- En **1**, todo el ambiente empuja a la vez y las sorpresas crecen mucho.
- El Perú quedó en **0.83**: más cerca del extremo ambiental, pero con una parte clara de lo individual.

**Lo más importante:** no elegimos ese número. Lo medimos. Y dos métodos distintos dieron el mismo resultado. Eso es lo que hace sólida la conclusión.

### 3.5 Lo probamos con un "país de mentira"

Construimos un país simulado con las reglas del modelo y lo hicimos correr 26 años. Después lo comparamos con el país real. El modelo acierta el nivel general y el ritmo de las olas; se queda corto en las semanas más extremas. Eso lo decimos nosotros, no lo esconde el póster.

### 3.6 Lo que el modelo sí hace y lo que no

**Sí hace:**
- Describe cómo se comporta el sistema y cuánto puede variar.
- Diagnostica en qué estado está: antes, durante o después de un cambio.
- Permite simular escenarios: "¿qué pasaría si la variación sube como en 2020?".

**No hace:**
- No es una bola de cristal: no dice el número exacto de la próxima semana.
- No prueba que la pandemia fue la causa: es un estudio de datos, no un experimento.
- No reemplaza al epidemiólogo ni al médico.

---

## 4. El aporte: qué hay de nuevo

### 4.1 Los tres aportes, en palabras simples

**Primero: medimos el tamaño de las sorpresas.**
Muchos modelos suponen de antemano cómo se comporta el azar. Aquí lo medimos con 26 años de datos peruanos. El resultado es que el sistema tiene una mezcla de azar individual y azar ambiental, y esa mezcla se puede cuantificar.

**Segundo: descubrimos que 2020 fue un cambio de estado y que el país no volvió.**
No fue solo una caída pasajera. Varias señales cambiaron juntas —la variación, la memoria, la sincronización entre regiones, el peso de los adultos mayores— y siguen cambiadas cinco años después.

**Tercero: ordenamos y abrimos todo.**
Unificamos 2.34 millones de registros, dejamos las series limpias, escribimos el código para repetir el análisis y publicamos el póster en un formato editable. Cualquiera puede bajar los datos y volver a correrlo.

### 4.2 La originalidad en una frase

> **Pasar de un modelo que describe el promedio a un modelo que describe la fluctuación, y usar esa fluctuación para detectar el cambio de estado del sistema respiratorio peruano.**

### 4.3 Lo que no es aporte propio

Las herramientas matemáticas existen desde hace décadas. Nadie inventó aquí la rueda. Lo nuevo es **usarlas con los datos peruanos**, medir el azar en lugar de suponerlo y encontrar un cambio de estado que no se había documentado con este nivel de detalle. Decirlo con honestidad fortalece la exposición.

---

## 5. Los cinco números que hay que recordar

### 1. "57 veces"

La variación real es 57 veces mayor que la que predice el modelo tradicional. En 2020, casi 100 veces.

**Qué significa:** el promedio no alcanza. Las semanas malas son mucho más grandes de lo que el modelo simple permite.

### 2. "0.83"

Es el tamaño medido de las sorpresas, en una escala de 0.5 a 1.

**Qué significa:** el sistema no es ni totalmente individual ni totalmente ambiental. Es una mezcla. Hay algo de cada persona y mucho del ambiente.

### 3. "8,892 contra 3,297"

La variación llegó a 8,892 veces el promedio en 2020; antes de la pandemia era 3,297.

**Qué significa:** la pandemia no solo cambió el nivel de casos: cambió el **tamaño del desorden**.

### 4. "4.9 veces"

Antes de la pandemia, de cada 100 casos leves, unos 0.36 terminaban en neumonía grave en adultos mayores. Después, unos 1.76. Es casi cinco veces más (y en 2025 llegó a 2.43).

**Qué significa:** los adultos mayores pasaron a ser el grupo crítico. Antes había más neumonías graves en niños que en adultos mayores; desde 2020 se invirtió.

### 5. "9 semanas"

Es la diferencia entre el pico de la selva (semana 16) y el pico de la sierra (semana 25).

**Qué significa:** la ola se puede anticipar. Si se prepara la costa y la sierra cuando la selva empieza a subir, se gana tiempo.

---

## 6. Qué cambia para el país

- **No basta con el promedio.** Hay que vigilar también la variación: una semana "normal" puede esconder un pico.
- **Los adultos mayores son el nuevo grupo crítico.** Las campañas y la capacidad hospitalaria deben reflejarlo.
- **La ola se puede escalonar.** Selva primero, costa después, sierra al final.
- **Los modelos deben actualizarse.** El país de 2025 no se comporta como el de 2015; usar parámetros viejos puede llevar a decisiones equivocadas.
- **La información debe ser abierta.** Los datos y el código permiten que otros equipos verifiquen, corrijan y continúen el trabajo.

---

## 7. Guion de dos minutos (sin matemática)

> "Si usted dirigiera un hospital, ¿le bastaría saber que el promedio es diez pacientes por día? Probablemente no. Necesitaría saber cuánto puede subir en el peor día. Eso es lo que estudiamos con las infecciones respiratorias del Perú.
>
> Tenemos 2.34 millones de reportes semanales, de 1,891 distritos, durante 26 años. El promedio antes de la pandemia era 58,685 casos leves por semana. Pero la realidad se movía 57 veces más de lo que permite el modelo tradicional. ¿Por qué? Porque los casos no llegan sueltos: llegan en brotes. Un invierno fuerte, la vuelta al colegio, un virus nuevo, la contaminación. Todo eso empuja a la vez.
>
> Nuestra propuesta es un modelo que describe los tres grupos —casos leves, neumonía en niños y neumonía en adultos mayores— y que mide el tamaño de las sorpresas con los datos, en vez de inventarlo. Lo medimos de dos formas distintas y ambas dieron lo mismo: el sistema tiene una mezcla de azar individual y azar ambiental.
>
> Con ese modelo comparamos tres etapas: antes, durante y después de la pandemia. En 2020 aparecieron todas las señales de un cambio de estado: la variación se disparó, las regiones empezaron a moverse juntas y los adultos mayores pasaron al frente. Y el sistema no volvió. En 2022–2025 quedó en un estado nuevo: hay un tercio menos de casos leves, pero la neumonía grave en adultos mayores pesa casi cinco veces más que antes.
>
> El aporte es triple: medimos el azar, detectamos el cambio de estado y demostramos que el nuevo estado es estable. Todo con datos abiertos y código que cualquiera puede repetir."

---

## 8. Preguntas frecuentes (y cómo responderlas)

**"No sé matemática. ¿Puedo entenderlo?"**
Sí. La idea central es simple: los casos no se comportan como casos sueltos, se comportan como brotes. Por eso el promedio no alcanza y hace falta un modelo que describa los picos.

**"¿Qué es una ecuación diferencial?"**
Es una receta que dice cómo cambia algo paso a paso. Por ejemplo, cómo cambia el número de pacientes de una semana a la siguiente. La nuestra añade la posibilidad de sorpresas.

**"¿Por qué no usar inteligencia artificial?"**
Porque aquí no solo queremos acertar el número: queremos **entender el porqué**. Un modelo como el nuestro da parámetros interpretables (cuánto crece, cuánto se contagia, cuánto varía) y permite simular escenarios. La inteligencia artificial puede complementar, pero no reemplaza esa comprensión.

**"¿Cómo saben que fue la pandemia y no un cambio en la forma de registrar?"**
Porque varias señales independientes cambiaron juntas y siguen cambiadas cinco años después. No podemos probar causalidad con datos observacionales, pero el patrón es muy consistente. Lo decimos como limitación.

**"¿El modelo predice el futuro?"**
No predice el número exacto de la próxima semana. Sirve para saber **en qué estado está el sistema** y qué tan probable es un pico. Para pronósticos de corto plazo se puede combinar con datos en tiempo real.

**"¿Por qué 0.83 y no otro número?"**
Porque dos mediciones independientes —comparar distritos y mirar los saltos semana a semana— dieron el mismo resultado. No lo elegimos: salió de los datos.

**"¿Los datos son confiables?"**
Son datos oficiales y abiertos del Ministerio de Salud, con 26 años y cobertura distrital. Tienen limitaciones de registro, y las declaramos. Por ejemplo, un año parece tener menos muertes anotadas de las esperadas.

**"¿Y la vacuna, el clima o las medidas de cuarentena?"**
Pueden influir, y probablemente influyen. Este trabajo no separa esas causas: documenta el cambio de estado y su persistencia. Atribuir cada parte requiere más datos, y es trabajo futuro.

**"¿Qué es lo más novedoso?"**
Medir el tamaño de las sorpresas con datos peruanos, detectar el cambio de estado de 2020 y mostrar que el país quedó en un estado nuevo, con los adultos mayores al frente.

---

## 9. Traductor de palabras técnicas

| Si ibas a decir... | Mejor di... |
|---|---|
| Sobredispersión | "Los casos varían mucho más de lo normal" |
| Varianza | "El tamaño del desorden; cuánto se alejan las semanas del promedio" |
| Ecuación diferencial estocástica | "Una receta matemática que incluye el azar" |
| Ruido multiplicativo | "Sorpresas que crecen con el tamaño del sistema" |
| Exponente 0.83 | "Las sorpresas están entre lo individual (0.5) y lo ambiental (1), más cerca de lo ambiental" |
| Ley de Taylor | "Una regla que compara distritos: al doble de casos, casi el triple de variación" |
| Kramers–Moyal | "Un método para medir los saltos de una semana a otra" |
| Autocorrelación | "La memoria: cuánto se parece una semana a la anterior" |
| Transición de fase | "Un cambio de estado, como el agua que hierve" |
| Atractor | "El estado al que el sistema vuelve por costumbre" |
| Sincronización | "Las regiones se mueven juntas, como un coro" |
| Euler–Maruyama | "El método para hacer correr el modelo en la computadora" |
| Transformada de Fourier | "Descomponer la serie en ciclos, como separar los instrumentos de una orquesta" |
| Letalidad | "De cada 100 neumonías graves, cuántas terminan en muerte" |

---

## 10. Lo que el trabajo no dice

Para que la explicación sea honesta, conviene aclarar:

1. **No prueba causalidad.** La pandemia coincide con el cambio, pero también cambiaron la notificación, la demanda de atención y las medidas de control.
2. **No predice el futuro exacto.** Describe estados y probabilidades, no números cerrados.
3. **No incluye todo.** Faltan vacunas, movilidad, clima, variantes y contactos entre edades.
4. **No todos los datos son perfectos.** Hay semanas mal registradas y un año con señales de subregistro de muertes.
5. **El modelo se queda corto en los extremos.** Reproduce bien el nivel y el ritmo, pero subestima las semanas más salvajes. Es una limitación declarada.

---

## 11. Ficha de datos y créditos

| Elemento | Dato |
|---|---|
| **Fuente** | Vigilancia Epidemiológica de IRAS, MINSA–CDC Perú (datos abiertos) |
| **Período** | 2000–2025 (la serie de adultos mayores empieza en 2006) |
| **Volumen** | 2,340,865 registros semanales |
| **Cobertura** | 1,891 distritos · 25 regiones |
| **Etapas comparadas** | Antes: 2006–2019 · Pandemia: 2020–2021 · Después: 2022–2025 |
| **Herramientas** | Modelo matemático con azar, estadística, simulación en computadora y programación |
| **Autor** | Jhovany Calixto · Facultad de Ciencias Matemáticas, UNMSM |
| **Contacto** | jhovany.calixto@unmsm.edu.pe |

---

## 12. Si alguien del jurado pide el detalle técnico

Puede decir:

> "El trabajo está en la intersección de las ecuaciones diferenciales estocásticas y la epidemiología. Modelamos tres compartimentos acoplados —IRA leve, neumonía en menores de 5 y neumonía en mayores de 60— con ruido multiplicativo dependiente del estado. El exponente de difusión se estimó por dos vías independientes, la ley de Taylor en 1,891 distritos y la expansión de Kramers–Moyal en el tiempo, y ambas convergen en un valor de 0.83. Comparamos tres regímenes con indicadores de alerta temprana y validamos con Euler–Maruyama. Los detalles, ecuaciones y verificación de cifras están en el documento técnico."

Y si la persona no es matemática, se puede resumir así:

> "Usamos una receta matemática que incluye el azar. Medimos el tamaño de ese azar con dos métodos independientes, comparamos tres etapas y comprobamos el resultado con una simulación."

Luego se entrega `RESUMEN_TECNICO.md`, que contiene las ecuaciones, las tablas completas, la verificación numérica y las limitaciones detalladas.

---

*Documento de apoyo para comunicación pública del proyecto. La versión con ecuaciones y detalles metodológicos está en `RESUMEN_TECNICO.md`.*
