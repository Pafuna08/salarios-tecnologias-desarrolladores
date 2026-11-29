# Bitácora de prompts – Proyecto final de ciencia de datos

**Evidencia:** GA1-220501094-01-AA1-EV09 – Proyecto final: informe analítico de la idea de proyecto de ciencia de datos

> **Instrucciones para el aprendiz**
>
> En este proyecto final debes usar asistentes de inteligencia artificial (ChatGPT, Claude, Gemini, Copilot u otros) para apoyar **cada apartado** del desarrollo. Esta bitácora es la evidencia de ese uso. Guárdala como `prompts.md` en la raíz de tu repositorio y actualízala mientras avanzas, no al final.
>
> 1. Registra **mínimo 1 y máximo 3 prompts por apartado**. Elige los más relevantes: los que generaron la versión inicial y los que corrigieron o mejoraron el resultado.
> 2. Copia cada prompt **completo y literal**, tal como lo escribiste. No lo resumas ni lo reescribas después.
> 3. Indica la o las **técnicas de prompting** que aplicaste. Usa los nombres del catálogo de la sección 0.
> 4. Enlaza la **evidencia del resultado**: el commit, la celda del notebook, la figura o la sección del informe donde quedó lo que generó la IA.
> 5. Explica cómo **verificaste y ajustaste** la respuesta. La IA se equivoca: inventa columnas, funciones, cifras y referencias. Tú eres responsable de todo lo que entregas, y en la sustentación tendrás que explicar cualquier línea de código o cifra del informe.
> 6. Si quieres, adjunta la conversación completa como enlace compartido o archivo en la carpeta `docs/ai_conversations/`.
>
> **Uso responsable:** no pegues datos personales, sensibles o con restricciones de distribución en un asistente de IA. Si tu dataset los tiene, comparte con la IA solo la estructura (nombres de columnas, tipos y unas filas de ejemplo anonimizadas o inventadas).

---

## Ficha del proyecto

| Campo | Registro |
|---|---|
| Aprendiz | Pablo Enrique Fuenmayor Osuna |
| Ficha | 3223873 – Tecnología en Análisis y Desarrollo de Software (ADSO) |
| Nombre del proyecto | Tecnologías y salarios de desarrolladores de software |
| Pregunta analítica | ¿Qué lenguajes de programación y frameworks se asocian con un salario anual mayor entre desarrolladores profesionales de tiempo completo, y cuánto cambia esa diferencia según los años de experiencia y la región, entre 2022 y 2025? |
| URL del repositorio | https://github.com/Pafuna08/salarios-tecnologias-desarrolladores |
| Asistentes de IA usados (nombre y versión o modelo) | Claude Code (modelo Claude Opus 5.5, Anthropic), dentro de Visual Studio Code |

---

## Índice

0. [Catálogo de técnicas de prompting](#0-catálogo-de-técnicas-de-prompting)
1. [Planteamiento: pregunta analítica y subpreguntas](#1-planteamiento-pregunta-analítica-y-subpreguntas)
2. [Diccionario de datos y verificación del dataset](#2-diccionario-de-datos-y-verificación-del-dataset)
3. [Carga y validación de los datos](#3-carga-y-validación-de-los-datos)
4. [Análisis univariado](#4-análisis-univariado)
5. [Análisis bivariado y por segmentos](#5-análisis-bivariado-y-por-segmentos)
6. [Visualización de datos](#6-visualización-de-datos)
7. [Hallazgos, respuesta a la pregunta y recomendaciones](#7-hallazgos-respuesta-a-la-pregunta-y-recomendaciones)
8. [Informe analítico](#8-informe-analítico)
9. [Versionamiento y documentación del repositorio](#9-versionamiento-y-documentación-del-repositorio)
10. [Sustentación](#10-sustentación)
11. [Depuración y corrección de errores](#11-depuración-y-corrección-de-errores)
12. [Resumen y reflexión sobre el uso de la IA](#12-resumen-y-reflexión-sobre-el-uso-de-la-ia)

---

## 0. Catálogo de técnicas de prompting

Usa estos nombres en el campo «Técnica(s) de prompting». Un mismo prompt puede combinar varias.

| Técnica | En qué consiste | Ejemplo breve |
|---|---|---|
| **Zero-shot** | Pedir la tarea directamente, sin ejemplos. | «Explica qué mide la desviación estándar.» |
| **Few-shot** | Dar uno o varios ejemplos del resultado esperado para que la IA siga el patrón. | «Así redacté un hallazgo: […]. Redacta los demás con el mismo formato.» |
| **Rol o persona** | Asignar a la IA un rol experto. | «Actúa como analista de datos senior…» |
| **Contexto estructurado** | Dar la información necesaria: proyecto, pregunta, columnas, tipos de datos, objetivo. | «Mi dataset tiene estas columnas y tipos: […].» |
| **Formato de salida** | Indicar cómo debe ser la respuesta: tabla, lista, código comentado, Markdown, extensión. | «Responde con una tabla de 4 columnas.» |
| **Delimitadores** | Separar con marcas claras las instrucciones de los datos o el código. | «Revisa el código entre ```: […]» |
| **Restricciones** | Poner límites explícitos: librerías permitidas, longitud, lo que no debe hacer. | «Usa solo Pandas y Matplotlib; no uses bucles for.» |
| **Cadena de pensamiento (paso a paso)** | Pedir que razone o explique por etapas antes de concluir. | «Explica paso a paso por qué elegirías ese gráfico.» |
| **Descomposición o encadenamiento de prompts** | Dividir una tarea grande en varios prompts sucesivos, cada uno sobre la salida del anterior. | Prompt 1: subpreguntas → Prompt 2: análisis de cada una. |
| **Refinamiento iterativo** | Corregir o mejorar la respuesta anterior con instrucciones nuevas. | «Bien, pero agrega etiquetas a los ejes y la unidad.» |
| **Autoverificación o crítica** | Pedir que la IA revise su propia respuesta o la tuya y señale errores. | «Revisa si esta interpretación se sostiene con estos resultados.» |
| **Generación de alternativas** | Pedir varias opciones para comparar y elegir. | «Propón 3 formas de visualizar esta relación y sus ventajas.» |

---

## Cómo registrar cada prompt

Copia este bloque para cada prompt. En los apartados de abajo ya está preparado.

| Campo | Registro |
|---|---|
| Herramienta y versión | Nombre del asistente y modelo |
| Técnica(s) de prompting | Nombres del catálogo |
| Objetivo del prompt | Qué querías obtener |
| Evidencia del resultado | Enlace al commit, celda, archivo o sección |

```text
Pega aquí el prompt completo, tal como lo escribiste.
```

**Verificación y ajustes:** qué revisaste (ejecutaste el código, comparaste con la documentación, contrastaste cifras con el notebook), qué corregiste y qué descartaste de la respuesta.

---

## 1. Planteamiento: pregunta analítica y subpreguntas

*Usa la IA para revisar la pregunta analítica de la EV02 y dividirla en 3 a 5 subpreguntas que se puedan responder con tu dataset.*

**Prompt 1:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Rol o persona, contexto estructurado, delimitadores, formato de salida, restricciones |
| Objetivo del prompt | Revisar la pregunta analítica de la EV02 y dividirla en 4 subpreguntas que se puedan responder con las columnas reales del dataset procesado |
| Evidencia del resultado | Primera versión en [`docs/ai_conversations/02_subquestions.md`](docs/ai_conversations/02_subquestions.md); versión final en la sección 2.1 de [`notebooks/analytical_report.ipynb`](notebooks/analytical_report.ipynb) y en la sección 3 de [`reports/analytical_report.md`](reports/analytical_report.md); commit «feat: add data dictionary and load processed data» ([`27aa117`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/27aa117)) |

```text
<rol>Actúa como analista de datos senior especializado en el mercado laboral tecnológico.</rol>
<contexto>Proyecto: Tecnologías y salarios de desarrolladores de software. Pregunta analítica (EV02): ¿Qué lenguajes de programación y frameworks se asocian con un salario anual mayor entre desarrolladores profesionales de tiempo completo, y cuánto cambia esa diferencia según los años de experiencia y la región, entre 2022 y 2025? Tipo de análisis: descriptivo (principal) y diagnóstico (complemento). Dataset: data/processed/developers.parquet (una fila por desarrollador) y developer_languages.parquet / developer_frameworks.parquet (una fila por desarrollador y tecnología).</contexto>
<instruccion>Revisa si la pregunta es clara y medible, y divídela en 4 subpreguntas que se puedan responder SOLO con las columnas reales de esos archivos.</instruccion>
<formato>Tabla con: subpregunta, columnas que usa, operación de pandas sugerida y tipo de gráfico.</formato>
```

**Verificación y ajustes:** La IA confirmó que la pregunta es clara y medible. Propuso precisar tres términos ("se asocian" como asociación y no causa, "región" como la región continental de OWID y "experiencia" como `work_exp`), además de 4 subpreguntas: tecnologías, experiencia, región y evolución en el tiempo. La tabla no se usó tal cual: se revisó con el prompt 2, que encontró errores.

**Prompt 2:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Autoverificación o crítica, descomposición o encadenamiento de prompts, restricciones |
| Objetivo del prompt | Comprobar que la tabla del prompt 1 usa columnas que existen y gráficos acordes con la Tabla 3 de la EV08 |
| Evidencia del resultado | Revisión y cambios en [`docs/ai_conversations/02_subquestions.md`](docs/ai_conversations/02_subquestions.md); tabla final en la sección 2.1 del notebook; commit «feat: add data dictionary and load processed data» ([`27aa117`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/27aa117)) |

```text
Revisa la tabla de subpreguntas que acabas de proponer. Comprueba que cada columna existe en los archivos de data/processed/ y que cada gráfico corresponde al tipo de variable según la Tabla 3 de mi EV08 (J:\Games\Ciencia de datos con Python\EV08). Corrige lo que no cumpla y explica cada cambio.
```

**Verificación y ajustes:** Se leyeron las columnas reales de los tres archivos con `pd.read_parquet(...).columns` y la Tabla 3 del documento de la EV08. La revisión encontró cuatro problemas en la primera tabla:

1. `salary_rel_group` no existe en `data/processed/`, porque solo se calculó dentro del notebook de preparación. Ahora se calcula en el notebook con `transform`.
2. `language` y `framework` están en las tablas puente. La operación tiene que empezar con un `merge` por `year` + `response_id`.
3. Se proponía un gráfico de líneas para el nivel de experiencia, que es ordinal y no temporal. Se cambió por un diagrama de caja.
4. Faltaba una relación entre dos variables cuantitativas en la SP3. Se agregó la dispersión del PIB per cápita frente al salario por país.

---

## 2. Diccionario de datos y verificación del dataset

*Usa la IA para construir el diccionario de datos (variable, descripción, tipo en Pandas, tipo de variable estadística y unidad) y para revisar si quedaron problemas de calidad pendientes de la EV05.*

**Prompt 1:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Rol o persona, delimitadores, restricciones, formato de salida, descomposición o encadenamiento de prompts |
| Objetivo del prompt | Construir el diccionario de datos con los tipos reales y comprobar si quedó alguna acción de limpieza pendiente del diagnóstico |
| Evidencia del resultado | Secciones 2.2 y 2.3 de [`notebooks/analytical_report.ipynb`](notebooks/analytical_report.ipynb); sensibilidad del recorte en la sección 3.1 de [`notebooks/data_preparation.ipynb`](notebooks/data_preparation.ipynb) y en `data/processed/salary_trim_sensitivity.csv`; sección 4 de [`reports/analytical_report.md`](reports/analytical_report.md); commit «feat: add data dictionary and load processed data» ([`27aa117`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/27aa117)) |

```text
<rol>Actúa como analista de datos que documenta datasets para un informe.</rol>
<instruccion>Construye el diccionario de datos de developers.parquet con: variable, descripción, tipo en pandas, tipo de variable estadística (nominal, ordinal, discreta o continua) y unidad. Lee los tipos del archivo real con dtypes; no los supongas. Después compara las acciones propuestas en la sección 6 de reports/data_quality.md con lo que hizo notebooks/data_preparation.ipynb y dime si queda algún problema de calidad pendiente; si queda, corrígelo y documéntalo.</instruccion>
<formato>Diccionario en tabla Markdown; pendientes en lista.</formato>
```

**Verificación y ajustes:**

- **Tipos:** se leyeron con `dtypes` y con las categorías de cada variable. El notebook compara los 17 tipos con el diccionario usando `assert`, y coinciden todos.
- **Clasificación estadística:** se contrastó con la Tabla 2 de la EV08. Por eso `work_exp` quedó como continua (es tiempo, igual que el ejemplo "tiempo de entrega") y `year` como temporal.
- **Acciones del diagnóstico:** de las diez, la única pendiente era comparar los resultados con y sin el recorte de atípicos. Se agregó al notebook de preparación y se exportó a `salary_trim_sensitivity.csv`. El resultado: la media de 2022 baja de 169.073 a 96.840 USD, la mediana cambia como mucho 1.621 USD y las primas por lenguaje como mucho 2,4 puntos.
- **Comprobación tras el cambio:** al volver a ejecutar el notebook de preparación, los otros seis archivos procesados salieron idénticos (se comparó el md5).
- **Columnas sin armonizar:** `RemoteWork` y `Currency` se documentaron como "no aplica", porque la pregunta no las usa.

---

## 3. Carga y validación de los datos

*Usa la IA para generar o revisar el código que carga el dataset procesado con rutas relativas y valida `shape`, `dtypes` e `info()` frente al diccionario de datos.*

**Prompt 1:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Contexto estructurado, delimitadores, restricciones, formato de salida |
| Objetivo del prompt | Crear el notebook con un encabezado por momento, cargar los datos con rutas relativas y validar la carga frente al diccionario |
| Evidencia del resultado | Configuración y Momento 3 de [`notebooks/analytical_report.ipynb`](notebooks/analytical_report.ipynb); commit «feat: add data dictionary and load processed data» ([`27aa117`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/27aa117)) |

```text
<contexto>Rama feature/analytical-report. Notebook nuevo: notebooks/analytical_report.ipynb.</contexto>
<instruccion>Crea el notebook con un encabezado Markdown por cada momento de la guía. Importa pandas y matplotlib, carga los datasets procesados con rutas relativas a la raíz del proyecto y valida la carga con shape, dtypes e info(). Comprueba con assert que los tipos coinciden con el diccionario de datos.</instruccion>
<restricciones>Usa pathlib, sin rutas absolutas como C:\ o J:\. Solo pandas, numpy y matplotlib.</restricciones>
<formato>Código comentado en español, una idea por celda.</formato>
```

**Verificación y ajustes:**

- **Ejecución:** el notebook se ejecutó de principio a fin con `jupyter nbconvert --execute`.
- **Validaciones con `assert`:** pasaron todas: tamaño (104.096 × 17), columnas y tipos iguales al diccionario, orden de las variables ordinales, clave `year` + `response_id` única, salario sin nulos y tablas puente enlazadas con `validate='m:1'`.
- **Rutas:** se buscaron rutas absolutas en el notebook y no hay ninguna. Las rutas salen de `Path.cwd()`, así que el notebook funciona desde `notebooks/` o desde la raíz.
- **Dependencias:** Matplotlib no estaba instalado en el entorno. Se instaló la versión 3.11.2 y se agregó a `requirements.txt`.
- **Ajuste a la salida de la IA:** se agregó una tabla de nulos por columna, para que las cifras de nulos que cita la interpretación se vean en una salida.

---

## 4. Análisis univariado

*Usa la IA para generar el código de medidas de tendencia central, dispersión y frecuencias, y para apoyar la interpretación de cada resultado.*

Los prompts 1 y 2 son la práctica del Momento 1: el mismo pedido, primero sin técnicas y después con técnicas. La media es una medida univariada, por eso se registran en este apartado.

**Prompt 1 (práctica del Momento 1, versión simple):**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Zero-shot |
| Objetivo del prompt | Obtener el código que calcula la media de una columna, sin dar contexto |
| Evidencia del resultado | [`docs/ai_conversations/01_practice_mean.md`](docs/ai_conversations/01_practice_mean.md); commit «feat: add univariate analysis» ([`57188dc`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/57188dc)) |

```text
¿Cómo calculo la media de una columna en pandas?
```

**Verificación y ajustes:** La respuesta fue genérica: `pd.read_csv('datos.csv')` y `df['columna'].mean()`, con un archivo y una columna inventados. Es correcta como sintaxis, pero no se puede ejecutar sobre el proyecto y no compara la media con nada. Se descartó y sirvió de punto de comparación para el prompt 2.

**Prompt 2 (práctica del Momento 1, versión mejorada):**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Rol o persona, contexto estructurado, delimitadores, restricciones, formato de salida |
| Objetivo del prompt | Obtener código ejecutable sobre el dataset real que compare la media y la mediana del salario, en total y por año |
| Evidencia del resultado | Sección 4.1 de [`notebooks/analytical_report.ipynb`](notebooks/analytical_report.ipynb); comparación en [`docs/ai_conversations/01_practice_mean.md`](docs/ai_conversations/01_practice_mean.md); commit «feat: add univariate analysis» ([`57188dc`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/57188dc)) |

```text
<rol>Actúa como analista de datos senior que enseña Python a aprendices del SENA.</rol>
<contexto>Uso pandas 3.1. Mi DataFrame se llama developers y lo cargo desde data/processed/developers.parquet. La columna salary_usd es el salario anual en dólares (Float64, sin nulos) y year es el año de la encuesta (int16, de 2022 a 2025).</contexto>
<instruccion>Escribe el código que calcula la media de salary_usd para todo el dataset y para cada año, y compárala con la mediana.</instruccion>
<restricciones>Usa solo pandas. No uses bucles for. Redondea a 0 decimales.</restricciones>
<formato>Código comentado en español y, debajo, máximo 3 líneas que expliquen por qué en un salario conviene mirar también la mediana.</formato>
```

**Verificación y ajustes:**

- **Comprobación del código:** se ejecutó sobre los datos reales. Usa la ruta y las columnas del proyecto, cumple las restricciones (solo pandas, sin `for`, redondeo a 0) y dio una media de 91.522 USD frente a una mediana de 72.958 USD.
- **Diferencia con el prompt 1:** este código sí se pudo usar tal cual en la sección 4.1 del notebook.
- **Ajuste:** se agregó una línea que calcula cuánto supera la media a la mediana (25,4 %), porque la interpretación citaba un porcentaje que no aparecía en ninguna salida.

**Prompt 3:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Rol o persona, contexto estructurado, delimitadores, restricciones, formato de salida |
| Objetivo del prompt | Hacer el análisis univariado completo, con gráficas según la EV08 e interpretaciones que no inventen cifras |
| Evidencia del resultado | Momento 4 (secciones 4.2 y 4.3) de [`notebooks/analytical_report.ipynb`](notebooks/analytical_report.ipynb); figuras 1 a 5 de [`reports/analytical_report.md`](reports/analytical_report.md); commit «feat: add univariate analysis» ([`57188dc`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/57188dc)) |

```text
<rol>Actúa como estadístico que explica resultados a personas que no son expertas.</rol>
<instruccion>Haz el análisis univariado. Para salary_usd, work_exp y salary_gdp_ratio calcula media, mediana, desviación estándar, rango, cuartiles e IQR. Para region, exp_level, age y los lenguajes calcula frecuencias absolutas y relativas con value_counts. Representa cada variable con la gráfica que le corresponde según la Tabla 3 de mi EV08. Después de cada resultado escribe una interpretación de 2 a 3 líneas: qué muestra el dato y por qué importa para la pregunta.</instruccion>
<restricciones>Sigue la Lección 1 del material «Análisis estadístico de datos». No inventes cifras: cada número de una interpretación debe aparecer en una salida del notebook.</restricciones>
```

**Verificación y ajustes:**

- **Medidas:** se calcularon con `describe()` y con una función propia que agrega rango, IQR y asimetría, como en la Lección 1 del material.
- **Gráficas según la Tabla 3 de la EV08:**
  - Histogramas para las cuantitativas continuas. El salario se muestra en escala logarítmica por su asimetría de 3,69.
  - Barras ordenadas de mayor a menor para las nominales (región y lenguajes).
  - Barras en orden natural para las ordinales (nivel de experiencia y edad).
- **Cifras de las interpretaciones:** se revisaron con un script que busca cada número del texto en las salidas del notebook. Encontró una cifra que nadie había calculado: la IA escribió "una cuarta parte gana menos que el PIB per cápita", pero el valor real es 28,2 %. Se agregó esa salida y se corrigió el texto.
- **Revisión visual de las figuras:** la etiqueta "Under 18" se tradujo como "Menor de 18" y se agregó el separador de miles al eje Y.

---

## 5. Análisis bivariado y por segmentos

*Usa la IA para responder las subpreguntas con `groupby()`, `agg()`, `pivot_table()` y correlaciones, y para analizar valores atípicos o, si aplica, una prueba de hipótesis.*

**Prompt 1:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Descomposición o encadenamiento de prompts, cadena de pensamiento (paso a paso), restricciones |
| Objetivo del prompt | Responder las 4 subpreguntas con `groupby`, `agg` y `pivot_table`, analizar los atípicos y probar una hipótesis sobre Go |
| Evidencia del resultado | Momento 5 (secciones 5.1 a 5.6) de [`notebooks/analytical_report.ipynb`](notebooks/analytical_report.ipynb); sección 6 de [`reports/analytical_report.md`](reports/analytical_report.md); commit «feat: add bivariate and segment analysis» ([`41ced22`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/41ced22)) |

```text
Con las subpreguntas del apartado 1, respóndelas una por una con groupby, agg y pivot_table. Incluye: correlación y diagrama de dispersión entre dos variables cuantitativas, boxplot de salario por región, gráfico de líneas de la evolución 2022–2025 y la identificación de valores atípicos con la regla de 1,5 × IQR, explicando cómo influyen en los resultados. Agrega una prueba de hipótesis como en la Lección 3 del material: ¿los desarrolladores que usan Go tienen un salario mayor que los que no lo usan? Explica paso a paso cómo formulas H0 y H1, qué prueba eliges y cómo interpretas el valor p.
```

**Verificación y ajustes:**

- **Primas recalculadas:** las primas por lenguaje y por framework se calcularon de nuevo desde las tablas puente y se compararon con `technology_salary.csv` de la actividad anterior usando `assert np.allclose`. Las 57 coinciden.
- **Correlaciones:** se calcularon tres coeficientes (Pearson, Spearman y Pearson con el logaritmo del salario), porque la relación entre experiencia y salario no es lineal.
- **Dispersión:** con 104.096 puntos, la Tabla 3 de la EV08 advierte contra la superposición. Por eso la experiencia se graficó con una muestra aleatoria de 4.000 puntos y una línea de medianas, y el PIB con un punto por país.
- **Prueba de hipótesis:** sigue la Lección 3 del material. Primero compara las varianzas con `np.var` (2,35 frente a 1,95); después aplica `st.ttest_ind(..., equal_var=False, alternative='greater')`. Se comprobó en la firma de la función instalada que `ttest_ind` acepta `equal_var` y `alternative`. En la revisión final (apartado 8, prompt 2) también se confirmó en la documentación oficial de SciPy.
- **Corrección de una cifra:** la IA había escrito que la mediana relativa de quienes usan Go era "unos 21 %" mayor, calculado de cabeza con valores redondeados (1,17 / 0,97). Al agregar la salida, el valor exacto es 20,0 %, y se corrigió.
- **Atípicos:** con la regla de 1,5 × IQR son 4.446 salarios altos (4,3 %). La media cambia −13,1 % y la mediana −4,1 %. Se decidió conservarlos, porque los salarios imposibles ya se habían eliminado en la preparación.

---

## 6. Visualización de datos

*Usa la IA para elegir el gráfico adecuado a cada tipo de variable, generar el código con Matplotlib o Seaborn (título, ejes, unidades, leyenda) y exportar las figuras a `reports/figures/`.*

**Prompt 1:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Generación de alternativas, restricciones |
| Objetivo del prompt | Comparar tres formas de visualizar la prima salarial por lenguaje y elegir la mejor con un criterio explícito |
| Evidencia del resultado | Celda «Elección del gráfico (apartado 6)» de la sección 5.1 de [`notebooks/analytical_report.ipynb`](notebooks/analytical_report.ipynb); figura [`language_salary_premium.png`](reports/figures/language_salary_premium.png); commit «feat: export report figures» ([`dd8497e`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/dd8497e)) |

```text
Propón 3 formas de visualizar la prima salarial por lenguaje, con ventajas y desventajas de cada una, y elige la mejor según la Tabla 3 de mi EV08 y el material «Visualización de datos».
```

**Verificación y ajustes:** La IA comparó tres opciones: barras horizontales ordenadas, un gráfico de puntos con la prima bruta y la regional, y un mapa de calor. Eligió las barras, que coinciden con la Tabla 3 de la EV08 para una variable nominal ("barras ordenadas de mayor a menor"). Esa misma tabla dice que hay que evitar más de 12 a 15 categorías, así que se muestran las 10 primas más altas y las 5 más bajas, en lugar de los 34 lenguajes. El mapa de calor no se descartó: se usó para el cruce lenguaje × región, donde sí corresponde.

**Prompt 2:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Delimitadores, restricciones, formato de salida |
| Objetivo del prompt | Dejar las figuras finales completas y exportadas a `reports/figures/` |
| Evidencia del resultado | 13 figuras en [`reports/figures/`](reports/figures/) y la función `guardar()` de la configuración del notebook; commit «feat: export report figures» ([`dd8497e`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/dd8497e)) |

```text
<instruccion>Genera las figuras finales: mínimo 5, de al menos 3 tipos distintos. Cada una con título, ejes con etiqueta y unidad, leyenda cuando aplique y fuente de los datos. Guárdalas con plt.savefig en reports/figures/ con nombres en inglés.</instruccion>
<restricciones>Solo matplotlib, dpi 150, colores con un propósito, sin elementos decorativos.</restricciones>
```

**Verificación y ajustes:**

- **Cantidad y tipos:** se generaron 13 figuras de 6 tipos: histograma, barras, diagrama de caja, dispersión, líneas y mapa de calor.
- **Requisitos de cada figura:** todas tienen título, ejes con unidad, la fuente al pie y se guardaron a 150 dpi con nombres en inglés.
- **Colores con un propósito:** azul por encima de la referencia y naranja por debajo; un color fijo por región.
- **Revisión visual:** se revisaron 9 de las 13 figuras y se corrigieron cinco detalles:
  - el mapa de calor mostraba "-0";
  - las etiquetas de Brasil y Colombia se superponían;
  - la nota del boxplot por región tapaba un bigote;
  - el eje Y del histograma no tenía separador de miles;
  - la edad decía "Under 18".
- **Revisión final (apartado 8, prompt 2):** se revisaron las 4 figuras restantes. La nota del boxplot por experiencia tapaba el bigote del nivel 21+ y se movió. También se cambió `fig.savefig` por `plt.savefig`, como pedía este prompt.

---

## 7. Hallazgos, respuesta a la pregunta y recomendaciones

*Usa la IA para redactar hallazgos (qué se encontró, con qué evidencia y qué implica), responder la pregunta analítica, proponer recomendaciones y reconocer limitaciones. Dale tus resultados reales: no le pidas que invente cifras.*

**Prompt 1:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Few-shot, restricciones, formato de salida |
| Objetivo del prompt | Redactar hallazgos con el formato qué–evidencia–implicación, la respuesta a la pregunta, recomendaciones, limitaciones y próximos pasos, usando solo resultados reales |
| Evidencia del resultado | Momento 6 de [`notebooks/analytical_report.ipynb`](notebooks/analytical_report.ipynb); secciones 7, 8 y 9 de [`reports/analytical_report.md`](reports/analytical_report.md); commit «docs: add analytical report» ([`beae789`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/beae789)) |

```text
Con los resultados reales del notebook, redacta de 3 a 5 hallazgos con el mismo formato de este ejemplo:
"**Hallazgo:** Go se asocia con un salario mayor en todas las regiones. **Evidencia:** su prima frente a la mediana de la región va de +12,5 % en Oceanía a +42,9 % en Asia. **Implicación:** aprender Go es una apuesta con respaldo en cualquier mercado."
Después responde la pregunta analítica en un párrafo con cifras, propone al menos 3 recomendaciones que salgan directamente de los hallazgos y lista las limitaciones y los próximos pasos. No inventes cifras.
```

**Verificación y ajustes:** La IA redactó 5 hallazgos con el formato del ejemplo, una respuesta a la pregunta, 5 recomendaciones (cada una indica de qué hallazgo sale), 6 limitaciones y 3 próximos pasos. Las cifras del ejemplo (+12,5 % y +42,9 %) se confirmaron en la tabla `prima_region` del notebook. La primera versión no se dejó tal cual: se revisó con el prompt 2.

**Prompt 2:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Autoverificación o crítica, descomposición o encadenamiento de prompts |
| Objetivo del prompt | Contrastar cada cifra y cada afirmación con las salidas del notebook y corregir lo que no se sostenga |
| Evidencia del resultado | Detalle de la revisión en [`docs/ai_conversations/03_findings_self_check.md`](docs/ai_conversations/03_findings_self_check.md); Momento 6 del notebook corregido; commit «docs: add analytical report» ([`beae789`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/beae789)) |

```text
Revisa los hallazgos, la respuesta y las recomendaciones que acabas de redactar. Contrasta cada cifra con la salida del notebook donde aparece y marca cualquier afirmación que los datos no sostengan. Corrige lo que encuentres y dime qué cambiaste.
```

**Verificación y ajustes:** Se usó un script que extrae cada número del texto y lo busca en las salidas del notebook con el mismo redondeo. Además, las cifras derivadas se revisaron a mano. Los cambios fueron estos:

- **Dos cifras estaban mal:** la IA había escrito "unos 21 %" y el valor real es 20,0 %; "una cuarta parte" era en realidad el 28,2 %.
- **Siete cifras eran correctas pero no se veían en ninguna salida** (25,4 %, 3,12, 6,6, 76,8 %, −13,1 %, −4,1 % y 1.621 USD), y una expresión era imprecisa: "casi duplica", que en realidad es 1,81 veces. Se agregaron las salidas que las muestran.
- **Había afirmaciones causales que los datos no sostienen**, porque la encuesta es de corte transversal:
  - la implicación del ejemplo, "aprender Go es una apuesta con respaldo en cualquier mercado";
  - "la decisión con más efecto en el salario";
  - "tiene más efecto en el salario";
  - "el mayor aumento ocurre entre 3 y 10 años".

  Se reescribieron como asociaciones.

Después de los cambios, el script no encuentra ninguna cifra sin respaldo.

---

## 8. Informe analítico

*Usa la IA para estructurar el informe, redactar o mejorar el resumen ejecutivo, la metodología y las limitaciones, y revisar el formato APA 7.ª. Comprueba que cada referencia existe: la IA suele inventar fuentes.*

**Prompt 1:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Rol o persona, delimitadores, restricciones, formato de salida |
| Objetivo del prompt | Redactar el informe analítico con los 10 apartados de la guía, en APA 7.ª, sin cifras ni referencias inventadas, y exportarlo a PDF |
| Evidencia del resultado | [`reports/analytical_report.md`](reports/analytical_report.md), [`reports/analytical_report.pdf`](reports/analytical_report.pdf) y el script [`scripts/export_report_pdf.py`](scripts/export_report_pdf.py); commit «docs: add analytical report» ([`beae789`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/beae789)) |

```text
<rol>Actúa como redactor técnico de informes analíticos con normas APA 7.ª.</rol>
<instruccion>Redacta reports/analytical_report.md con los 10 apartados de la guía EV09 (portada, resumen ejecutivo de máximo media página, contexto, datos, metodología con el uso de la IA, resultados con figuras numeradas e interpretadas, respuesta y hallazgos, recomendaciones, limitaciones y próximos pasos, referencias). Exporta también reports/analytical_report.pdf.</instruccion>
<restricciones>Cada cifra debe coincidir con una salida del notebook. No inventes referencias: usa solo fuentes que puedas comprobar (fuentes de datos, documentación oficial, las referencias de mi EV08) y cita a Claude como asistente de IA en APA 7.ª.</restricciones>
```

**Verificación y ajustes:**

- **Estructura:** los 10 apartados de la guía, numerados del 1 (portada) al 10 (referencias). La primera versión empezaba a numerar en el resumen ejecutivo y se corrigió.
- **Figuras:** son 13, numeradas y tituladas al estilo APA, cada una con su nota interpretativa.
- **Cifras:** cada número del informe se buscó en las salidas de los dos notebooks. Apareció un "99,5 %" calculado y no impreso, y se reemplazó por el 0,5 % sin PIB, que sí aparece en las salidas.
- **Referencias:** cada una se comprobó.
  - Las URL respondieron con código 200.
  - Los DOI que las editoriales bloquean (403) se confirmaron en la API de doi.org (código 1 = el DOI existe).
  - El indicador del Banco Mundial se confirmó en su API.
  - Se usaron referencias reales de la EV08 (Cleveland y McGill, Tukey, Wilke, APA) y se agregaron pandas, NumPy, Matplotlib, SciPy, la prueba de Welch y el asistente de IA.
- **Formato:** número y título de cada figura en líneas separadas; la portada con una línea por dato, porque al principio se unían en un solo párrafo.
- **PDF:** se generó con Edge en modo headless (19 páginas, 13 imágenes) y se revisó una captura del HTML intermedio.

**Prompt 2:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Rol o persona, autoverificación o crítica |
| Objetivo del prompt | Revisar como evaluador que el repositorio cumple todo lo que exige la guía EV09 y corregir lo que falte |
| Evidencia del resultado | Lista de verificación en [`docs/ai_conversations/04_final_review.md`](docs/ai_conversations/04_final_review.md); correcciones en el commit «fix: apply final review to notebook, figures and report» ([`fec277f`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/fec277f)) |

```text
quiero que asumas el rol de un experto analista y evaluador y compruebes que la guia se cumple  totalmente con todo lo exigido
```

**Verificación y ajustes:** La revisión combinó un script de auditoría, la relectura de cada afirmación contra las salidas y la documentación, y la revisión de las figuras que faltaban. Lo esencial ya se cumplía; se corrigió esto:

- **APA:** 9 de las 20 referencias no se citaban en el texto, las 6 tablas no tenían número ni título, el material de Navia tenía un año (2026) que la fuente no indica y la cita de Stack Overflow no usaba el formato APA. Ahora las 23 referencias se citan (se agregó la documentación oficial de pandas, Matplotlib y SciPy), las tablas están numeradas del 1 al 6 y la lista de referencias del PDF tiene sangría francesa.
- **Requisitos al pie de la letra:** la respuesta a la pregunta quedó en un solo párrafo, las limitaciones se ordenaron por cobertura, período, calidad, sesgos y variables faltantes, las figuras se guardan con `plt.savefig` y el notebook tiene un encabezado para cada momento.
- **Afirmaciones inexactas:** se corrigieron ocho, entre ellas "menos de 2,4 puntos" (era como mucho 2,4), "33 lugares" (eran 22), "se abrió cada PNG" (faltaban 4) y "la encuesta más grande" (sin fuente). El detalle está en la lista de verificación.
- **Documentación oficial:** se consultaron las páginas de `ttest_ind`, `transform`, `value_counts`, `pivot_table`, `plt.savefig` y `boxplot`, y todos los parámetros usados aparecen documentados.
- **Figura:** la nota del boxplot por experiencia tapaba un bigote y se movió.
- **Comprobación final:** el notebook se ejecutó completo sin errores y solo cambió la figura corregida (las otras 12 salieron idénticas). El informe pasó otra vez la verificación de cifras y de citas, y el PDF se regeneró (20 páginas, 13 imágenes).

---

## 9. Versionamiento y documentación del repositorio

*Usa la IA para redactar el README (descripción, resultados, estructura e instrucciones de ejecución), revisar `requirements.txt` y `.gitignore`, o resolver dudas de Git (ramas, fusiones, etiqueta `v1.0.0`).*

**Prompt 1:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Zero-shot, restricciones |
| Objetivo del prompt | Actualizar el README, revisar dependencias y `.gitignore`, hacer los commits de la guía y publicar la versión final `v1.0.0` |
| Evidencia del resultado | [`README.md`](README.md), commit «docs: update README with results and run instructions» ([`4e3b633`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/4e3b633)); rama `feature/analytical-report` fusionada con `develop` y `develop` con `main`; etiqueta [`v1.0.0`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/tree/v1.0.0) en GitHub |

```text
Actualiza el README con la descripción, la pregunta, un resumen de resultados con 2 figuras, la estructura del repositorio, las instrucciones para reproducir el análisis y el enlace a prompts.md. Revisa que requirements.txt tenga todas las dependencias y que .gitignore sea correcto. Haz los commits mínimos de la guía en feature/analytical-report, publícala, fusiónala con develop, luego develop con main, y crea la etiqueta v1.0.0. Los commits sin línea de coautor.
```

**Verificación y ajustes:**

- **README:** incluye todo lo que pide la guía (descripción, pregunta, resultados con dos figuras, estructura, instrucciones y enlace a la bitácora). Sus cifras se contrastaron con las salidas del notebook.
- **`requirements.txt`:** se comparó con `pip freeze` y coincide. Se agregaron matplotlib 3.11.2 y scipy 1.18.1, con sus dependencias. Se conservó el marcador `; sys_platform == "win32"` de `pywinpty`.
- **`.gitignore`:** con `git check-ignore` se comprobó que solo ignora los datos originales pesados; los procesados, las figuras y la bitácora sí se versionan.
- **Commits:** los 8 mensajes mínimos de la guía están en la rama `feature/analytical-report`, más los commits extra de la guía de sustentación y de la revisión final. Se revisó con `git log` que ningún commit tiene línea de coautor.
- **Publicación:** las fusiones se hicieron con `--no-ff`, como en las entregas anteriores, para que quede visible cada integración. Después de publicar se comprobó en GitHub que `develop`, `main` y la etiqueta `v1.0.0` apuntan al trabajo final.

---

## 10. Sustentación

*Usa la IA para estructurar la presentación de 8 a 10 minutos, escoger las visualizaciones clave o practicar con preguntas que podría hacerte el instructor.*

**Prompt 1:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Rol o persona, delimitadores, formato de salida |
| Objetivo del prompt | Estructurar la sustentación de 8 a 10 minutos y practicar con las preguntas que podría hacer el instructor |
| Evidencia del resultado | [`docs/presentation_guide.md`](docs/presentation_guide.md); commit «docs: add presentation guide» ([`b6946e2`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/b6946e2)) |

```text
<rol>Actúa como instructor del SENA que evalúa la sustentación de este proyecto.</rol>
<instruccion>Propón la estructura de una presentación de 8 a 10 minutos en 5 a 8 diapositivas, con las 2 o 3 visualizaciones clave, y escribe 8 preguntas que podrías hacerme sobre el código, las cifras y las decisiones, cada una con una respuesta corta basada en el proyecto.</instruccion>
<formato>Una tabla minuto a minuto y una lista numerada de preguntas con respuesta. Guárdalo en docs/presentation_guide.md.</formato>
```

**Verificación y ajustes:**

- **Estructura:** son 8 diapositivas con una duración total de 9:30 minutos, dentro del rango de 8 a 10. Incluye todo lo que pide la guía para la sustentación: problema, datos y preparación, 2 o 3 visualizaciones, respuesta, recomendaciones, limitaciones y un ejemplo de la bitácora.
- **Figuras:** las tres elegidas (6, 8 y 12) existen en `reports/figures/` y tienen esos números en el informe.
- **Respuestas a las 8 preguntas:** se contrastaron con el notebook y el informe. Las cifras citadas (asimetría de 3,69; 25,4 %; −13,1 % y −4,1 %; Spearman de 0,88; +34,6 % y +17,9 % de Ruby; varianzas de 2,35 y 1,95; p = 4,1 × 10⁻⁷⁵; 20,0 %; 4.446 atípicos; correlación de 0,92 a 0,94) aparecen en las salidas.
- **Código:** las respuestas que explican código (`transform` frente a `agg`, `ttest_ind` con `equal_var=False` y `alternative`) coinciden con las celdas del notebook.

---

## 11. Depuración y corrección de errores

*Registra aquí los prompts con los que resolviste errores de ejecución o resultados incorrectos. Incluye el mensaje de error y el código afectado dentro del prompt.*

**Prompt 1:**

| Campo | Registro |
|---|---|
| Herramienta y versión | Claude Code, modelo Claude Opus 5.5 (Anthropic), en Visual Studio Code |
| Técnica(s) de prompting | Cadena de pensamiento (paso a paso), formato de salida |
| Objetivo del prompt | Que cada error de ejecución o resultado incorrecto se mostrara con su mensaje y su código, se explicara su causa y se corrigiera |
| Evidencia del resultado | Los casos de la tabla de abajo, corregidos en los commits «feat: add data dictionary and load processed data» ([`27aa117`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/27aa117)) y «docs: add analytical report» ([`beae789`](https://github.com/Pafuna08/salarios-tecnologias-desarrolladores/commit/beae789)) |

```text
Cada vez que una celda falle o un resultado no cuadre durante este trabajo, muéstrame el mensaje de error y el código afectado, explica paso a paso la causa y corrígelo. Registra cada caso en el apartado 11.
```

**Verificación y ajustes:** Durante el trabajo aparecieron cuatro casos. Cada corrección se comprobó volviendo a ejecutar el código o el notebook completo.

| # | Error o resultado incorrecto | Código afectado | Causa (paso a paso) | Corrección |
|---|---|---|---|---|
| 1 | `ModuleNotFoundError: No module named 'matplotlib'` (y lo mismo con `scipy`) | `import matplotlib` al preparar el notebook | 1) El entorno `.venv` se creó para las actividades anteriores, que solo usaban pandas. 2) Matplotlib y SciPy nunca se instalaron. 3) El import falla antes de cualquier gráfico | `pip install matplotlib scipy` (3.11.2 y 1.18.1) y `requirements.txt` regenerado con `pip freeze`, conservando el marcador de `pywinpty` |
| 2 | `UnicodeEncodeError: 'charmap' codec can't encode character '→'` | `print(i, c.cell_type, repr(c.source[:110]))`, al listar las celdas de `data_preparation.ipynb` | 1) El notebook tiene el carácter "→". 2) La consola de Windows usa la codificación cp1252. 3) cp1252 no tiene "→", así que `print` falla | Ejecutar con `PYTHONIOENCODING=utf-8`, para que la salida use UTF-8 |
| 3 | El verificador de cifras marcó "202" como cifra sin respaldo en 22 lugares (de 33 cifras marcadas) | `re.finditer(r'[−-]?\d{1,3}(?:\.\d{3})*(?:,\d+)?', texto)` | 1) La expresión toma como máximo 3 dígitos antes del separador de miles. 2) En "2022" toma "202" y deja el "2". 3) "202" no está en ninguna salida y aparece como error falso | Expresión nueva `(?<![\w.,])[−-]?\d+(?:\.\d{3})*(?:,\d+)?`, que toma el número completo. El falso positivo desapareció y quedaron solo los casos reales |
| 4 | `AssertionError: no encontrado o repetido`, al aplicar cambios a la fuente del notebook | Reemplazo de `print(resumen_total, '\\n')` enviado por un heredoc | 1) El texto a buscar tenía `\\n` dentro de una cadena normal de Python. 2) Al pasar por la terminal llegó como un salto de línea real. 3) Ya no coincidía con el `\n` literal del archivo | Cadenas *raw* de Python (`r"""..."""`), que conservan la barra invertida. Los 9 cambios se aplicaron |

---

## 12. Resumen y reflexión sobre el uso de la IA

El prompt con el que se completó esta sección fue:

```text
Completa la sección 12 de prompts.md: la matriz de técnicas según los prompts registrados, los errores de la IA que se detectaron en las verificaciones, la reflexión final con lo que realmente pasó en el proyecto y la declaración con mi nombre y la fecha.
```

### 12.1 Técnicas usadas por apartado

Marca con una X las técnicas que aplicaste en cada apartado.

| Apartado | Zero-shot | Few-shot | Rol | Contexto | Formato | Delimitadores | Restricciones | Paso a paso | Encadenamiento | Iterativo | Autoverificación | Alternativas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. Planteamiento | | | X | X | X | X | X | | X | | X | |
| 2. Diccionario de datos | | | X | | X | X | X | | X | | | |
| 3. Carga y validación | | | | X | X | X | X | | | | | |
| 4. Análisis univariado | X | | X | X | X | X | X | | | | | |
| 5. Análisis bivariado | | | | | | | X | X | X | | | |
| 6. Visualización | | | | | X | X | X | | | | | X |
| 7. Hallazgos | | X | | | X | | X | | X | | X | |
| 8. Informe | | | X | | X | X | X | | | | X | |
| 9. Repositorio | X | | | | | | X | | | | | |
| 10. Sustentación | | | X | | X | X | | | | | | |
| 11. Depuración | | | | | X | | | X | | | | |

En total se aplicaron **11 técnicas distintas** del catálogo; la guía pide al menos 6.

### 12.2 Errores de la IA que detectaste

| Apartado | Qué respondió mal la IA | Cómo lo detectaste | Cómo lo corregiste |
|---|---|---|---|
| 1. Planteamiento | Propuso usar `salary_rel_group`, una columna que no existe en `data/processed/`; no indicó que los lenguajes están en otra tabla; y sugirió un gráfico de líneas para el nivel de experiencia, que es ordinal | Prompt de autoverificación: se leyeron las columnas reales de los archivos y se comparó con la Tabla 3 de la EV08 | Se calcula `salary_rel_group` con `transform`, se agregó el `merge` por `year` + `response_id` y se cambió a diagrama de caja |
| 4 y 5. Análisis | Escribió cifras calculadas de cabeza: "unos 21 %" (era **20,0 %**) y "una cuarta parte" (era **28,2 %**). Otras siete eran correctas pero no se veían en ninguna salida, y una expresión era imprecisa | Script que busca cada número del texto en las salidas del notebook, más una revisión manual de las cifras derivadas | Se agregaron salidas que muestran cada cifra y se corrigió el texto |
| 6. Visualización | El mapa de calor mostraba "-0", las etiquetas de Brasil y Colombia se tapaban, una nota cubría un bigote del boxplot y la edad decía "Under 18" | Revisión visual de cada PNG | Se ajustó el código de cada figura y se volvieron a exportar |
| 7. Hallazgos | Usó afirmaciones causales que una encuesta no puede sostener ("la decisión con más efecto en el salario", "aprender Go es una apuesta con respaldo en cualquier mercado") | Prompt de autoverificación | Se reescribieron como asociaciones |
| 8. Informe | Incluyó un "99,5 %" que no aparece en ninguna salida y numeró los apartados sin contar la portada | Verificación de cifras contra los dos notebooks y comparación con la estructura de la guía | Se usó el 0,5 % que sí aparece y se renumeró del 1 (portada) al 10 (referencias) |
| 6. Visualización | Guardó las figuras con `fig.savefig` aunque el prompt pedía `plt.savefig`, y en una figura dejó una nota que tapaba un bigote | Revisión final como evaluador (apartado 8, prompt 2) | Se cambió a `plt.savefig` y se movió la nota |
| 8. Informe | Dejó 9 de 20 referencias sin cita en el texto y las tablas sin número; le puso el año 2026 a un material sin fecha; citó "(Stack Overflow, 2022–2025)" en un formato que APA no usa | Revisión final: script que cruza cada referencia con las citas del texto | Se agregaron las citas, se numeraron las 6 tablas, se usó (s. f.) y se citaron los cuatro años por separado |
| 2, 5, 6, 7, 11 y sustentación | Escribió afirmaciones que no eran exactas: "menos de 2,4 puntos" (era como mucho 2,4), "33 lugares" (eran 22), "se comprobó en la documentación de SciPy" (se había revisado la función instalada), "se abrió cada PNG" (faltaban 4), "ocho cifras" (eran siete), "sobre todo en Estados Unidos" (la salida muestra regiones) y "la encuesta más grande" (sin fuente) | Revisión final: relectura de cada afirmación contra las salidas y la documentación | Se corrigió cada texto; la documentación se consultó de verdad y se revisaron las 4 figuras pendientes |

### 12.3 Reflexión final

1. **¿En qué apartados te ayudó más la IA y por qué?**
   Me ayudó más en el análisis bivariado, las figuras y el informe. Ahí había mucho código y texto que escribir, y la IA lo generó rápido y con un estilo uniforme: el salario relativo con `transform`, la prueba de Welch, trece figuras con la misma presentación y un informe con figuras numeradas al estilo APA. También fue muy útil para verificar: le pedí que revisara sus propias respuestas y escribió un script que contrasta cada cifra del texto con las salidas del notebook. Sin eso, habrían quedado cifras calculadas de cabeza que no coincidían con los datos.

2. **¿Qué técnica de prompting te dio mejores resultados? Da un ejemplo de cómo cambió la respuesta al aplicarla.**
   El contexto estructurado con delimitadores y restricciones. En la práctica del Momento 1, el prompt simple ("¿Cómo calculo la media de una columna en pandas?") devolvió un ejemplo con un archivo y una columna inventados (`datos.csv`, `columna`) que no servía para mi proyecto. El prompt con `<rol>`, `<contexto>`, `<restricciones>` y `<formato>` devolvió código que se ejecutó tal cual sobre `developers.parquet`: la media (91.522 USD), la mediana (72.958 USD) y la comparación por año. Ese código terminó en el notebook. La segunda técnica más útil fue la autoverificación: con ella se corrigieron una columna inexistente, dos cifras mal calculadas y varias afirmaciones causales.

3. **¿Qué decisiones del proyecto tomaste tú y no la IA?**
   - El tema y la pregunta analítica (EV02) y las fuentes de datos (EV03).
   - Usar Claude Code como asistente para todo el proyecto.
   - Exigir que se usaran los materiales de formación de Notion. Por eso se incluyeron la regla de 1,5 × IQR y la prueba de hipótesis como en el material de análisis estadístico.
   - Organizar el trabajo en un bloque de prompts, uno por apartado.
   - Aprobar la publicación en GitHub y la versión final `v1.0.0`.

   En la actividad anterior también decidí ampliar las conclusiones del notebook de preparación, porque me parecieron muy cortas.

4. **¿Qué aprendiste sobre la forma de pedirle cosas a un asistente de IA?**
   - **Un prompt con estructura cambia el resultado.** Le pedí al asistente que me propusiera los prompts aplicando las técnicas del material y los usé en orden. Un prompt con rol, contexto, delimitadores y formato produce algo que se puede usar sin reescribirlo.
   - **Hay que pedirle que se revise.** La IA no siempre acierta: inventó una columna, calculó cifras de cabeza y escribió conclusiones más fuertes de lo que permiten los datos.
   - **Hay que exigir evidencia y verificarla.** Pedir que cada número aparezca en una salida, ejecutar el código y comprobar las referencias en doi.org son pasos que no se pueden saltar, porque al final soy yo quien responde por lo que entrego.
   - **Revisar el resultado como evaluador también sirve.** Al pedirle a la IA que revisara todo el proyecto contra la guía, encontró problemas que se habían pasado por alto: referencias sin citar, tablas sin numerar, una figura con una nota mal ubicada y frases de esta misma bitácora que no eran exactas.

### 12.4 Conversaciones completas (opcional)

| Apartado | Enlace o archivo |
|---|---|
| 4. Práctica del Momento 1 (prompt simple frente a mejorado) | [`docs/ai_conversations/01_practice_mean.md`](docs/ai_conversations/01_practice_mean.md) |
| 1. Planteamiento (primera versión y revisión) | [`docs/ai_conversations/02_subquestions.md`](docs/ai_conversations/02_subquestions.md) |
| 7. Hallazgos (autoverificación) | [`docs/ai_conversations/03_findings_self_check.md`](docs/ai_conversations/03_findings_self_check.md) |
| 8. Revisión final como evaluador | [`docs/ai_conversations/04_final_review.md`](docs/ai_conversations/04_final_review.md) |

### 12.5 Declaración de uso responsable

Declaro que los prompts registrados en esta bitácora son los que usé realmente. Verifiqué el código, las cifras y las referencias generadas con IA, y puedo explicar cada parte del proyecto durante la sustentación.

**Nombre del aprendiz:** Pablo Enrique Fuenmayor Osuna **Fecha:** 29 de noviembre de 2026

> En la lista de referencias del informe, cita el asistente de IA en formato APA 7.ª. Por ejemplo:
> OpenAI. (2025). *ChatGPT* (versión del 15 de octubre) [Modelo de lenguaje de gran tamaño]. https://chat.openai.com
>
> Cita usada en este proyecto: Anthropic. (2026). *Claude Code* (modelo Claude Opus 5.5) [Modelo de lenguaje de gran tamaño]. https://claude.com/claude-code
