# Apartado 1: subpreguntas, primera versión y revisión

Asistente: Claude Code (Claude Opus 5.5). Los prompts están registrados en el apartado 1 de [`prompts.md`](../../prompts.md).

## Respuesta al prompt 1 (primera versión)

**Revisión de la pregunta.** Es clara y medible: delimita la población (profesionales de tiempo completo), el periodo (2022–2025) y una variable cuantitativa (salario anual en USD). Conviene precisar tres términos:

- **"Se asocian":** diferencias descriptivas, no causas.
- **"Región":** la región continental de Our World in Data.
- **"Experiencia":** `work_exp`.

| # | Subpregunta | Columnas | Operación de pandas | Gráfico |
|---|---|---|---|---|
| SP1 | ¿Qué lenguajes y frameworks se asocian con un salario mayor o menor que la mediana de su región? | `language`, `framework`, `salary_rel_region` | `groupby('language')['salary_rel_region'].median()` | Barras horizontales ordenadas |
| SP2 | ¿Cómo cambian el salario y la prima de cada lenguaje según la experiencia? | `work_exp`, `exp_level`, `salary_usd`, `language`, `salary_rel_group` | `groupby('exp_level')`, `corr()`, `pivot_table` lenguaje × nivel | Líneas de la prima por nivel de experiencia y dispersión experiencia–salario |
| SP3 | ¿Cómo cambian el salario y la prima de cada lenguaje según la región? | `region`, `salary_usd`, `salary_gdp_ratio`, `language` | `groupby('region').agg()`, `pivot_table` lenguaje × región | Diagrama de caja por región y mapa de calor |
| SP4 | ¿Cómo evolucionaron entre 2022 y 2025 el salario mediano y la prima de los lenguajes más usados? | `year`, `salary_usd`, `salary_rel_year`, `language` | `pivot_table(index='year', columns='region')` | Gráfico de líneas |

## Respuesta al prompt 2 (revisión)

Se listaron las columnas reales de los tres archivos con `pd.read_parquet(...).columns`:

```text
developers            ['year', 'response_id', 'country', 'iso3', 'region', 'age', 'work_exp', 'work_exp_source',
                       'exp_level', 'salary_usd', 'salary_rel_year', 'salary_rel_region', 'gdp_pc_ppp', 'gdp_year',
                       'salary_gdp_ratio', 'languages', 'frameworks']
developer_languages   ['year', 'response_id', 'language']
developer_frameworks  ['year', 'response_id', 'framework']
SP2 → salary_rel_group: NO EXISTE
```

**Errores encontrados en la primera versión y cambios:**

1. **`salary_rel_group` no existe en `data/processed/`.** Solo se calculó dentro de `data_preparation.ipynb` y no se exportó. *Cambio:* se calcula en el notebook con `groupby().transform('median')`.
2. **`language` y `framework` están en las tablas puente, no en `developers`.** La operación de la SP1 no puede hacer el `groupby` directo. *Cambio:* la operación empieza con un `merge` por `year` + `response_id`.
3. **La SP2 usaba un gráfico de líneas para el nivel de experiencia.** La Tabla 3 de la EV08 reserva las líneas para variables en el tiempo; el nivel de experiencia es ordinal. *Cambio:* diagrama de caja del salario por nivel (cuantitativa por grupos). La prima por nivel se muestra en tabla.
4. **La SP3 no tenía una relación entre dos variables cuantitativas.** *Cambio:* se agregó la dispersión del salario mediano frente al PIB per cápita por país, con su correlación.

La versión final está en la sección 2.1 de `notebooks/analytical_report.ipynb`.
