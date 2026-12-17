# Campo de flujo v1.0.0 · Informe para revisión

## Medición en Magi

Se generó una rejilla de 34 × 42 celdas con 1 286 celdas libres y cuatro vecinos posibles por celda. Se eligieron 300 inicios distintos con la semilla 174. En ambos métodos se utilizó la meta (30, 3), con el origen en la esquina superior izquierda. Cada paso horizontal o vertical tiene costo unitario.

Se utilizó Python 3.14.4 con la cola de prioridad de heapq y el reloj perf_counter_ns. Después de dos calentamientos por método se alternó el orden de ejecución en 17 pares de mediciones. La Tabla 1 muestra las medianas y el número de nodos expandidos, contando la extracción de la meta en A* y descartando entradas repetidas en Dijkstra.

Tabla 1. Costo de planificación del grupo en la rejilla fija.

| Método | Mediana (ms) | Expansiones | Replanificaciones/s derivadas |
|---|---:|---:|---:|
| A* individual | 78,159959 | 45 820 | 12,79 |
| Campo de flujo | 1,918241 | 1 286 | 521,31 |

En la Tabla 1 se cuentan las expansiones repetidas entre búsquedas de A*. Se utilizó la distancia de Manhattan y se reconstruyó cada ruta. Para el campo se incluyó la elección de las flechas. Al dividir las medianas se obtuvo un factor de 40,75. Se dividieron 1 000 ms por cada mediana para estimar cuántas veces por segundo se podría recalcular el plan del grupo.

Se excluyeron la construcción del grafo, el seguimiento de las flechas y el render. Las tasas corresponden al supuesto de una replanificación por fotograma. No se midió la frecuencia de imagen de un juego. Las cifras corresponden a la meta inicial y dependen de la implementación y los obstáculos.

## Decisiones y validación

Se escogió la búsqueda de mayor exploración, desde (18, 41), con 412 expansiones y 62 pasos. El campo y A* pueden elegir rutas distintas de igual costo. Para el contraste se repitieron los mismos inicios y se desplazó la meta a (4, 5) después de seis pasos. Se recalcularon las rutas desde las posiciones alcanzadas por cada método.

La pausa de 0,8 s y el contador ilustran el recálculo. Se ajustaron las velocidades para escalonar las llegadas. Los agentes pueden compartir celda. Se conservaron los obstáculos y la escala en ambos planos.

Se ejecutó `pytest -q` con cuatro pruebas aprobadas. Se comprobaron optimalidad, descenso de las distancias, pasos permitidos, continuidad al cambiar la meta, semilla y consistencia de las mediciones.

FFprobe registró vídeo H.264 de 1 080 × 1 920 píxeles, 30 fotogramas/s y 1 350 fotogramas. Tanto el vídeo como el audio AAC estéreo de 48 kHz duran 45,000 s. Se codificó el WAV ambiente completo sin filtros de audio. Con volumedetect se obtuvieron −15,8 dB de media y −1,0 dB de máximo.

Se inspeccionaron los fotogramas de 1, 6, 15, 22, 30, 39 y 44 s. Se ajustó el corte de la portada y se separó la identificación de la tasa de A* del título del plano de llegada. En la segunda revisión se verificaron la lectura sin solapes, el logotipo, las flechas y la tarjeta final sin cabecera.

MD5 del MP4 verificado en disco — `12dd71f1de6e5c98cabeba60a15600ff`.

## Archivos y pendientes

En `src/` se encuentran el modelo, la medición y el render. Las muestras se guardaron en `datos/mediciones.json`. Las pruebas están en `tests/` y la extracción se reproduce con `bash verificar.sh`. En `README.md` se indican las dependencias y en `TEXTOS.md` se incluyen las propuestas de publicación.

Se conservaron en disco `video/campo-flujo-9x16-v100.mp4`, `video/campo-flujo-portada.png` y las capturas en `video/frames/`. La portada corresponde al fotograma 900, a los 30 s. Quedan pendientes la revisión de Francisco y la gestión de los remotos por el coordinador. No se publicó ni se programó contenido.
