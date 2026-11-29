# Guía de la sustentación

**Proyecto:** Tecnologías y salarios de desarrolladores de software · **Evidencia:** GA1-220501094-01-AA1-EV09
**Duración:** de 8 a 10 minutos, con 8 diapositivas o recorriendo [`reports/analytical_report.md`](../reports/analytical_report.md).

## Estructura minuto a minuto

| Minuto | Diapositiva | Contenido | Qué mostrar |
|---|---|---|---|
| 0:00 – 1:00 | 1. Problema y pregunta | Por qué importa saber qué tecnologías se asocian con mejores salarios; la pregunta analítica y el tipo de análisis (descriptivo y diagnóstico) | Pregunta de la EV02 |
| 1:00 – 2:15 | 2. Datos y preparación | Encuestas de Stack Overflow 2022–2025 y PIB de OWID. Embudo: de 277.080 respuestas a 104.096 profesionales de tiempo completo con salario plausible. Problemas resueltos: experiencia como texto, países con otro nombre, tecnologías con variantes | Sección 4.3 del informe |
| 2:15 – 3:15 | 3. Método | Mediana en lugar de media (asimetría de 3,69). Salario relativo con `transform`: cada salario frente a la mediana de su año y región. Prima = mediana del salario relativo − 1 | Figura 1 (histograma del salario) |
| 3:15 – 4:45 | 4. SP1: lenguajes y frameworks | Primas más altas: Scala +28,6 %, Erlang +28,3 %, Elixir +25,0 %, Go +16,9 %. Más bajas: PHP −16,7 % y Laravel −23,3 % | **Figura 6** (prima por lenguaje) |
| 4:45 – 6:15 | 5. SP2 y SP3: experiencia y región | El salario se multiplica por 3,12 entre 0–2 y 21+ años. América del Norte paga 6,6 veces lo que África. Go tiene prima en las seis regiones; las primas son mayores en Asia y África | **Figura 8** (caja por experiencia) y **Figura 12** (mapa de calor por región) |
| 6:15 – 7:15 | 6. Respuesta y recomendaciones | Respuesta en una frase; prueba de Welch para Go (p = 4,1 × 10⁻⁷⁵, mediana 20,0 % mayor); las 5 recomendaciones | Secciones 7 y 8 del informe |
| 7:15 – 8:00 | 7. Limitaciones | Asociación y no causa; muestra voluntaria (76,8 % en Europa y América del Norte); 2025 sin tiempo completo; regiones heterogéneas | Sección 9 del informe |
| 8:00 – 9:30 | 8. Ejemplo de la bitácora | Apartado 7: el prompt 1 (*few-shot*) generó los hallazgos; el prompt 2 (autoverificación) encontró una cifra mal calculada ("unos 21 %" cuando era 20,0 %) y afirmaciones causales que se corrigieron | `prompts.md`, apartado 7, y `docs/ai_conversations/03_findings_self_check.md` |

## Visualizaciones clave

1. **Figura 6, prima salarial por lenguaje:** responde directamente a la pregunta.
2. **Figura 12, mapa de calor lenguaje × región:** muestra cuánto cambia la prima según la región.
3. **Figura 8, salario por nivel de experiencia:** muestra que la experiencia pesa más que la tecnología.

## Preguntas probables del instructor

1. **¿Por qué usas la mediana y no la media?**
   El salario es muy asimétrico (asimetría de 3,69): la media es 25,4 % mayor que la mediana. Además, al quitar los atípicos la media cambia −13,1 % y la mediana solo −4,1 %. La mediana describe mejor al desarrollador típico.

2. **¿Qué es exactamente la "prima salarial" y cómo la calculaste?**
   Cada salario se divide entre la mediana de su mismo año y región con `groupby(['year', 'region'])['salary_usd'].transform('median')`. Después se toma la mediana de ese cociente para los desarrolladores que usan cada lenguaje, se le resta 1 y se multiplica por 100. Solo se incluyen lenguajes con al menos 300 respuestas que aparecen en los cuatro años.

3. **¿Qué diferencia hay entre `transform` y `agg`?**
   `agg` devuelve una fila por grupo (por ejemplo, una mediana por región). `transform` devuelve un valor por cada fila original: la mediana de su grupo repetida en cada fila. Por eso permite dividir cada salario entre la mediana de su grupo.

4. **¿Por qué comparas dentro de la región y no en dólares directamente?**
   Porque el país explica gran parte del salario: entre países, el salario mediano y el PIB per cápita tienen una correlación de Spearman de 0,88. Si se compara en bruto, un lenguaje usado sobre todo en Estados Unidos parece mejor pagado solo por el país. Por ejemplo, la prima de Ruby baja de +34,6 % (bruta) a +17,9 % (dentro de la región).

5. **¿Por qué elegiste la prueba de Welch y cómo interpretas el valor p?**
   Son dos grupos independientes con varianzas distintas (2,35 frente a 1,95), así que se usa `ttest_ind` con `equal_var=False`, como en la Lección 3 del material. Con `alternative='greater'` es una prueba de una cola, porque H₁ dice que quienes usan Go ganan más. El valor p (4,1 × 10⁻⁷⁵) es la probabilidad de ver una diferencia así si H₀ fuera cierta; como es menor que 0,05, se rechaza H₀. Con muestras tan grandes también hay que mirar el tamaño de la diferencia (mediana 20,0 % mayor) y recordar que es una asociación, no una causa.

6. **¿Cómo trataste los valores atípicos?**
   En la preparación se eliminaron los salarios imposibles: fuera de los percentiles 1–99 de cada año, con un piso de 1.000 y un tope de 1.000.000 USD. En el análisis, la regla de 1,5 × IQR marca 4.446 salarios altos (4,3 %). Se conservaron porque son posibles, la mayoría en América del Norte, y el análisis usa medidas robustas. La comparación con y sin recorte muestra que las primas cambian como mucho 2,4 puntos.

7. **¿Por qué 2025 es diferente de los otros años?**
   En 2025 la encuesta ya no distingue el empleo de tiempo completo (solo `Employed`) y eliminó la pregunta `YearsCodePro`. Por eso la población de 2025 es una aproximación, y la experiencia se unificó con `work_exp`, que en 2022–2024 se completó con `YearsCodePro` (correlación de 0,92 a 0,94).

8. **¿Qué errores de la IA encontraste y cómo los detectaste?**
   Tres ejemplos:
   - En la primera tabla de subpreguntas usó una columna que no existe (`salary_rel_group`) y un gráfico de líneas para una variable ordinal. Lo detectó el prompt de autoverificación, que comparó la tabla con las columnas reales y con la Tabla 3 de la EV08.
   - En los hallazgos calculó de cabeza "unos 21 %" cuando el valor real es 20,0 %. Lo detectó el script que contrasta cada cifra del texto con las salidas del notebook.
   - Usó frases causales ("la decisión con más efecto en el salario") que una encuesta no puede sostener. Se reescribieron como asociaciones.
