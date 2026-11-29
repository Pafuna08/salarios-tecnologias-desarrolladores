# Tecnologías y salarios de desarrolladores de software

Proyecto individual de ciencia de datos con Python y pandas.

**Aprendiz:** Pablo Enrique Fuenmayor Osuna · Ficha 3223873 · Tecnología en Análisis y Desarrollo de Software · Servicio Nacional de Aprendizaje (SENA)

**Versión final:** `v1.0.0` · GA1-220501094-01-AA1-EV09 – Proyecto final: informe analítico de la idea de proyecto de ciencia de datos con apoyo de inteligencia artificial.

## Descripción

El proyecto estudia qué tecnologías se asocian con mejores salarios en el desarrollo de software, para orientar a quienes estudian o trabajan en el sector sobre qué habilidades aprender. Usa las encuestas anuales de Stack Overflow de 2022 a 2025 (104.096 desarrolladores profesionales de tiempo completo con salario) y el PIB per cápita de cada país como contexto económico.

El trabajo se hizo en tres etapas, cada una con su cuaderno:

1. **Diagnóstico de calidad** de los datos originales: [`data_quality.ipynb`](notebooks/data_quality.ipynb) e informe [`data_quality.md`](reports/data_quality.md).
2. **Preparación**: limpieza, filtrado, indicadores y combinación de datasets en [`data_preparation.ipynb`](notebooks/data_preparation.ipynb). El resultado queda en `data/processed/`.
3. **Análisis e informe final** (EV09): análisis univariado y bivariado, figuras, prueba de hipótesis y hallazgos en [`analytical_report.ipynb`](notebooks/analytical_report.ipynb). Todo se resume en el **[informe analítico](reports/analytical_report.md)** ([PDF](reports/analytical_report.pdf)).

El uso de inteligencia artificial en cada apartado está registrado en la **[bitácora de prompts](prompts.md)**.

## Pregunta analítica

> ¿Qué lenguajes de programación y frameworks se asocian con un salario anual mayor entre desarrolladores profesionales de tiempo completo, y cuánto cambia esa diferencia según los años de experiencia y la región, entre 2022 y 2025?

**Tipo de análisis:** descriptivo (principal) y diagnóstico (complemento).

**Subpreguntas:**

1. ¿Qué lenguajes y frameworks se asocian con un salario mayor o menor que la mediana de su región?
2. ¿Cómo cambian el salario y la prima de cada lenguaje según la experiencia?
3. ¿Cómo cambian según la región?
4. ¿Cómo evolucionaron entre 2022 y 2025?

## Resultados principales

La **prima salarial** de una tecnología compara el salario de quienes la usan con la mediana de su mismo año y región. Así no se confunde la tecnología con el país.

![Prima salarial por lenguaje](reports/figures/language_salary_premium.png)

- **Lenguajes con mayor prima:** Scala (+28,6 %), Erlang (+28,3 %), Elixir (+25,0 %), Ruby (+17,9 %), Go (+16,9 %) y Rust (+12,2 %), todos de *backend* y sistemas distribuidos.
- **Frameworks:** destacan Phoenix (+26,9 %) y Ruby on Rails (+16,5 %).
- **Por debajo de la mediana:** PHP (−16,7 %) y sus frameworks Laravel (−23,3 %) y Symfony (−13,4 %).
- **Go es la prima más consistente:** es positiva en las seis regiones y en todos los niveles de experiencia. La prueba t de Welch confirma la diferencia (p = 4,1 × 10⁻⁷⁵; mediana 20,0 % mayor).

![Prima salarial por región](reports/figures/language_premium_by_region_heatmap.png)

- **Las primas cambian mucho por región:** son mayores en Asia y África (Go +42,9 % y +26,9 %) que en Europa y Oceanía, donde ningún lenguaje supera +12,6 %.
- **La tecnología pesa menos que la experiencia y la región.** El salario mediano se multiplica por 3,1 entre 0–2 y más de 20 años de experiencia, y América del Norte (135.000 USD) paga 6,6 veces lo que África (20.447 USD).
- **Recomendaciones:**
  - buscar experiencia profesional temprana;
  - complementar la base (JavaScript, SQL, Python, TypeScript) con Go o Rust;
  - sumar otro ecosistema a PHP;
  - comparar salarios con la mediana y dentro de la región.

Estos resultados son asociaciones, no causas. La muestra es voluntaria y se concentra en Europa y América del Norte (76,8 %). Las limitaciones completas están en la sección 9 del [informe](reports/analytical_report.md).

## Datos

| # | Archivo (`data/raw/`) | Fuente | Contenido |
|---|---|---|---|
| 1–4 | `so_survey_2022.csv` … `so_survey_2025.csv` | [Stack Overflow Developer Survey](https://survey.stackoverflow.co/) 2022–2025 | De 49.191 a 89.184 respuestas por año, con salario, tecnologías, experiencia y país |
| 5 | `gdp_per_capita_owid.csv` | [Our World in Data – PIB per cápita PPA](https://ourworldindata.org/grapher/gdp-per-capita-worldbank) | PIB por país y año en USD constantes de 2021 (fuente principal) |
| 6 | `gdp_per_capita_ppp_wb.csv` | [Banco Mundial – NY.GDP.PCAP.PP.CD](https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.CD) | PIB por país y año en USD corrientes (contraste) |

**Los datos originales no están en el repositorio.** Cada encuesta pesa más de 100 MB, el límite de GitHub. El script [`scripts/download_data.py`](scripts/download_data.py) los descarga de las fuentes oficiales; las encuestas tienen licencia [ODbL](https://opendatacommons.org/licenses/odbl/1-0/). Los datos procesados sí están en `data/processed/` (unos 6 MB):

| Archivo | Una fila por | Uso |
|---|---|---|
| `developers.parquet` | desarrollador (104.096) | Dataset principal; su diccionario de datos está en la sección 4.2 del informe |
| `developer_languages.parquet` / `developer_frameworks.parquet` | desarrollador y tecnología | Agrupar el salario por tecnología |
| `gdp_per_capita.csv` | país y año | PIB per cápita de las dos fuentes |
| `technology_salary.csv` | tecnología | Primas salariales por lenguaje y framework |
| `salary_by_year_region_experience.csv` | año, región y nivel de experiencia | Salario mediano por grupo |
| `salary_trim_sensitivity.csv` | año o lenguaje | Resultados con y sin el recorte de atípicos |

## Estructura del repositorio

```text
salarios-tecnologias-desarrolladores/
├── README.md
├── prompts.md                        bitácora de prompts (EV09)
├── .gitignore
├── requirements.txt
├── data/
│   ├── raw/                          datos originales (no se versionan; ver download_data.py)
│   └── processed/                    datos limpios y estructurados
├── docs/
│   ├── ai_conversations/             respuestas de la IA citadas en la bitácora
│   └── presentation_guide.md         guía de la sustentación
├── notebooks/
│   ├── 00_environment.ipynb          comprobación del entorno
│   ├── data_quality.ipynb            diagnóstico de calidad
│   ├── data_preparation.ipynb        limpieza, indicadores y estructuración
│   └── analytical_report.ipynb       análisis univariado y bivariado, figuras y hallazgos (EV09)
├── reports/
│   ├── data_quality.md               informe del diagnóstico
│   ├── data_quality_structure.csv
│   ├── data_quality_findings.csv
│   ├── analytical_report.md          informe analítico (EV09)
│   ├── analytical_report.pdf
│   └── figures/                      13 figuras del informe
└── scripts/
    ├── download_data.py              descarga de los datos originales
    └── export_report_pdf.py          exportación del informe a PDF
```

## Cómo reproducir el análisis

Requisitos: **Python 3.12 o superior**, **Git** y unos 600 MB libres en disco. Para exportar el PDF se necesita Microsoft Edge o Google Chrome.

1. Clonar el repositorio:

   ```bash
   git clone https://github.com/Pafuna08/salarios-tecnologias-desarrolladores.git
   cd salarios-tecnologias-desarrolladores
   ```

2. Crear y activar el entorno virtual e instalar las dependencias (pandas, PyArrow, Matplotlib, SciPy y JupyterLab):

   ```bash
   python -m venv .venv
   source .venv/bin/activate          # Windows PowerShell: .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

   Si PowerShell bloquea la activación, ejecutar una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. La única dependencia exclusiva de Windows, `pywinpty`, tiene el marcador `; sys_platform == "win32"`.

3. Descargar los datos originales (unos 570 MB):

   ```bash
   python scripts/download_data.py
   ```

4. Ejecutar los cuadernos en orden, desde JupyterLab (*Kernel → Restart Kernel and Run All Cells*) o desde la terminal:

   ```bash
   cd notebooks
   jupyter nbconvert --to notebook --execute --inplace data_quality.ipynb
   jupyter nbconvert --to notebook --execute --inplace data_preparation.ipynb
   jupyter nbconvert --to notebook --execute --inplace analytical_report.ipynb
   cd ..
   ```

   `data_preparation.ipynb` regenera `data/processed/`. `analytical_report.ipynb` solo necesita `data/processed/`, así que se puede ejecutar sin descargar los datos originales. Tarda menos de un minuto y regenera las 13 figuras de `reports/figures/`.

5. Exportar el informe a PDF:

   ```bash
   python scripts/export_report_pdf.py
   ```

## Uso de inteligencia artificial

Cada apartado del proyecto final se apoyó en **Claude Code** (modelo Claude Opus 5.5, Anthropic). La [bitácora de prompts](prompts.md) registra los prompts usados, las técnicas aplicadas (rol, contexto estructurado, delimitadores, restricciones, formato de salida, *few-shot*, paso a paso, encadenamiento, generación de alternativas y autoverificación), la evidencia y cómo se verificó cada resultado. Los errores de la IA que se detectaron y corrigieron están en la sección 12.2 de la bitácora.

## Historial de versiones

`main` guarda las versiones estables, `develop` integra el trabajo y cada fase se desarrolla en su propia rama.

| Versión | Contenido |
|---|---|
| `v0.1`–`v0.4` | Estructura, entorno virtual, pandas, JupyterLab y cuaderno de comprobación |
| `v0.5` | Diagnóstico de calidad: script de descarga, cuaderno, informe y README |
| `feature/project-data-preparation` | Preparación de los datos: limpieza, indicadores y datasets procesados |
| `v1.0.0` | Proyecto final (EV09): análisis, figuras, informe analítico, bitácora de prompts y guía de sustentación |

## Herramientas

Python 3.14 · pandas 3.1 · NumPy 2.5 · Matplotlib 3.11 · SciPy 1.18 · PyArrow 26 · JupyterLab 4.6 · Git y GitHub · Claude Code
