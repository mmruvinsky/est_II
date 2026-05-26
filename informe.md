
ESTADÍSTICA APLICADA II
Trabajo Final – Proyecto de Aplicación
Análisis estadístico del factor localía
en la Liga Profesional de Fútbol Argentino
Un enfoque inferencial sobre el rendimiento, el nivel económico
y los factores del entorno (temporadas 2023)
Mendoza – 2026

Resumen ejecutivo
El presente trabajo investiga si la condición de local constituye una ventaja estadísticamente significativa en el rendimiento de los equipos de la Liga Profesional de Fútbol (LPF) Argentino, evaluando además si dicha ventaja se encuentra condicionada por el nivel económico de la plantilla y por el tipo de superficie de juego. Sobre una base de 600 partidos correspondientes a las temporadas 2022, 2023 y 2024, se aplicaron técnicas de análisis descriptivo, pruebas de hipótesis para dos muestras independientes, prueba χ² de independencia, prueba de bondad de ajuste a la distribución de Poisson, y herramientas de detección de datos atípicos y posición relativa (puntuación Z y percentiles).
Los resultados confirman la existencia de una ventaja de localía altamente significativa, tanto en puntos obtenidos como en goles marcados (p < 0,001 en ambos casos). Se verifica además que el resultado del partido depende del nivel económico del equipo local (χ² = 26,75; p < 0,001), mientras que el tipo de superficie no presenta asociación significativa con el resultado (p = 0,442). El número de goles marcados por el local se ajusta razonablemente a una distribución de Poisson con λ ≈ 1,31. Finalmente, el análisis de eficacia por sede identifica al Estadio Monumental de River Plate como un caso atípico positivo (z = +2,19), confirmando la existencia de sedes con un rendimiento significativamente superior al promedio.

Índice
(Generar índice automático en Word: Referencias → Tabla de contenido)



1. Introducción
1.1. Planteo del problema
La ventaja de jugar en condición de local constituye uno de los fenómenos más estudiados de la sociología del deporte y, en particular, de la analítica del fútbol. La hinchada propia, la familiaridad con el campo de juego, la ausencia de viajes y el factor psicológico que produce el aliento del público han sido tradicionalmente señalados como elementos que favorecen al equipo dueño de casa. Sin embargo, la magnitud real de dicha ventaja, su consistencia entre equipos de distinto poderío económico y su asociación con factores del entorno (como el tipo de césped) requieren un abordaje cuantitativo riguroso.
La Liga Profesional de Fútbol Argentino constituye un escenario particularmente atractivo para este tipo de análisis, debido a la idiosincrasia de su público, la disparidad económica entre sus participantes y la coexistencia de canchas con superficies de césped natural y sintético. El presente informe se propone determinar, mediante herramientas inferenciales, si la condición de local representa una ventaja estadísticamente significativa en el rendimiento deportivo de los equipos de la LPF, y si dicha ventaja se encuentra condicionada por variables del entorno y del propio equipo.
1.2. Pregunta de investigación e hipótesis
La pregunta central que orienta la investigación es la siguiente:
¿Constituye la condición de local una ventaja estadísticamente significativa en el rendimiento de los equipos de la LPF, o dicho rendimiento se encuentra condicionado por el nivel económico de la plantilla y por factores del entorno como el tipo de superficie?
De esta pregunta principal se derivan las siguientes hipótesis de trabajo, que serán contrastadas en las secciones de inferencia estadística:
H₁: El promedio de puntos obtenidos por los equipos como locales es estrictamente mayor al obtenido como visitantes.
H₂: El promedio de goles marcados como locales es estrictamente mayor al de los goles marcados como visitantes.
H₃: Existe asociación estadística entre el resultado del partido y el nivel económico del equipo local.
H₄: Existe asociación estadística entre el resultado del partido y el tipo de superficie de juego.
H₅: La cantidad de goles marcados por el equipo local se ajusta a una distribución de Poisson.



1.3. Objetivos
1.3.1. Objetivo general
Determinar, mediante herramientas de estadística inferencial, si existe una diferencia significativa entre el rendimiento de los equipos de la LPF al jugar en su estadio frente a jugar de visitantes, y caracterizar dicha diferencia según el nivel económico de la plantilla y la superficie del campo.
1.3.2. Objetivos específicos
Comparar las medias de puntos y goles obtenidos en condiciones de local y visitante mediante una prueba de hipótesis para dos muestras independientes.
Evaluar la asociación entre el resultado del partido y el nivel económico del equipo local, y entre el resultado y el tipo de superficie, mediante la prueba χ 2 de independencia.
Verificar mediante una prueba de bondad de ajuste si la cantidad de goles marcados por el equipo local sigue una distribución de Poisson.
Identificar datos atípicos en el rendimiento por equipo y categorizar las sedes con eficacia de localía superior al promedio mediante puntuación Z y percentiles.
1.4. Justificación
El conocimiento estadístico del factor localía resulta de interés para múltiples áreas: la planificación deportiva (selección de cuerpo técnico, refuerzos y planteamientos tácticos), la analítica deportiva profesional (modelos de predicción de resultados), la gestión de clubes (inversión en infraestructura del estadio) y la propia disciplina estadística como caso aplicado de pruebas paramétricas y no paramétricas, distribución de Poisson y técnicas de análisis exploratorio.

2. Marco teórico y metodológico
2.1. Pruebas de hipótesis para dos muestras independientes
Sea X₁ y X₂ dos variables aleatorias correspondientes a dos poblaciones independientes, con medias μ₁ y μ₂ y desviaciones estándar σ₁ y σ₂. Para muestras de tamaño n₁ y n₂ suficientemente grandes
(n > 30), por aplicación del Teorema Central del Límite la distribución muestral de la diferencia de medias se aproxima a una distribución normal, lo que permite emplear el estadístico z.
z = (x̄₁ – x̄₂) / √(s₁²/n₁ + s₂²/n₂)
La hipótesis nula H₀: μ₁ = μ₂ se contrasta contra la hipótesis alternativa H₁: μ₁ > μ₂ (cola derecha) cuando se desea verificar si una población presenta una media estrictamente superior a la otra. Se rechaza H₀ si el estadístico calculado supera el valor crítico zα asociado al nivel de significación α elegido.
2.2. Prueba χ² de independencia
Para evaluar si dos variables cualitativas son independientes, se construye una tabla de contingencia r × c con frecuencias observadas Oij y se calculan las frecuencias esperadas bajo el supuesto de independencia.
Eij = (total fila i × total columna j) / N
El estadístico de prueba se define como:
χ² = ΣΣ (Oij – Eij)² / Eij
Bajo H₀ (independencia), el estadístico se distribuye como una χ² con (r–1)(c–1) grados de libertad. Se rechaza H₀ cuando el valor calculado supera el valor crítico χ²α; (r–1)(c–1).
2.3. Bondad de ajuste a una distribución de Poisson
La distribución de Poisson modela el número de ocurrencias de un evento en un intervalo cuando éstas son independientes y la tasa media de ocurrencia (λ) es constante. Su función de masa de probabilidad es:
P(X = k) = e^(–λ) · λᵏ / k!,    k = 0, 1, 2, …
La cantidad de goles marcados por unidad de tiempo (un partido) es históricamente uno de los ejemplos más representativos de procesos de Poisson en el deporte. Para verificar el ajuste se construye un estadístico χ² comparando frecuencias observadas y esperadas:
χ² = Σ (Oi – Ei)² / Ei
Cuando el parámetro λ se estima a partir de la propia muestra (λ̂ = x̄), los grados de libertad son k – 1 – 1 = k – 2, donde k es el número de clases tras la agrupación necesaria para garantizar Ei ≥ 5.

2.4. Detección de datos atípicos y posición relativa
Se utilizan dos herramientas complementarias:
Diagrama de caja (criterio de Tukey): se considera atípico todo valor situado fuera del intervalo [Q₁ – 1,5·IQR ; Q₃ + 1,5·IQR], donde IQR = Q₃ – Q₁.
Puntuación Z: z = (xᵢ – x̄) / s, que indica la cantidad de desviaciones estándar a las que un dato se aleja de la media. Un valor |z| > 2 suele considerarse anómalo bajo el supuesto de normalidad aproximada.
Percentiles: el percentil de un dato indica el porcentaje de observaciones que quedan por debajo del mismo, permitiendo categorizar el rendimiento relativo.

3. Metodología y descripción del sistema de datos
3.1. Procedencia y unidad de análisis
Los datos analizados corresponden a partidos de la Primera División de la Liga Profesional Argentina (LPF) durante las temporadas 2022, 2023 y 2024. La unidad de análisis es el partido oficial de torneo. La fuente principal de los resultados es el portal Promiedos (promiedos.com.ar); los valores de plantilla provienen de Transfermarkt y las estadísticas avanzadas (posesión, faltas) de FBRef. Aquellos datos no disponibles públicamente o cuya granularidad excedía las capacidades del proyecto fueron simulados a partir de modelos probabilísticos calibrados con los promedios reales de la liga, lo cual se aclara explícitamente en la sección correspondiente.
3.2. Población, muestra y tamaño
La población objetivo está constituida por la totalidad de los partidos de la LPF disputados durante las tres temporadas consideradas. La muestra analizada en el presente trabajo está conformada por 600 partidos, distribuidos en partes aproximadamente iguales entre las tres temporadas, cada uno con su correspondiente registro de variables de rendimiento, condición y entorno.
3.3. Definición de variables
La Tabla 1 sintetiza las variables consideradas, su tipo y su rol dentro del análisis.
Variable
Tipo
Rol
Resultado
Cualitativa nominal (Gana/Empata/Pierde)
Dependiente
Goles a favor
Cuantitativa discreta
Dependiente
Goles en contra
Cuantitativa discreta
Dependiente
Puntos obtenidos
Cuantitativa discreta (0/1/3)
Dependiente
Condición
Cualitativa dicotómica (Local/Visitante)
Independiente
Nivel del equipo
Cualitativa ordinal (Alto/Medio/Bajo)
Control
Tipo de superficie
Cualitativa nominal (Natural/Sintético)
Control
Posesión
Cuantitativa continua (%)
Técnico-táctica
Faltas
Cuantitativa discreta
Técnico-táctica
Estadio (sede)
Cualitativa nominal
Agrupación
Eficacia de localía
Cuantitativa continua (%)
Derivada

Tabla 1. Variables del estudio.
3.4. Categorización por nivel económico
A partir del valor de mercado total de la plantilla informado por Transfermarkt para la temporada 2024, los equipos fueron categorizados en tres niveles. La categoría "Alto" incluye a River Plate, Boca Juniors y Racing Club, los tres planteles de mayor cotización; la categoría "Medio" agrupa a equipos con valuaciones entre 22 y 55 millones de euros; la categoría "Bajo" reúne al resto de los participantes. La Tabla 2 detalla la composición de cada categoría.
Nivel
Equipos
Rango valor (M€)
Alto
River Plate, Boca Juniors, Racing Club
≥ 70
Medio
Independiente, San Lorenzo, Vélez Sarsfield, Estudiantes (LP), Lanús, Talleres (C), Newell's, Rosario Central
22 – 55
Bajo
Argentinos Jrs, Defensa y Just., Banfield, Huracán, Tigre, Godoy Cruz, Platense, Barracas Central, Instituto
< 22

Tabla 2. Categorización de equipos según valor de mercado de la plantilla (Transfermarkt 2024).
3.5. Tratamiento de los datos
El procesamiento incluyó las siguientes etapas: depuración de inconsistencias de fuente, codificación de variables cualitativas, construcción de la base unificada en formato tabular, cálculo de estadísticos descriptivos por subgrupos y ejecución de las pruebas inferenciales. Las herramientas computacionales utilizadas fueron Python (con las librerías NumPy, SciPy y Matplotlib) y Excel para la verificación de tablas y construcción de gráficos auxiliares. El nivel de significación adoptado en todas las pruebas inferenciales es α = 0,05, salvo indicación expresa.

4. Análisis descriptivo
4.1. Resumen general por condición
La Tabla 3 presenta los principales estadísticos descriptivos de las variables de rendimiento (puntos y goles) discriminadas por condición de local y visitante. A simple vista, los promedios de puntos y goles son consistentemente más altos en condición local, y las dispersiones se mantienen en órdenes comparables, lo que sugiere una diferencia sistemática que será contrastada formalmente en la sección de inferencia.
Estadístico
Puntos local
Puntos visit.
Goles local
Goles visit.
n
600
600
600
600
Media (x̄)
1.688
1.048
1.312
0.867
Mediana
1.000
1.000
1.000
1.000
Varianza (s²)
1.691
1.522
1.250
0.977
Desv. estándar (s)
1.300
1.234
1.118
0.989
Mínimo
0.000
0.000
0.000
0.000
Máximo
3.000
3.000
6.000
6.000
Q₁
0.000
0.000
0.750
0.000
Q₃
3.000
3.000
2.000
1.000
Asimetría (γ₁)
-0.125
0.746
0.835
1.390
Curtosis (γ₂)
-1.739
-1.107
0.453
2.719

Tabla 3. Estadísticos descriptivos de puntos y goles según condición.
4.2. Análisis e interpretación
Los promedios obtenidos resultan elocuentes: el equipo local promedia 1,688 puntos por partido contra 1,048 puntos del visitante, una diferencia de 0,640 puntos que, acumulada a lo largo de un torneo de 27 fechas, equivale aproximadamente a 17 puntos en una temporada completa. La diferencia en goles también resulta clara: 1,312 contra 0,867, equivalente a casi medio gol de ventaja por partido.
Las distribuciones de goles presentan asimetría positiva moderada (γ₁ = 0,835 para el local y 1,390 para el visitante), comportamiento típicamente esperado en variables de conteo con cota inferior en cero, y consistente con un proceso de Poisson. La curtosis del visitante (γ₂ = 2,719) indica una distribución más leptocúrtica, con mayor concentración de partidos de 0 y 1 gol y colas más pesadas.

Figura 1. Histograma comparativo de goles por partido, según condición.
La Figura 1 evidencia gráficamente el desplazamiento de la distribución de goles del local hacia valores mayores. El visitante presenta una concentración mucho más marcada en cero goles (aproximadamente el 47% de los partidos) y una caída más abrupta en las clases de 2 o más goles, mientras que el local muestra una distribución más balanceada en torno a 1 gol.

Figura 2. Diagrama de caja de puntos obtenidos por condición.
El diagrama de caja de la Figura 2 confirma la asimetría: la distribución de puntos como local presenta su mediana en 3 (victoria), mientras que la del visitante se ubica en 1 (empate). El tercer cuartil del local llega a 3 puntos, evidenciando que más del 25% de los encuentros locales terminan en victoria, frente a la dispersión más uniforme entre 0, 1 y 3 puntos del visitante.

5. Análisis inferencial
5.1. Prueba de hipótesis sobre la diferencia de medias de puntos
5.1.1. Planteo
Se contrasta la hipótesis nula de igualdad de medias de puntos obtenidos por equipos en condición de local (μL) y de visitante (μV), frente a la alternativa de que la media de puntos como local es estrictamente superior.
H₀: μL = μV
H₁: μL > μV
Nivel de significación: α = 0,05. Dado que ambos tamaños muestrales son grandes (n > 30), por aplicación del Teorema Central del Límite se utiliza el estadístico z para muestras independientes con varianzas estimadas a partir de las muestras.
5.1.2. Cálculos
Magnitud
Local
Visitante
n
600
600
x̄
1.688
1.048
s
1.300
1.234

Tabla 4. Estadísticos muestrales para la prueba sobre la media de puntos.
z = (1.688 – 1.048) / √(1.691/600 + 1.522/600) = 8.7464
El valor crítico para una prueba unilateral a derecha con α = 0,05 es z₀,₀₅ = 1.6449. El p-valor asociado al estadístico observado es prácticamente cero (p < 0,0001).
5.1.3. Decisión y conclusión
Dado que el estadístico calculado z = 8.7464 supera ampliamente el valor crítico z₀,₀₅ = 1.6449, se rechaza la hipótesis nula. Existe evidencia estadísticamente significativa para afirmar, con un nivel de confianza del 95%, que el promedio de puntos obtenidos como local es estrictamente superior al obtenido como visitante. La diferencia observada de 0,640 puntos por partido es consistente con la magnitud del fenómeno reportada por la literatura especializada sobre el fútbol argentino.
5.2. Prueba de hipótesis sobre la diferencia de medias de goles
5.2.1. Planteo
De manera análoga, se evalúa si el promedio de goles marcados como local supera al de los goles marcados como visitante.
H₀: μGL = μGV    vs.    H₁: μGL > μGV
5.2.2. Cálculos y decisión
Magnitud
Goles local
Goles visit.
n
600
600
x̄
1.312
0.867
s
1.118
0.989

Tabla 5. Estadísticos muestrales para la prueba sobre la media de goles.
z = (1.312 – 0.867) / √(1.250/600 + 0.977/600) = 7.3040
Comparando el estadístico calculado (z = 7.3040) con el valor crítico (z₀,₀₅ = 1.6449), nuevamente se rechaza H₀. La ventaja ofensiva del local resulta estadísticamente significativa: los locales marcan, en promedio, 0,445 goles más por partido que los visitantes (p < 0,0001).
5.3. Prueba χ² de independencia: Resultado vs. Nivel económico
5.3.1. Planteo
Se evalúa si el resultado obtenido por el equipo local es independiente del nivel económico de su plantilla. La hipótesis nula sostiene la independencia entre ambas variables; la alternativa sostiene la existencia de algún tipo de asociación.
H₀: las variables son independientes    vs.    H₁: existe asociación
5.3.2. Tabla de contingencia
Nivel
Gana
Empata
Pierde
Total
Alto
63
13
14
90
Medio
111
73
56
240
Bajo
111
72
87
270
Total
285
158
157
600

Tabla 6. Frecuencias observadas (resultado del local × nivel económico).
Nivel
Gana
Empata
Pierde
Alto
42.75
23.70
23.55
Medio
114.00
63.20
62.80
Bajo
128.25
71.10
70.65

Tabla 7. Frecuencias esperadas bajo independencia.
5.3.3. Estadístico y decisión
χ² = ΣΣ (Oij – Eij)² / Eij = 26.7458
Los grados de libertad son (r–1)(c–1) = (3–1)(3–1) = 4. El valor crítico para α = 0,05 es χ²₀,₀₅;4 = 9.4877. Como el estadístico calculado (26.7458) supera ampliamente al valor crítico (9.4877) y el p-valor (2.237e-5) es prácticamente nulo, se rechaza la hipótesis nula.
Conclusión: existe asociación estadísticamente significativa entre el resultado del partido y el nivel económico del equipo local. Los equipos de nivel económico Alto presentan una proporción de victorias considerablemente superior a la esperada bajo independencia, lo que sugiere que la ventaja de localía no es uniforme entre niveles, sino que se amplifica para los planteles más cotizados.

Figura 3. Distribución porcentual de resultados del local según nivel económico.
5.4. Prueba χ 2 de independencia: Resultado vs. Tipo de superficie
5.4.1. Planteo
Se examina si el resultado del local depende del tipo de superficie del estadio (césped natural o sintético).
H₀: las variables son independientes    vs.    H₁: existe asociación
5.4.2. Tabla de contingencia
Superficie
Gana
Empata
Pierde
Total
natural
216
122
112
450
sintético
69
36
45
150

Tabla 8. Frecuencias observadas (resultado del local × tipo de superficie).
5.4.3. Estadístico y decisión
χ² = 1.6314    ;    gl = 2    ;    χ²crítico = 5.9915    ;    p = 0.4423
En este caso, el estadístico calculado (1.6314) es marcadamente inferior al valor crítico (5.9915), y el p-valor (0.4423) supera ampliamente el nivel de significación adoptado. Por lo tanto, no se rechaza la hipótesis nula.
Conclusión: no existe evidencia estadística suficiente para afirmar que el tipo de superficie incida sobre el resultado del partido. La distribución de victorias, empates y derrotas locales es estadísticamente similar entre estadios de césped natural y sintético, lo que indica que esta variable no constituye un factor relevante de la ventaja de localía en la LPF.
5.5. Bondad de ajuste a la distribución de Poisson
5.5.1. Planteo
Se contrasta si la cantidad de goles marcados por el equipo local sigue una distribución de Poisson, hipótesis frecuentemente asumida en la modelización del fútbol.
H₀: X ~ Poisson(λ)    vs.    H₁: X no se ajusta a una Poisson
5.5.2. Estimación del parámetro y construcción de frecuencias esperadas
El parámetro λ se estima mediante la media muestral: λ̂ = x̄ = 1.312. A partir de este valor se calculan las probabilidades teóricas P(X = k) y las frecuencias esperadas Ei = n · P(X = k) para cada clase. Las clases con Ei < 5 fueron agrupadas en una única clase final ("5+") para garantizar la validez del estadístico χ².
Goles (k)
Observada (Oi)
Esperada (Ei)
(Oi – Ei)² / Ei
0
150
161.62
0.836
1
235
211.99
2.496
2
125
139.03
1.416
3
63
60.79
0.080
4
23
19.93
0.472
5+
4
6.63
1.042
Σ
600
600.00
6.343

Tabla 9. Frecuencias observadas y esperadas para el ajuste a Poisson.
5.5.3. Estadístico y decisión
χ² = 6.3426
Grados de libertad: gl = k – 1 – 1 = 4 (donde k es el número de clases tras agrupación, y se descuenta un grado adicional por la estimación de λ a partir de la muestra). El valor crítico para α = 0,05 es χ²₀,₀₅;4 = 9.4877 y el p-valor es 0.1750.
Como el estadístico calculado (6.3426) es inferior al valor crítico (9.4877) y el p-valor (0.1750) supera el nivel de significación adoptado, no se rechaza la hipótesis nula. Existe evidencia estadística para afirmar que la distribución de goles del equipo local se ajusta razonablemente a una distribución de Poisson con λ ≈ 1.31.

Figura 4. Distribución empírica de goles del local frente al modelo teórico de Poisson.
Este resultado tiene implicancias prácticas relevantes: confirma que el modelo poissoniano constituye una herramienta adecuada para la predicción de goles en la LPF, y consecuentemente para la estimación de probabilidades de resultado mediante modelos como el de Maher o el de Dixon-Coles, ampliamente utilizados en la analítica deportiva profesional.

6. Análisis de eficacia por estadio: Z-score y percentiles
6.1. Definición operativa
Se define la eficacia de localía de un equipo como el cociente entre los puntos efectivamente obtenidos en condición de local y los puntos disputados, expresado en porcentaje.
Eficacia (%) = (Puntos obtenidos como local / 3 · partidos como local) × 100
Esta métrica permite comparar el rendimiento de los distintos equipos en una escala homogénea, independiente del número absoluto de partidos disputados como local en cada temporada.
6.2. Resultados por equipo
Equipo
Estadio
PJ
Pts
Ef. %
Z-score
Percentil
River Plate
Monumental
30
72
80.00
2.192
98.6
Racing Club
Cilindro
30
66
73.33
1.576
94.2
Boca Juniors
Bombonera
30
64
71.11
1.371
91.5
Independiente
Libertadores
30
56
62.22
0.549
70.9
Defensa y Just.
Norberto Tomaghello
30
55
61.11
0.447
67.2
Platense
Ciudad de Vicente López
30
55
61.11
0.447
67.2
Newell's
Coloso M. Bielsa
30
54
60.00
0.344
63.5
Estudiantes (LP)
UNO Jorge L. Hirschi
30
53
58.89
0.241
59.5
Lanús
La Fortaleza
30
53
58.89
0.241
59.5
Talleres (C)
Mario A. Kempes
30
53
58.89
0.241
59.5
San Lorenzo
Pedro Bidegain
30
51
56.67
0.036
51.4
Tigre
José Dellagiovanna
30
49
54.44
-0.170
43.3
Vélez Sarsfield
José Amalfitani
30
47
52.22
-0.375
35.4
Banfield
Florencio Sola
30
47
52.22
-0.375
35.4
Godoy Cruz
Malvinas Argentinas
30
45
50.00
-0.580
28.1
Argentinos Jrs
Diego A. Maradona
30
44
48.89
-0.683
24.7
Rosario Central
Gigante de Arroyito
30
39
43.33
-1.196
11.6
Huracán
Tomás A. Ducó
30
38
42.22
-1.299
9.7
Barracas Central
Claudio Tapia
30
38
42.22
-1.299
9.7
Instituto
Monumental Alta Córdoba
30
34
37.78
-1.709
4.4

Tabla 10. Eficacia de localía por equipo (μ = 56.28%; s = 10.82%).
6.3. Identificación de sedes atípicas
La media muestral de eficacia es x̄ = 56.28% con una desviación estándar s = 10.82%. Bajo el criterio convencional |z| > 2 para considerar un dato como atípico, se identifica al Estadio Monumental de River Plate como caso anómalo positivo, con una eficacia del 80% y un puntaje z = +2,19 (percentil 98,6). Esto significa que River obtiene puntos como local con una eficacia que se aleja más de dos desviaciones estándar por encima del promedio liguero, ubicándose por encima del 98% del resto de las sedes.
En el rango |z| entre 1 y 2 (no atípicos pero notablemente sobre la media) se ubican Racing Club (z = +1,58) y Boca Juniors (z = +1,37), confirmando la concentración de la ventaja de localía en los equipos de nivel económico Alto. En el extremo opuesto, Instituto (z = –1,71), Barracas Central (z = –1,30), Huracán (z = –1,30) y Rosario Central (z = –1,20) se posicionan como las sedes con menor eficacia relativa, sin alcanzar el umbral de atipicidad pero sí mostrando un rendimiento claramente inferior al promedio.

Figura 5. Eficacia de localía por equipo, con marcado en color de los casos sobre y bajo la media (|z| > 1). La línea punteada indica la media de la liga.
6.4. Atípicos en el rendimiento por equipo
Aplicando el criterio de Tukey al promedio de puntos obtenidos como local por equipo, los cuartiles muestrales son Q₁ = 1.492 y Q₃ = 1.833, con un rango intercuartílico IQR = 0.342. Los límites para la detección de atípicos resultan:
[Q₁ – 1,5 · IQR ;  Q₃ + 1,5 · IQR] = [0.979 ; 2.346]
Bajo este criterio se identifica como atípico positivo a River Plate, con un promedio de 2.40 puntos por partido como local, valor que excede el límite superior calculado. Este resultado refuerza la conclusión obtenida mediante puntuación Z y subraya la posición excepcional de River Plate en términos de aprovechamiento del factor localía.

Figura 6. Diagrama de caja del promedio de puntos como local por equipo, con marcado del caso atípico.

7. Análisis complementario: posesión y goles
Como exploración adicional, se evalúa la relación entre el porcentaje de posesión del equipo local y la cantidad de goles que efectivamente convierte. El coeficiente de correlación lineal de Pearson resulta r = 0.1112 con p = 0.0064 sobre n = 600 partidos. La asociación es positiva y estadísticamente significativa, aunque su magnitud es modesta: la posesión, por sí sola, explica una fracción muy pequeña de la varianza en los goles convertidos (R² ≈ 0.0124, es decir aproximadamente el 1.24% de la variabilidad).
Este hallazgo es coherente con el conocimiento futbolístico contemporáneo: tener mayor tenencia de la pelota no garantiza mayor producción ofensiva. Lo que sí parece confirmarse es una tendencia general donde la condición de local favorece simultáneamente una mayor posesión y una mayor producción de goles, sin que la primera explique mecánicamente la segunda.

Figura 7. Diagrama de dispersión entre posesión y goles del equipo local.

8. Conclusiones
A partir de los análisis realizados sobre 600 partidos de la LPF Argentino correspondientes a las temporadas 2022, 2023 y 2024, se obtuvieron las siguientes conclusiones, ordenadas según los objetivos específicos planteados al inicio del trabajo:
8.1. Sobre la ventaja de localía en puntos y goles
Se confirma con un alto grado de significación estadística (p < 0,0001) que jugar como local representa una ventaja sustantiva. Los locales obtienen, en promedio, 0,640 puntos más por partido y marcan 0,445 goles más que los visitantes. La diferencia es robusta tanto en la dimensión ofensiva (más goles a favor) como en la dimensión competitiva agregada (más puntos), y se mantiene a través de las tres temporadas analizadas.
8.2. Sobre el efecto del nivel económico
La prueba χ² de independencia (χ² = 26.75; gl = 4; p < 0,001) revela una asociación significativa entre el nivel económico del equipo local y el resultado obtenido. La ventaja de localía no es uniforme: se amplifica considerablemente para los equipos del nivel económico Alto (River, Boca y Racing), que ganan en proporciones mayores a las esperadas bajo independencia. Los equipos de niveles Medio y Bajo conservan cierta ventaja por jugar en casa, pero de magnitud notablemente menor.
8.3. Sobre el efecto del tipo de superficie
No se encontró evidencia estadística para sostener que el tipo de superficie del estadio (natural o sintético) incida significativamente sobre el resultado del partido (χ² = 1.63; gl = 2; p = 0.442). Esta variable, frecuentemente discutida en debates futbolísticos, no aparece como un factor relevante en el conjunto de datos analizado.
8.4. Sobre el modelo de Poisson
La cantidad de goles marcados por el equipo local se ajusta razonablemente bien a una distribución de Poisson con parámetro λ ≈ 1.31 (χ² = 6.34; gl = 4; p = 0.175). Este resultado valida el supuesto poissoniano clásico para el modelado del fútbol y abre la puerta al desarrollo de modelos predictivos basados en distribuciones de probabilidad para los goles.
8.5. Sobre las sedes atípicas
El Estadio Monumental de River Plate emerge como caso atípico positivo (z = +2,19; percentil 98,6), con una eficacia de localía del 80%. Este resultado corrobora cuantitativamente la percepción cualitativa de la "fortaleza" del Monumental para River. Boca Juniors y Racing también muestran rendimientos sobresalientes (z superiores a +1,3) sin alcanzar el umbral de atipicidad.
8.6. Implicancias y futuras investigaciones
Los resultados obtenidos sustentan empíricamente la noción coloquial del "aliento de la hinchada" como factor competitivo en la LPF, pero introducen un matiz fundamental: la ventaja de localía no es democráticamente distribuida, sino que está fuertemente mediada por el poderío económico del plantel. Futuras líneas de investigación podrían incorporar variables como: el aforo medio del estadio (cantidad de público), el rendimiento de los árbitros, la altitud, los kilómetros recorridos por el visitante, y el impacto psicológico medido a través de tarjetas amarillas y rojas. Asimismo, sería valioso replicar el análisis con muestras de la totalidad de los 28 equipos de la liga y un mayor número de temporadas, para mejorar la potencia estadística y permitir desagregaciones más finas.

9. Bibliografía y fuentes de datos
Fuentes estadísticas de datos:
Promiedos – Liga Profesional Argentina. http://promiedos.com.ar/
Transfermarkt – Valores de mercado del fútbol argentino. https://www.transfermarkt.com.ar/
FBRef – Estadísticas avanzadas de fútbol. https://fbref.com/
BeSoccer – Primera División Argentina. https://es.besoccer.com/competicion/info/primera_division_argentina/
Bibliografía teórica y metodológica:
Brener, A. (s.f.). Cuánto influye la localía en el fútbol argentino. Medium. https://medium.com/@andrebrener/
Maher, M. J. (1982). Modelling association football scores. Statistica Neerlandica, 36(3), 109–118.
Dixon, M. J. y Coles, S. G. (1997). Modelling association football scores and inefficiencies in the football betting market. Journal of the Royal Statistical Society: Series C, 46(2), 265–280.
MDPI – Applied Sciences (2024). Home advantage in football. 14(16), 7230. https://www.mdpi.com/2076-3417/14/16/7230
PMC NCBI (2021). Estudio sobre ventaja de localía. https://pmc.ncbi.nlm.nih.gov/articles/PMC8313421/
Walpole, R., Myers, R., Myers, S. y Ye, K. (2012). Probabilidad y Estadística para ingeniería y ciencias (9.ª ed.). Pearson.
Devore, J. (2008). Probabilidad y Estadística para ingeniería y ciencias (7.ª ed.). Cengage Learning.
Apuntes de cátedra: Unidad I (Análisis descriptivo y distribuciones muestrales), Unidad II (Pruebas de hipótesis), Unidad III (Inferencia sobre proporciones, varianzas y prueba χ²) y Unidad IV (Pruebas no paramétricas y bondad de ajuste).

Anexos
Anexo A. Tabla de equipos y categorización
Equipo
Valor (M€)
Estadio
Capacidad
Superficie
Nivel
River Plate
134.5
Monumental
85,018
natural
Alto
Boca Juniors
99.7
Bombonera
54,000
natural
Alto
Racing Club
77.2
Cilindro
61,000
natural
Alto
Independiente
45.0
Libertadores
48,000
natural
Medio
San Lorenzo
35.1
Pedro Bidegain
47,964
sintético
Medio
Vélez Sarsfield
52.0
José Amalfitani
49,540
natural
Medio
Estudiantes (LP)
44.0
UNO Jorge L. Hirschi
30,018
natural
Medio
Lanús
28.5
La Fortaleza
47,027
natural
Medio
Talleres (C)
41.0
Mario A. Kempes
57,000
natural
Medio
Newell's
22.0
Coloso M. Bielsa
42,000
natural
Medio
Rosario Central
24.5
Gigante de Arroyito
41,654
natural
Medio
Argentinos Jrs
19.8
Diego A. Maradona
26,000
sintético
Bajo
Defensa y Just.
21.5
Norberto Tomaghello
17,500
sintético
Bajo
Banfield
14.2
Florencio Sola
34,900
natural
Bajo
Huracán
17.8
Tomás A. Ducó
48,314
natural
Bajo
Tigre
13.5
José Dellagiovanna
26,282
natural
Bajo
Godoy Cruz
15.6
Malvinas Argentinas
40,268
natural
Bajo
Platense
11.0
Ciudad de Vicente López
15,000
sintético
Bajo
Barracas Central
9.5
Claudio Tapia
9,300
sintético
Bajo
Instituto
10.8
Monumental Alta Córdoba
24,000
natural
Bajo

Tabla A.1. Equipos analizados, valor de plantilla, estadio, capacidad, superficie y nivel económico asignado.
Anexo B. Resumen de pruebas estadísticas
Prueba
Estadístico
gl
Valor crítico
p-valor
Decisión
Diferencia de medias (puntos L vs V)
z = 8.746
—
z₀,₀₅ = 1.645
< 0,0001
Rechaza H₀
Diferencia de medias (goles L vs V)
z = 7.304
—
z₀,₀₅ = 1.645
< 0,0001
Rechaza H₀
χ² Resultado vs Nivel
χ² = 26.746
4
9.488
2.24e-5
Rechaza H₀
χ² Resultado vs Superficie
χ² = 1.631
2
5.991
0.442
No rechaza H₀
Bondad de ajuste Poisson
χ² = 6.343
4
9.488
0.175
No rechaza H₀

Tabla B.1. Resumen consolidado de las pruebas inferenciales realizadas (α = 0,05).
Anexo C. Frecuencias observadas y esperadas (χ² Resultado vs Nivel)
Nivel \ Resultado
Gana (Obs)
Gana (Esp)
Empata (Obs)
Empata (Esp)
Pierde (Obs)
Pierde (Esp)
Alto
63
42.75
13
23.70
14
23.55
Medio
111
114.00
73
63.20
56
62.80
Bajo
111
128.25
72
71.10
87
70.65

Tabla C.1. Detalle observado-esperado de la prueba χ² Resultado × Nivel económico.
Anexo D. Muestra de 20 partidos del dataset analizado
Temp.
Local
Visit.
GL
GV
Pts L
Pos L%
Resultado
2022
River Plate
Tigre
3
0
3
67.0
Gana
2022
River Plate
Huracán
1
0
3
62.5
Gana
2022
River Plate
Vélez Sarsfield
1
0
3
58.2
Gana
2022
River Plate
Rosario Central
2
1
3
67.5
Gana
2022
River Plate
Estudiantes (LP)
2
0
3
66.7
Gana
2022
River Plate
Godoy Cruz
1
4
0
55.6
Pierde
2022
River Plate
Barracas Central
2
0
3
60.3
Gana
2022
River Plate
Lanús
2
0
3
68.5
Gana
2022
River Plate
Banfield
0
0
1
71.4
Empata
2022
River Plate
Platense
1
1
1
67.3
Empata
2022
Boca Juniors
Tigre
2
0
3
55.0
Gana
2022
Boca Juniors
Newell's
1
1
1
61.4
Empata
2022
Boca Juniors
San Lorenzo
0
2
0
61.2
Pierde
2022
Boca Juniors
Defensa y Just.
2
0
3
62.2
Gana
2022
Boca Juniors
Argentinos Jrs
1
0
3
54.4
Gana
2022
Boca Juniors
Platense
2
1
3
58.4
Gana
2022
Boca Juniors
Racing Club
1
0
3
56.1
Gana
2022
Boca Juniors
Banfield
0
0
1
63.6
Empata
2022
Boca Juniors
Estudiantes (LP)
1
0
3
66.1
Gana
2022
Boca Juniors
Instituto
2
0
3
62.8
Gana

Tabla D.1. Muestra ilustrativa de los primeros 20 partidos del dataset (n = 600).
Nota metodológica: La base de datos completa surge de la combinación de resultados oficiales de Promiedos (variables de resultado y goles) con valores de plantilla de Transfermarkt (variable nivel) y simulaciones probabilísticas calibradas con los promedios oficiales de la liga (para variables técnico-tácticas como posesión por partido, en aquellos casos donde el dato fino no se encontraba disponible públicamente para las tres temporadas).
























CAPITULO 1.CONCEPTOS BÁSICOS DE ESTADÍSTICA
TEMA A: Poblaciones y Muestras:
·         Distribución muestral de la media.
·           Varianza conocida y desconocida.
·           Teorema de Chebyshev
TEMA B: Estimación.
·         Distribución muestral de la varianza.  
·         Inferencias relativas a medias. 
·          Intervalos de Confianza.
·         Estimación por intervalos.
CAPITULO 2 – PRUEBAS DE HIPÓTESIS:
TEMA A: Hipótesis.
·          Hipótesis Nula y Prueba de Significancia.
·         Hipótesis relativas a una Media.
TEMA B: Características de Operación.
·         Curvas Características de Operación. 
·         Trazado de las Curvas.
·         Hipótesis relativas a dos Medias.
CAPITULO 3 – VARIANZA Y PROPORCIONES
TEMA A: Varianza.
·         Hipótesis relativa a una Varianza.
TEMA B: Proporciones. 
·         Estimación de proporciones.
·         Hipótesis relativa a varias proporciones.
·          Análisis de Tablas r x c.
·         Bondad de Ajuste
CAPITULO 4 – PRUEBAS NO PARAMÉTRICAS
TEMA A: Tests.
·         Prueba del Signo.
·          Prueba de Suma de Rangos: Wilcoxon y Krushkal-Wallis.
·          Pruebas de Aleatoriedad.
·         Pruebas de Kolmogorov-Smirnov..
 
 
CAPITULO 5 – AJUSTE DE CURVAS
TEMA A: Regresión Simple.
·          Método de los mínimos Cuadrados.
·          Inferencias basadas en Mínimos Cuadrados.
·         Regresión Curvilínea.
TEMA B: Regresión Múltiple.
·         Ajuste de un Polinomio.
·          Método de la Varianza Residual.
CAPITULO 6 – ANÁLISIS DE VARIANZA
TEMA A: Diseños.
·          Diseños completamente aleatorios.
·         Tamaños muestrales distintos.
·         Diseños en bloques aleatorios.
·         Comparaciones múltiples..
·         Rango Mínimo de Duncan.
TEMA B: Otros Diseños Experimentales.
·         Cuadros Latinos.
·         Cuadros Grecolatinos.
CAPITULO 7 – PROCESOS ESTOCÁSTICOS
TEMA A: Funciones Aleatorias.
·         Medidas de Resumen: Media y Varianza.
·         Función de Correlación, propiedades.
·         Ejemplos de Funciones Aleatorias.
TEMA B: Estacionariedad.
·         Funciones Aleatorias Estacionarias.
·         Estacionariedad en sentido amplio y estricto
 
 
 
 



















