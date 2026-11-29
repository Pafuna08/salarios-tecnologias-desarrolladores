# Revisión final como evaluador

Asistente: Claude Code (Claude Opus 5.5). Corresponde al prompt 2 del apartado 8 de [`prompts.md`](../../prompts.md):

```text
quiero que asumas el rol de un experto analista y evaluador y compruebes que la guia se cumple  totalmente con todo lo exigido
```

## Método

Se revisó el repositorio publicado contra cada requisito de la guía EV09, de tres formas:

1. **Un script de auditoría** comprobó lo que se puede medir:
   - los archivos y carpetas de la estructura;
   - los ocho mensajes de commit y las fusiones;
   - que la etiqueta `v1.0.0` apunte a `main`;
   - la ejecución del notebook (orden de las celdas y errores);
   - los métodos de pandas usados;
   - el número y los tipos de figuras;
   - los campos y técnicas de la bitácora;
   - los apartados, figuras, tablas y citas del informe.
2. **Una relectura de cada afirmación** de la bitácora, el informe y la guía de sustentación, contra las salidas de los notebooks y la documentación oficial.
3. **Una revisión visual** de las 4 figuras que todavía no se habían abierto.

## Lista de verificación

**Estados:** **Cumple** = cumplía antes de la revisión; **Corregido** = tenía un problema que se arregló en esta revisión.

| Requisito de la guía | Estado | Evidencia |
|---|---|---|
| IA en los 11 apartados, de 1 a 3 prompts por apartado, con todos los campos | Cumple | Script: todos los apartados tienen entre 1 y 3 prompts y ningún campo vacío |
| Prompts completos y literales | Cumple (faltaba uno) | Los 16 prompts coinciden con los enviados. El prompt de la sección 12 no estaba registrado y se agregó |
| Al menos 6 técnicas distintas | Cumple | 11 técnicas del catálogo |
| Verificar que las funciones existen en la documentación oficial | Corregido | Antes solo se había revisado la función instalada. Ahora se consultaron las páginas oficiales de `ttest_ind` (`equal_var`, `alternative='greater'`), `transform`, `value_counts(normalize=True)`, `pivot_table`, `plt.savefig` y `boxplot(tick_labels=...)` |
| Momento 1: práctica *zero-shot* frente a prompt mejorado y ficha | Cumple | `docs/ai_conversations/01_practice_mean.md`, sección 4.1 del notebook y ficha de `prompts.md` |
| Momento 2: subpreguntas, diccionario con las 5 columnas pedidas y acciones del diagnóstico | Cumple | Secciones 2.1 a 2.3 del notebook |
| Momento 3: rama, notebook con encabezado por momento, rutas relativas y validación con `shape`, `dtypes` e `info()` | Corregido | Faltaban encabezados para los momentos 1 y 7 a 9; se agregaron |
| Momento 4: tendencia central, dispersión, frecuencias, gráfica e interpretación | Cumple | Sección 4 del notebook |
| Momento 5: `groupby`, `agg`, `pivot_table`, correlación y dispersión, boxplot, líneas, atípicos e hipótesis | Cumple | Sección 5 del notebook |
| Mínimo 5 figuras de 3 tipos, con título, ejes, unidad, leyenda e interpretación | Cumple | 13 figuras de 6 tipos |
| Guardar con `plt.savefig()` en `reports/figures/` con nombres en inglés | Corregido | Se usaba `fig.savefig`; ahora es `plt.savefig`. Las figuras salen idénticas |
| Momento 6: responder cada subpregunta; la pregunta principal en un párrafo; 3 a 5 hallazgos; al menos 3 recomendaciones | Corregido | La respuesta tenía viñetas; ahora es un solo párrafo con cifras |
| Momento 6: limitaciones (cobertura, período, calidad, sesgos, variables faltantes) | Corregido | El período y las variables faltantes no estaban explícitos; ahora cada tipo tiene su punto |
| Momento 7: informe con los 10 apartados, en APA 7.ª, y en PDF | Corregido | 9 de 20 referencias no se citaban en el texto, las tablas no tenían número ni título, Navia tenía un año que la fuente no indica y la cita de Stack Overflow no usaba el formato APA. Ahora las 23 referencias se citan, las 6 tablas están numeradas y el PDF tiene sangría francesa |
| Resumen ejecutivo de máximo media página | Cumple | 261 palabras, menos de media página en el PDF |
| Cada cifra del informe visible en una salida del notebook | Cumple | Script: solo quedan la ficha y el código de la evidencia, que no son resultados |
| Momento 8: sección 12, estructura en inglés, commits mínimos, `develop`, `main` y `v1.0.0` | Cumple | Script de auditoría |
| README con resultados y figuras, estructura, instrucciones y enlace a la bitácora | Cumple | `README.md` |
| El notebook se ejecuta de principio a fin y `requirements.txt` está completo | Cumple | Ejecución en un clon nuevo sin errores; `requirements.txt` igual a `pip freeze` |
| Momento 9: estructura de la sustentación y ejemplo de la bitácora | Cumple | `docs/presentation_guide.md` |

## Afirmaciones que no eran exactas y se corrigieron

| Dónde | Decía | Lo cierto |
|---|---|---|
| Bitácora (apartado 2), informe y guía de sustentación | Las primas cambian "menos de 2,4 puntos" con o sin recorte | El cambio máximo es exactamente 2,4 puntos (Erlang): "como mucho 2,4 puntos" |
| Bitácora (apartado 5) | "Se comprobó en la documentación de SciPy" | Se había revisado la firma de la función instalada; la documentación se consultó en esta revisión |
| Bitácora (apartado 6) | "Se abrió cada PNG" | Se habían revisado 9 de las 13 figuras; las otras 4 se revisaron ahora y una tenía un defecto |
| Bitácora (apartado 11) | El verificador marcó "202" "en 33 lugares" | Fueron 22 lugares, de 33 cifras marcadas en total |
| Bitácora (sección 12.2) | Un "error de la IA" con Matplotlib | No fue un error de la IA: Matplotlib no estaba instalado y se detectó antes de escribir el notebook. Se dejó solo en el apartado 11 |
| Bitácora (apartado 7) | "Ocho cifras eran correctas pero no se veían" | Eran siete, más una expresión imprecisa ("casi duplica") |
| Notebook (sección 5.5) | Atípicos "sobre todo en Estados Unidos" | La salida muestra regiones, no países: "la mayoría en América del Norte (3.173 de 4.446)" |
| Informe (sección 4.1) | "La encuesta pública de desarrolladores más grande" | Afirmación sin fuente; se reemplazó por el tamaño real: entre 49.191 y 89.184 respuestas por año |

## Figura corregida

La nota del boxplot por experiencia (`salary_by_experience_boxplot.png`) tapaba el bigote del nivel 21+. Además, remitía a la "sección 5.5", que en el informe se llama 6.6. Se movió arriba a la izquierda y se quitó la referencia.

## Lo que no depende del repositorio

La guía advierte que, en la sustentación, lo que el aprendiz no pueda explicar no se tendrá en cuenta como logrado. Las 8 preguntas de práctica de `docs/presentation_guide.md` cubren el código y las cifras con más probabilidad de salir.
