# Tecnologías y salarios de desarrolladores de software

## 1. Portada

**Informe analítico**

**Proyecto:** Tecnologías y salarios de desarrolladores de software

**Aprendiz:** Pablo Enrique Fuenmayor Osuna

**Programa y ficha:** Tecnología en Análisis y Desarrollo de Software (ADSO), ficha 3223873

**Institución:** Servicio Nacional de Aprendizaje (SENA), Centro de Tecnología de la Manufactura Avanzada, Regional Antioquia

**Instructor:** Carlos Navia

**Evidencia:** GA1-220501094-01-AA1-EV09 – Proyecto final: informe analítico de la idea de proyecto de ciencia de datos con apoyo de inteligencia artificial

**Fecha:** 29 de noviembre de 2026

**Repositorio:** https://github.com/Pafuna08/salarios-tecnologias-desarrolladores

Todas las cifras de este informe salen de la ejecución de [`notebooks/analytical_report.ipynb`](../notebooks/analytical_report.ipynb), salvo las de la preparación de los datos (sección 4.3), que salen de [`notebooks/data_preparation.ipynb`](../notebooks/data_preparation.ipynb).

---

## 2. Resumen ejecutivo

**Pregunta.** ¿Qué lenguajes de programación y frameworks se asocian con un salario anual mayor entre desarrolladores profesionales de tiempo completo, y cuánto cambia esa diferencia según la experiencia y la región, entre 2022 y 2025?

**Respuesta.** Con 104.096 respuestas de las encuestas de Stack Overflow 2022–2025, los lenguajes de *backend* y sistemas distribuidos se asocian con los salarios más altos frente a la mediana de la región: Scala (+28,6 %), Erlang (+28,3 %), Elixir (+25,0 %), Ruby (+17,9 %), Go (+16,9 %) y Rust (+12,2 %). En frameworks destacan Phoenix (+26,9 %) y Ruby on Rails (+16,5 %). PHP (−16,7 %) y sus frameworks Laravel (−23,3 %) y Symfony (−13,4 %) se asocian con salarios menores.

**Hallazgos principales.**

- **Go es la prima más consistente:** es positiva en las seis regiones y en los cinco niveles de experiencia, y la prueba t de Welch confirma la diferencia (p = 4,1 × 10⁻⁷⁵).
- **Las primas varían mucho por región:** son mayores en Asia y África (Go +42,9 % y +26,9 %) que en Europa y Oceanía (máximo +12,6 %).
- **La tecnología pesa menos que la experiencia y la región:** el salario mediano se multiplica por 3,1 entre 0–2 y más de 20 años, y América del Norte paga 6,6 veces lo que África.

**Recomendaciones.**

- Buscar experiencia profesional temprana.
- Complementar la base (JavaScript, SQL, Python, TypeScript) con un lenguaje de *backend* con prima y demanda, como Go o Rust.
- Para quien trabaja solo con PHP, sumar otro ecosistema.
- Comparar salarios con la mediana y dentro de la misma región.

## 3. Contexto y pregunta analítica

**Problema.** Quien estudia o trabaja en desarrollo de software tiene que decidir qué tecnologías aprender, y suele hacerlo por intuición o por moda. Saber qué tecnologías se asocian con mejores salarios, y si esa ventaja depende de la experiencia o del país, permite tomar esa decisión con evidencia.

**Propósito.** Orientar a aprendices, instituciones formativas y reclutadores sobre qué tecnologías se asocian con mejores salarios.

**Pregunta analítica (EV02):** ¿Qué lenguajes de programación y frameworks se asocian con un salario anual mayor entre desarrolladores profesionales de tiempo completo, y cuánto cambia esa diferencia según los años de experiencia y la región, entre 2022 y 2025?

Las subpreguntas en que se divide la pregunta se presentan en la Tabla 1.

**Tabla 1**

*Subpreguntas de análisis y gráfico principal de cada una*

| # | Subpregunta | Gráfico principal |
|---|---|---|
| SP1 | ¿Qué lenguajes y frameworks se asocian con un salario mayor o menor que la mediana de su región? | Barras horizontales ordenadas |
| SP2 | ¿Cómo cambian el salario y la prima de cada lenguaje según la experiencia? | Diagrama de caja y dispersión |
| SP3 | ¿Cómo cambian el salario y la prima de cada lenguaje según la región? | Diagrama de caja, dispersión por país y mapa de calor |
| SP4 | ¿Cómo evolucionaron entre 2022 y 2025 el salario mediano y la prima de los lenguajes más usados? | Gráfico de líneas |

**Tipo de análisis.** **Descriptivo** como análisis principal, para mostrar cuánto ganan los desarrolladores según su tecnología, experiencia y región. **Diagnóstico** como complemento, para separar el efecto aparente de la tecnología del de la región y la experiencia mediante salarios relativos y una prueba de hipótesis. "Se asocian" se entiende como diferencia descriptiva, no como causa.

## 4. Datos

### 4.1 Fuentes y confiabilidad

La Tabla 2 resume las fuentes y su confiabilidad.

**Tabla 2**

*Fuentes de datos y su confiabilidad*

| Fuente | Contenido | Confiabilidad |
|---|---|---|
| Stack Overflow Developer Survey 2022, 2023, 2024 y 2025 (Stack Overflow, 2022, 2023, 2024, 2025) | Una fila por persona encuestada: empleo, país, edad, experiencia, tecnologías y salario anual convertido a USD | Encuesta pública anual, con entre 49.191 y 89.184 respuestas por año, que se publica con licencia ODbL y un diccionario de preguntas. Su límite: es voluntaria y el salario es autodeclarado |
| PIB per cápita PPA, Banco Mundial procesado por Our World in Data (Our World in Data, 2026) | PIB per cápita en USD internacionales constantes de 2021, por país y año | Dato oficial del Banco Mundial, con metodología documentada. Es la fuente principal de PIB |
| PIB per cápita PPA, NY.GDP.PCAP.PP.CD (Banco Mundial, 2026) | El mismo indicador en USD corrientes | Fuente oficial. Se usa solo para contrastar, porque su unidad cambia con la inflación |

Los datos originales se descargan con `scripts/download_data.py` y no se modifican.

### 4.2 Diccionario de datos

Dataset principal: `data/processed/developers.parquet`, con 104.096 filas (una por desarrollador) y 17 columnas, descritas en la Tabla 3.

**Tabla 3**

*Diccionario de datos de `developers.parquet`*

| Variable | Descripción | Tipo en pandas | Tipo de variable | Unidad |
|---|---|---|---|---|
| `year` | Año de la encuesta | int16 | Temporal (discreta, de intervalo) | año |
| `response_id` | Identificador de la respuesta dentro del año | int32 | Identificador (nominal) | — |
| `country` | País de residencia (nombre de OWID) | str | Cualitativa nominal | — |
| `iso3` | Código ISO 3166-1 alfa-3 | str | Cualitativa nominal | — |
| `region` | Región continental de OWID | category | Cualitativa nominal | — |
| `age` | Rango de edad | category (ordenada) | Cualitativa ordinal | años (rangos) |
| `work_exp` | Años de experiencia laboral | Float64 | Cuantitativa continua (de razón) | años |
| `work_exp_source` | Pregunta de origen de `work_exp` | category | Cualitativa nominal | — |
| `exp_level` | Nivel de experiencia (0-2, 3-5, 6-10, 11-20, 21+) | category (ordenada) | Cualitativa ordinal | años (tramos) |
| `salary_usd` | Salario anual convertido a dólares | Float64 | Cuantitativa continua (de razón) | USD por año |
| `salary_rel_year` | Salario / mediana del año | Float64 | Cuantitativa continua (de razón) | veces la mediana |
| `salary_rel_region` | Salario / mediana del año y la región | Float64 | Cuantitativa continua (de razón) | veces la mediana |
| `gdp_pc_ppp` | PIB per cápita PPA del país | float64 | Cuantitativa continua (de razón) | USD internacionales de 2021 |
| `gdp_year` | Año del dato de PIB | Int16 | Temporal (discreta, de intervalo) | año |
| `salary_gdp_ratio` | Salario / PIB per cápita | Float64 | Cuantitativa continua (de razón) | veces el PIB per cápita |
| `languages` | Lenguajes usados, separados por ";" | str | Cualitativa nominal (selección múltiple) | — |
| `frameworks` | Frameworks web usados, separados por ";" | str | Cualitativa nominal (selección múltiple) | — |

Las tablas puente `developer_languages.parquet` (540.902 filas) y `developer_frameworks.parquet` (282.657 filas) tienen una fila por desarrollador y tecnología. Se unen con `developers` por `year` + `response_id`. El notebook comprueba con `assert` que los 17 tipos coinciden con este diccionario.

### 4.3 Preparación y limpieza (actividades anteriores)

El diagnóstico de calidad ([`reports/data_quality.md`](data_quality.md)) encontró cuatro tipos de problemas:

- **Salarios:** muchos nulos y valores imposibles, entre 1 USD y 74 millones de USD.
- **Experiencia:** escrita como texto, y la pregunta `YearsCodePro` desaparece en 2025.
- **Etiquetas:** distintas entre años, tanto en tecnologías como en empleo.
- **Países:** nombres que no coincidían con la fuente de PIB.

La preparación ([`notebooks/data_preparation.ipynb`](../notebooks/data_preparation.ipynb)) los resolvió así:

- **Limpieza encadenada con `pipe()`:**
  - experiencia convertida a número y completada con `YearsCodePro` (correlación de 0,92 a 0,94);
  - valores imposibles anulados;
  - empleo, edad, país y tecnologías estandarizados: de 58 a 55 etiquetas de lenguajes y de 42 a 39 de frameworks.
- **Población de interés:** de 277.080 respuestas a 208.418 profesionales, 165.573 de tiempo completo, 107.073 con salario y **104.096 con salario plausible**. Se recortó fuera de los percentiles 1–99 de cada año, con un piso de 1.000 y un tope de 1.000.000 USD.
- **Combinación:** los cuatro años se apilaron con `concat`, el PIB del Banco Mundial se pasó a formato largo con `melt` y se hizo un `merge` validado con OWID. Solo el 0,5 % de las respuestas quedó sin PIB, todas de países que OWID no cubre.

En esta actividad se cerró la única acción pendiente del diagnóstico: **comparar los resultados con y sin el recorte de atípicos**. El recorte cambia mucho la media (en 2022, de 169.073 a 96.840 USD), pero la mediana cambia como mucho 1.621 USD y las primas por lenguaje como mucho 2,4 puntos, sin alterar su orden.

## 5. Metodología

**Herramientas.** Python 3.14, pandas 3.1 (McKinney, 2010; The pandas development team, 2026), NumPy 2.5 (Harris et al., 2020), Matplotlib 3.11 (Hunter, 2007), SciPy 1.18 (Virtanen et al., 2020), PyArrow 26 y JupyterLab 4.6. Las funciones se usaron y se comprobaron según su documentación oficial (The Matplotlib development team, s. f.; The pandas development team, s. f.; The SciPy community, s. f.). El proyecto se versiona con Git y GitHub, y el informe sigue las normas APA 7.ª (American Psychological Association, 2020).

**Técnicas de análisis:**

- **Univariado:** `describe()`, media, mediana, desviación estándar, rango, cuartiles, rango intercuartílico (IQR) y asimetría. Frecuencias absolutas y relativas con `value_counts()`.
- **Bivariado y por segmentos:** `groupby().agg()` y `pivot_table()`, y correlaciones de Pearson y de Spearman.
- **Salario relativo:** se calcula con `groupby().transform('median')`. Cada salario se divide entre la mediana de su año, de su año y región, o de su año, región y nivel de experiencia. La **prima** de una tecnología es la mediana de ese salario relativo menos 1, expresada en porcentaje. Así, una tecnología usada sobre todo en países ricos no aparece como mejor pagada solo por el país.
- **Atípicos:** regla de 1,5 × IQR (Tukey, 1977), aplicada a todo el dataset y dentro de cada región, como en el material de análisis estadístico del curso (*Materiales de ciencia de datos*, s. f.).
- **Prueba de hipótesis:** prueba t de Welch para dos muestras independientes (Welch, 1947), con `scipy.stats.ttest_ind(equal_var=False, alternative='greater')` y α = 0,05.
- **Visualización:** el gráfico se eligió según el tipo de variable, con la Tabla 3 de la EV08 (Cleveland y McGill, 1984; Wilke, 2019). Se usó la mediana como medida principal porque el salario es muy asimétrico.

**Uso de la inteligencia artificial.** Cada apartado del proyecto se apoyó en Claude Code con el modelo Claude Opus 5.5 (Anthropic, 2026), dentro de Visual Studio Code. Los prompts, las técnicas aplicadas, la evidencia y la verificación de cada uno están en la bitácora [`prompts.md`](../prompts.md).

- **Técnicas usadas:** rol, contexto estructurado, delimitadores con etiquetas XML, restricciones, formato de salida, *few-shot*, paso a paso, encadenamiento, generación de alternativas y autoverificación, según los materiales de ingeniería de prompts del curso (*Curso de IA generativa*, s. f.; Navia, s. f.).
- **Cómo se verificó lo que generó la IA:**
  - el notebook se ejecutó completo varias veces;
  - las cargas y uniones se validaron con `assert`;
  - un script contrastó cada cifra del texto con las salidas del notebook;
  - las figuras se revisaron una por una;
  - las referencias se comprobaron en doi.org y en las páginas de las fuentes;
  - una revisión final contrastó el repositorio con cada requisito de la guía.
- **Errores de la IA que se corrigieron:**
  - una columna inexistente en la primera tabla de subpreguntas;
  - cifras calculadas de cabeza que no coincidían con los datos (20,0 % en lugar de "unos 21 %");
  - afirmaciones causales que los datos no sostienen.

## 6. Resultados

Todas las figuras y tablas de esta sección son de elaboración propia con datos de Stack Overflow (2022, 2023, 2024, 2025) y Our World in Data (2026).

### 6.1 Análisis univariado

**Figura 1**

*Distribución del salario anual de los desarrolladores (2022–2025)*

![Figura 1](figures/salary_distribution.png)

*Nota.* Escala logarítmica en el eje horizontal. El salario tiene una media de 91.522 USD y una mediana de 72.958 USD; la media supera a la mediana en un 25,4 %. La mitad central gana entre 41.697 y 119.469 USD. La asimetría es de 3,69: unos pocos salarios muy altos estiran la cola derecha. Por eso el análisis usa la mediana.

**Figura 2**

*Distribución de la experiencia y del salario relativo al PIB (2022–2025)*

![Figura 2](figures/experience_and_gdp_ratio_distributions.png)

*Nota.* La experiencia tiene una mediana de 9 años, y la mitad central está entre 4 y 15 años. El desarrollador típico gana 1,41 veces el PIB per cápita de su país, y el 28,2 % gana menos que ese PIB per cápita.

**Figura 3**

*Desarrolladores por región (2022–2025)*

![Figura 3](figures/respondents_by_region.png)

*Nota.* Europa (47,5 %) y América del Norte (29,3 %) reúnen el 76,8 % de las respuestas; África aporta solo el 1,9 % (1.981 personas). Los resultados de las regiones pequeñas son menos precisos.

**Figura 4**

*Distribución por nivel de experiencia y por edad (2022–2025)*

![Figura 4](figures/experience_and_age_levels.png)

*Nota.* Los niveles más frecuentes son 6–10 años (27,5 %) y 11–20 años (26,0 %); el nivel de 0–2 años es el más pequeño (11,9 %). Casi la mitad de los desarrolladores tiene entre 25 y 34 años (47,8 %).

**Figura 5**

*Los 15 lenguajes más usados (2022–2025)*

![Figura 5](figures/top_languages_usage.png)

*Nota.* Cada desarrollador usa 5,3 lenguajes en promedio. JavaScript (66,2 %), SQL (54,6 %) y HTML/CSS (54,0 %) son los más usados. Como casi todos los usan, no pueden marcar diferencias de salario.

### 6.2 SP1: prima salarial por tecnología

**Figura 6**

*Prima salarial por lenguaje: 10 más altas y 5 más bajas (2022–2025)*

![Figura 6](figures/language_salary_premium.png)

*Nota.* Prima frente a la mediana del mismo año y región, para 34 lenguajes con al menos 300 respuestas en los cuatro años.

- **Primas más altas:** Scala (+28,6 %), Erlang (+28,3 %) y Elixir (+25,0 %). Son lenguajes de nicho, con entre 1.106 y 3.264 respuestas cada uno.
- **Prima con uso amplio:** Go (+16,9 %, 14.992 respuestas) y Rust (+12,2 %, 11.289) combinan una prima clara con un uso amplio.
- **Efecto de la región:** comparar dentro de la región reduce las primas brutas. Por ejemplo, la de Ruby baja de +34,6 % a +17,9 %.

**Figura 7**

*Prima salarial por framework: 8 más altas y 7 más bajas (2022–2025)*

![Figura 7](figures/framework_salary_premium.png)

*Nota.* Los frameworks repiten el patrón de su lenguaje.

- **Más altas:** Phoenix (+26,9 %, de Elixir) y Ruby on Rails (+16,5 %, de Ruby).
- **Más bajas:** Laravel (−23,3 %) y Symfony (−13,4 %), los dos de PHP.
- **Los más usados:** React (+0,7 %) y Node.js (−2,0 %) quedan cerca de la mediana.

### 6.3 SP2: experiencia

**Figura 8**

*Salario anual por nivel de experiencia (2022–2025)*

![Figura 8](figures/salary_by_experience_boxplot.png)

*Nota.* El salario mediano pasa de 35.340 USD (0–2 años) a 110.202,5 USD (21+ años): un multiplicador de 3,12. El mayor salto entre niveles está entre 3–5 y 6–10 años, de 51.402 a 74.597 USD. Las cajas se superponen, porque hay mucha variación dentro de cada nivel.

**Figura 9**

*Experiencia laboral y salario anual (2022–2025)*

![Figura 9](figures/experience_vs_salary_scatter.png)

*Nota.* Muestra aleatoria de 4.000 desarrolladores, para evitar la superposición de 103.522 puntos, con la mediana por año de experiencia. La correlación es positiva pero moderada (Spearman 0,43; Pearson 0,27). El salario crece rápido en los primeros años y casi se estanca después de unos 20.

La prima de cada lenguaje cambia según la experiencia:

- **Go** mantiene una prima de +16,7 % a +19,9 % en todos los niveles.
- **Bash/Shell y C++** pagan más con 0–2 años (+11,3 % y +8,3 %) y su prima baja después.
- **TypeScript y Java** suben con los años: de +2,1 % a +5,0 % y de 0,0 % a +3,3 %.
- **PHP** reduce su penalización con la experiencia, de −19,2 % a −12,4 %.

### 6.4 SP3: región

**Figura 10**

*Salario anual por región (2022–2025)*

![Figura 10](figures/salary_by_region_boxplot.png)

*Nota.* Escala logarítmica en el eje vertical; las cajas van de Q1 a Q3 y la línea es la mediana. Las medianas de cada región están en la Tabla 4. Asia es la región más desigual: su media es 1,81 veces la mediana.

**Tabla 4**

*Salario anual mediano por región (2022–2025)*

| Región | Salario mediano (USD) |
|---|---:|
| América del Norte | 135.000 |
| Oceanía | 91.013 |
| Europa | 64.254 |
| América del Sur | 29.214 |
| Asia | 24.600 |
| África | 20.447 |

*Nota.* América del Norte paga 6,6 veces lo que África.

**Figura 11**

*Salario mediano de los desarrolladores y PIB per cápita, por país (2022–2025)*

![Figura 11](figures/gdp_vs_salary_by_country.png)

*Nota.* 72 países con al menos 100 respuestas, en escala logarítmica. La correlación es fuerte (Spearman 0,88; Pearson log–log 0,86): el nivel de ingreso del país explica buena parte de la diferencia entre regiones. En relación con ese ingreso, el orden cambia: el desarrollador típico gana 2,14 veces el PIB per cápita en África, 1,91 en América del Norte y 1,15 en Europa.

**Figura 12**

*Prima salarial de los 12 lenguajes más usados, por región (2022–2025)*

![Figura 12](figures/language_premium_by_region_heatmap.png)

*Nota.* Prima frente a la mediana del mismo año, región y nivel de experiencia; las celdas con menos de 100 respuestas quedan vacías.

- **Go:** positiva en las seis regiones, de +12,5 % (Oceanía) a +42,9 % (Asia).
- **PHP:** negativa en todas, de −7,1 % a −37,8 %.
- **Diferencias entre regiones:** las primas son mucho más amplias en Asia y África; en Europa y Oceanía ningún lenguaje supera el +12,6 %.

### 6.5 SP4: evolución 2022–2025

**Figura 13**

*Salario anual mediano por región, 2022–2025*

![Figura 13](figures/median_salary_trend_by_region.png)

*Nota.* Entre 2022 y 2025 subió el salario mediano de todas las regiones (Tabla 5). 2024 baja en casi todas; ese año hubo menos respuestas con salario (18.286). Las primas de los lenguajes más usados se acortan: Go pasa de +28,0 % a +15,5 % y Bash/Shell de +21,2 % a +9,0 %.

**Tabla 5**

*Cambio del salario anual mediano por región entre 2022 y 2025*

| Región | Cambio 2022–2025 |
|---|---:|
| Europa | +21,2 % (de 59.720 a 72.393 USD) |
| América del Sur | +19,5 % |
| Asia | +15,2 % |
| Oceanía | +10,2 % |
| América del Norte | +7,7 % |
| África | +4,7 % |

### 6.6 Valores atípicos y prueba de hipótesis

**Valores atípicos.**

- **Cuántos son:** con la regla de 1,5 × IQR, 4.446 salarios (4,3 %) superan los 236.127 USD. La mayoría está en América del Norte (3.173).
- **Cuánto pesan:** quitarlos baja la media un 13,1 % y la mediana solo un 4,1 %.
- **Decisión:** se conservan, porque son salarios posibles y los imposibles ya se habían eliminado. El análisis usa medidas robustas.

**Prueba de hipótesis.**

- **Hipótesis:** H₀ dice que el salario relativo medio de quienes usan Go es igual o menor que el de quienes no lo usan; H₁, que es mayor.
- **Resultado:** las varianzas son distintas (2,35 frente a 1,95), así que se usó la prueba de Welch. Dio t = 18,38 y p = 4,1 × 10⁻⁷⁵ < 0,05, por lo que **se rechaza H₀**.
- **Tamaño de la diferencia:** la mediana del salario relativo es 20,0 % mayor entre quienes usan Go. En dólares, la diferencia de medianas es de 19.103 USD.
- **Precaución:** con muestras tan grandes casi cualquier diferencia es significativa, y el resultado indica asociación, no causa.

## 7. Respuesta a la pregunta analítica y hallazgos clave

### 7.1 Respuesta

Entre 2022 y 2025, los lenguajes y frameworks de *backend* y sistemas distribuidos se asocian con los salarios más altos frente a la mediana de la región: Scala (+28,6 %), Erlang (+28,3 %), Elixir (+25,0 %) con su framework Phoenix (+26,9 %), Ruby (+17,9 %) con Ruby on Rails (+16,5 %), Go (+16,9 %) y Rust (+12,2 %), mientras que PHP (−16,7 %) y sus frameworks Laravel (−23,3 %) y Symfony (−13,4 %) se asocian con salarios menores. Esa diferencia cambia con la experiencia: Go mantiene su prima en todos los niveles (+16,7 % a +19,9 %), Bash/Shell y C++ pagan más al inicio de la carrera y TypeScript y Java al final. Cambia todavía más con la región: las primas son mucho más amplias en Asia y África (Go +42,9 % y +26,9 %) que en Europa y Oceanía, donde ningún lenguaje supera el +12,6 %. Aun así, la tecnología pesa menos que la experiencia y la región: el salario mediano se multiplica por 3,1 entre los primeros años y más de 20 años, y la mediana de América del Norte es 6,6 veces la de África, mientras que la mayor prima de un lenguaje no llega a +29 %.

La Tabla 6 resume las tecnologías asociadas con los salarios más altos.

**Tabla 6**

*Tecnologías con mayor prima salarial frente a la mediana de su región (2022–2025)*

| Tecnología | Prima frente a la región |
|---|---:|
| Scala | +28,6 % |
| Erlang | +28,3 % |
| Phoenix (framework de Elixir) | +26,9 % |
| Elixir | +25,0 % |
| Ruby | +17,9 % |
| Go | +16,9 % |
| Ruby on Rails (framework de Ruby) | +16,5 % |
| Rust | +12,2 % |

### 7.2 Hallazgos clave

1. **Go se asocia con un salario mayor en todas las regiones.**
   - *Evidencia:* su prima va de +12,5 % en Oceanía a +42,9 % en Asia y se mantiene entre +16,7 % y +19,9 % en todos los niveles de experiencia. La prueba de Welch rechaza H₀ (p = 4,1 × 10⁻⁷⁵).
   - *Implicación:* es la tecnología con la prima más consistente. Es una asociación: la prima puede reflejar también el tipo de empresa o de cargo.
2. **Las primas más altas son de lenguajes de nicho.**
   - *Evidencia:* Scala, Erlang y Elixir (+25,0 % a +28,6 %) tienen entre 1.106 y 3.264 respuestas cada uno, frente a 14.992 de Go y 11.289 de Rust.
   - *Implicación:* Go y Rust equilibran prima y demanda.
3. **PHP y su ecosistema se asocian con salarios menores en todas las regiones y niveles.**
   - *Evidencia:* PHP −16,7 %, Laravel −23,3 % y Symfony −13,4 %. PHP es negativo en las seis regiones (−7,1 % a −37,8 %) y en los cinco niveles de experiencia (−12,4 % a −22,2 %).
   - *Implicación:* quien trabaja solo con PHP puede mejorar su posición si suma otro lenguaje de *backend*.
4. **La experiencia pesa más que cualquier tecnología.**
   - *Evidencia:* el salario mediano pasa de 35.340 USD (0–2 años) a 110.202,5 USD (21+), un multiplicador de 3,1, frente a una prima máxima de +28,6 % para un lenguaje.
   - *Implicación:* la experiencia se asocia con diferencias de salario mucho mayores que cualquier elección de tecnología.
5. **Donde los salarios son bajos y desiguales, la tecnología marca más diferencia.**
   - *Evidencia:* en Asia y África, Go tiene +42,9 % y +26,9 %, y Bash/Shell +34,8 % y +22,1 %, frente a máximos de +12,6 % en Europa y Oceanía.
   - *Implicación:* en Asia y África, la tecnología se asocia con diferencias de salario mucho mayores que en Europa u Oceanía.

## 8. Recomendaciones

1. **Para quien estudia desarrollo de software:** buscar experiencia profesional temprana, con prácticas, proyectos reales y un primer empleo. La mayor diferencia de salario entre niveles está entre 3–5 y 6–10 años de experiencia (hallazgo 4).
2. **Para quien elige qué aprender:** dominar la base que casi todos usan (JavaScript, SQL, Python, TypeScript) y sumar un lenguaje de *backend* con prima y demanda, como Go o Rust (hallazgos 1 y 2).
3. **Para quien trabaja con PHP:** complementar su perfil con otro lenguaje de *backend*, en lugar de quedarse en un solo ecosistema (hallazgo 3).
4. **Para instituciones formativas como el SENA:** incluir Go o TypeScript en los programas de desarrollo de software, sobre todo en regiones de salarios bajos, donde la prima de la tecnología es mayor (hallazgo 5).
5. **Para quien compara salarios (empresas, reclutadores, aprendices):** usar la mediana y comparar dentro de la misma región. La media y las comparaciones entre países confunden el efecto de la tecnología con el del país (secciones 6.1 y 6.6).

## 9. Limitaciones y próximos pasos

**Limitaciones:**

1. **Cobertura.** Europa y América del Norte reúnen el 76,8 % de las respuestas, y África y Oceanía tienen pocos casos. Además, las regiones mezclan países muy distintos: "Asia" junta a Israel con India.
2. **Período.** Son solo cuatro encuestas (2022–2025). 2024 y 2025 tienen menos respuestas con salario (18.286 y 16.390), y en 2025 no se distingue el tiempo completo, así que esa población es una aproximación.
3. **Calidad de los datos.** El salario es autodeclarado y está en dólares corrientes, mientras que el PIB está en dólares PPA: la relación salario/PIB es una aproximación.
4. **Sesgos.** La encuesta es voluntaria y la responden usuarios de Stack Overflow, que no representan a todos los desarrolladores.
5. **Variables faltantes.** El dataset no incluye el cargo, el tamaño de la empresa, el sector ni el nivel educativo, que también pueden explicar el salario. Por eso los resultados son asociaciones, no causas.
6. **Método.** Cada persona usa varias tecnologías, así que las primas no se pueden sumar.

**Próximos pasos:**

- **Estimar un modelo de regresión del logaritmo del salario** con las tecnologías, la experiencia, el país y el año, para separar el efecto de cada factor. Es el análisis predictivo previsto en la EV02.
- **Agregar el tipo de cargo (`DevType`)** para comprobar si las primas se deben al rol.
- **Repetir el análisis con la encuesta de 2026** cuando se publique.

## 10. Referencias

American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7.ª ed.). https://doi.org/10.1037/0000165-000

Anthropic. (2026). *Claude Code* (modelo Claude Opus 5.5) [Modelo de lenguaje de gran tamaño]. https://claude.com/claude-code

Banco Mundial. (2026). *GDP per capita, PPP (current international $)* (NY.GDP.PCAP.PP.CD) [Conjunto de datos]. https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.CD

Cleveland, W. S., y McGill, R. (1984). Graphical perception: Theory, experimentation, and application to the development of graphical methods. *Journal of the American Statistical Association, 79*(387), 531–554. https://doi.org/10.1080/01621459.1984.10478080

*Curso de IA generativa*. (s. f.). [Material de formación]. Notion. https://educated-show-144.notion.site/Curso-de-IA-Generativa-3764671e02a180f1af79c6a5b042a8a3

Harris, C. R., Millman, K. J., van der Walt, S. J., Gommers, R., Virtanen, P., Cournapeau, D., Wieser, E., Taylor, J., Berg, S., Smith, N. J., Kern, R., Picus, M., Hoyer, S., van Kerkwijk, M. H., Brett, M., Haldane, A., Fernández del Río, J., Wiebe, M., Peterson, P., … Oliphant, T. E. (2020). Array programming with NumPy. *Nature, 585*, 357–362. https://doi.org/10.1038/s41586-020-2649-2

Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering, 9*(3), 90–95. https://doi.org/10.1109/MCSE.2007.55

*Materiales de ciencia de datos*. (s. f.). [Material de formación]. Notion. https://educated-show-144.notion.site/Materiales-de-ciencia-de-datos-3fe4671e02a1807aa6cae213e826c33b

The Matplotlib development team. (s. f.). *Matplotlib documentation* (versión 3.11). Recuperado el 29 de noviembre de 2026, de https://matplotlib.org/stable/

McKinney, W. (2010). Data structures for statistical computing in Python. En S. van der Walt y J. Millman (Eds.), *Proceedings of the 9th Python in Science Conference* (pp. 56–61). https://doi.org/10.25080/Majora-92bf1922-00a

Navia, C. (s. f.). *Fundamentos de prompt engineering: técnicas básicas para diseñar instrucciones efectivas para LLMs* [Diapositivas]. Servicio Nacional de Aprendizaje (SENA).

Our World in Data. (2026). *GDP per capita, PPP (constant 2021 international $)* [Conjunto de datos; datos del Banco Mundial procesados por Our World in Data]. https://ourworldindata.org/grapher/gdp-per-capita-worldbank

The pandas development team. (s. f.). *pandas documentation* (versión 3.1). Recuperado el 29 de noviembre de 2026, de https://pandas.pydata.org/docs/

The pandas development team. (2026). *pandas-dev/pandas: Pandas* (versión 3.1.0) [Software]. Zenodo. https://doi.org/10.5281/zenodo.3509134

The SciPy community. (s. f.). *scipy.stats.ttest_ind* (SciPy v1.18 Manual). Recuperado el 29 de noviembre de 2026, de https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html

Stack Overflow. (2022). *Stack Overflow Developer Survey 2022* [Conjunto de datos]. https://survey.stackoverflow.co/2022

Stack Overflow. (2023). *Stack Overflow Developer Survey 2023* [Conjunto de datos]. https://survey.stackoverflow.co/2023

Stack Overflow. (2024). *Stack Overflow Developer Survey 2024* [Conjunto de datos]. https://survey.stackoverflow.co/2024

Stack Overflow. (2025). *Stack Overflow Developer Survey 2025* [Conjunto de datos]. https://survey.stackoverflow.co/2025

Tukey, J. W. (1977). *Exploratory data analysis*. Addison-Wesley.

Virtanen, P., Gommers, R., Oliphant, T. E., Haberland, M., Reddy, T., Cournapeau, D., Burovski, E., Peterson, P., Weckesser, W., Bright, J., van der Walt, S. J., Brett, M., Wilson, J., Millman, K. J., Mayorov, N., Nelson, A. R. J., Jones, E., Kern, R., Larson, E., … SciPy 1.0 Contributors. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods, 17*, 261–272. https://doi.org/10.1038/s41592-019-0686-2

Welch, B. L. (1947). The generalization of "Student's" problem when several different population variances are involved. *Biometrika, 34*(1–2), 28–35. https://doi.org/10.1093/biomet/34.1-2.28

Wilke, C. O. (2019). *Fundamentals of data visualization: A primer on making informative and compelling figures*. O'Reilly Media. https://clauswilke.com/dataviz/
