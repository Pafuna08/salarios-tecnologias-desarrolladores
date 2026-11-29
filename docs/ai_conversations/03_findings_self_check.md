# Apartado 7: autoverificación de los hallazgos

Asistente: Claude Code (Claude Opus 5.5). Corresponde al prompt 2 del apartado 7 de [`prompts.md`](../../prompts.md).

## Método

1. Un script (`verificar_cifras.py`) extrajo cada número de las celdas Markdown del notebook y lo buscó, con el mismo redondeo, en las salidas de las celdas de código.
2. Como el script puede encontrar coincidencias por casualidad, también se revisaron a mano las cifras derivadas: cocientes, diferencias y porcentajes calculados a partir de otras cifras.
3. Se releyó cada afirmación para separar lo que los datos muestran (asociaciones) de lo que no pueden mostrar (causas), porque la encuesta es de corte transversal.

## Cifras que no aparecían en ninguna salida

| Cifra en el texto | Problema | Corrección |
|---|---|---|
| "unos 21 % mayor" (mediana de Go) | Calculada de cabeza con valores redondeados (1,17 / 0,97) | Se agregó la salida: **20,0 %**. Se corrigió el texto |
| "alrededor de una cuarta parte" gana menos que el PIB per cápita | Deducida de Q1 = 0,94 | Se agregó la salida: **28,2 %**. Se corrigió el texto |
| "25 %" (media sobre la mediana) | No había salida | Se agregó: **25,4 %** |
| "multiplicador de 3,1" | No había salida | Se agregó: **3,12** |
| "6,6 veces" (América del Norte / África) | No había salida | Se agregó: **6,6** |
| "casi duplica" (media / mediana de Asia) | Impreciso y sin salida | Se agregó **1,81** y se cambió el texto |
| "76,8 %" (Europa + América del Norte) | No había salida | Se agregó la columna de porcentaje acumulado |
| "−13 %" y "−4 %" (efecto de los atípicos) | No había salida | Se agregó la columna de cambio: **−13,1 %** y **−4,1 %** |
| "1.621 USD" (cambio máximo de la mediana) | No había salida | Se agregó la diferencia por año a la tabla de sensibilidad |
| Nulos (534, 1.244, 22.096 y 21,2 %) | `info()` muestra los no nulos, no los nulos | Se agregó una tabla de nulos por columna |

## Afirmaciones que los datos no sostienen

| Texto original | Problema | Texto corregido |
|---|---|---|
| "aprender Go es una apuesta con respaldo en cualquier mercado" (venía del ejemplo del prompt) | Recomienda una causa a partir de una asociación | "Go es la tecnología con la prima más consistente entre regiones y niveles de experiencia. Es una asociación: la prima puede reflejar también el tipo de empresa o de cargo." |
| "acumular experiencia profesional temprano es la decisión con más efecto en el salario" | "Efecto" implica causa | "la experiencia se asocia con diferencias de salario mucho mayores que cualquier elección de tecnología" |
| "elegir bien la tecnología tiene más efecto en el salario que en Europa" | "Efecto" implica causa; además incluía América del Sur, donde la diferencia es menor | "en Asia y África, la tecnología se asocia con diferencias de salario mucho mayores que en Europa u Oceanía" |
| "El mayor aumento de salario ocurre entre los 3 y los 10 años" | La encuesta compara personas distintas, no sigue a las mismas personas en el tiempo | "La mayor diferencia de salario entre niveles está entre 3–5 y 6–10 años de experiencia" |

Después de los cambios, el script solo marca cuatro números que no son resultados: los 3.000 y 300.000 USD que explican la escala del eje, el umbral de 12.000 personas y la etiqueta del percentil 99.
