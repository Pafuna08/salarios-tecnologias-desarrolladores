# Práctica del Momento 1: prompt simple frente a prompt mejorado

Asistente: Claude Code (Claude Opus 5.5). Los dos prompts están registrados en el apartado 4 de [`prompts.md`](../../prompts.md).

## Prompt A (zero-shot)

```text
¿Cómo calculo la media de una columna en pandas?
```

**Respuesta de la IA (resumen):**

```python
import pandas as pd

df = pd.read_csv('datos.csv')
media = df['columna'].mean()
print(media)
```

`mean()` ignora los valores nulos por defecto. Para la media de varias columnas numéricas se usa `df.mean(numeric_only=True)`.

## Prompt B (rol, contexto, delimitadores, restricciones y formato)

El texto completo está en `prompts.md`. Pide la media y la mediana de `salary_usd`, en total y por año, solo con pandas, sin bucles `for` y redondeado a 0 decimales.

**Respuesta de la IA:**

```python
import pandas as pd

# Cargar el dataset procesado (ruta relativa a la raíz del proyecto)
developers = pd.read_parquet('data/processed/developers.parquet')

# Media y mediana del salario anual en todo el dataset
resumen_total = developers['salary_usd'].agg(['mean', 'median']).round(0)
print(resumen_total, '\n')

# Media y mediana por año, y cuánto se aleja la media de la mediana
resumen_anual = developers.groupby('year')['salary_usd'].agg(['mean', 'median']).round(0)
resumen_anual['media_menos_mediana'] = resumen_anual['mean'] - resumen_anual['median']
print(resumen_anual)
```

En un salario, unos pocos valores muy altos suben la media. La mediana es el valor del medio: no se mueve con esos extremos y describe mejor al desarrollador típico. Si la media queda muy por encima de la mediana, la distribución está sesgada a la derecha.

**Resultado al ejecutarlo con los datos reales:**

| | media | mediana | media − mediana |
|---|---:|---:|---:|
| Total | 91.522 | 72.958 | 18.564 |
| 2022 | 96.840 | 67.128 | 29.712 |
| 2023 | 90.948 | 75.000 | 15.948 |
| 2024 | 82.295 | 69.814 | 12.481 |
| 2025 | 93.217 | 80.343 | 12.874 |

## Comparación

| Aspecto | Prompt A | Prompt B |
|---|---|---|
| Archivo y columna | Inventados (`datos.csv`, `columna`) | Los del proyecto (`developers.parquet`, `salary_usd`) |
| ¿Se puede ejecutar tal cual? | No | Sí, y se ejecutó |
| Alcance | Solo la media | Media y mediana, en total y por año |
| Interpretación | Ninguna | Explica por qué mirar la mediana en un salario |

El código del prompt B se usó en la sección 4.1 de `notebooks/analytical_report.ipynb`.
