# TAREA — campo-flujo v1.0.0 (vídeo Reox Lab)

Lee SPEC.md en esta carpeta y construye el proyecto completo en
/home/rixuko/campo-flujo (Magi). Escribe entregables en disco de forma
incremental: primero modelo+mediciones+tests, luego render, luego
textos e informe. No esperes al final para escribir.

## Concepto y simulación

¿Por qué los juegos de estrategia no corren A* para cada unidad?
300 agentes buscan la misma meta en una rejilla con obstáculos
(paredes con huecos, tipo laberinto urbano; sin forzar datos de
Morelia). Comparación honesta, misma rejilla, mismos 300 inicios,
misma meta:

- A* individual: 300 búsquedas, una por agente.
- Campo de flujo: UNA Dijkstra desde la meta; cada celda guarda su
  distancia y una flecha hacia el vecino de menor distancia; los 300
  agentes solo siguen flechas.

Meta móvil en el contraste: al mover la meta, A* recalcula 300 rutas;
el campo recalcula 1 onda.

## Mediciones (obligatorio, cifras reales de esta máquina)

Benchmark en Python puro (heapq), semilla fija, mediana de al menos
15 repeticiones tras calentamiento, guardado en datos/mediciones.json:

- tiempo A* x300 (ms, mediana) y nodos expandidos totales
- tiempo 1 campo de flujo / Dijkstra (ms, mediana) y nodos expandidos
- razón de tiempos (veces más rápido)
- replanificaciones por segundo si la meta se mueve cada fotograma:
  1000/ms de cada enfoque, etiquetado como derivado de la medición,
  nunca como FPS medidos de un juego
- tamaño de rejilla, celdas libres, agentes = 300

Nada copiado del reel de referencia: ni «4 FPS» ni «60 FPS» si no
salen de la medición. En pantalla, una cifra por plano, con coma
decimal española y unidades SI (ms, s).

## Vídeo (esqueleto maestro, 45,0 s exactos)

- 1080x1920, 30 fps, 1350 fotogramas, H.264 + AAC.
- Audio: /home/rixuko/musica-reoxlab/reoxlab-tema-ambiente-45s-norm.wav
  (variante ambiente: hash MD5 del slug campo-flujo módulo 3 = 1,
  orden épica/ambiente/pulso), sin modificar, 45,0 s.
- Marca: fondo carbón #131315, vino #80001E, dorado #CCA757,
  Montserrat (fuente en ~/.fonts). Logo assets/logo-v2.png en
  cabecera desde el fotograma 0 junto a «REOX LAB». Pastilla
  «Simulado con Python» bajo la cabecera. Español, SI.
- Simulación llenando el 9:16: panel grande, agentes en movimiento
  desde t=0, flechas del campo visibles cuando toque, obstáculos y
  meta claros. Sin aire vacío.
- Sin leyenda de crédito a ningún creador, sin URL del reel.

Guion por tiempos:

1. 0-3 s Gancho con promesa: 300 agentes ya fluyendo hacia la meta
   siguiendo flechas. Pregunta grande: «¿300 rutas o una sola onda?»
   Promesa: «al final, el costo exacto en ms». Cero código.
2. 3-10 s Referencia: un solo agente con A*: se ve la exploración
   (celdas visitadas) y la ruta final. Una cifra: nodos explorados
   por ese A* (medido) o el costo de una ruta.
3. 10-20 s Cambio: los 300 agentes con A* individual; la meta se
   mueve y todo recalcula (pausa/tirón visible, contador de rutas
   recalculadas). Cifra: tiempo A* x300 en ms (medido).
4. 20-24 s Núcleo técnico: sobre la simulación, fragmento fijo de
   1-6 líneas reales del código (la Dijkstra desde la meta y la
   flecha al vecino menor), letra grande, panel semitransparente.
5. 24-36 s Bucle abierto y contraste: al entrar, frase breve
   «y eso no es lo peor: mueve la meta». Contraste misma escala y
   misma rejilla: A* x300 recalculando contra campo de flujo con
   flechas, meta móvil en ambos (alternar o pantalla partida con
   etiquetas claras). Cifras: ms de cada enfoque.
6. 36-42 s Veredicto: responde la pregunta sobre el enjambre
   llegando a la meta. Cifra principal: razón de tiempos («xN más
   rápido», medido) y replanificaciones/s derivadas.
7. 42-45 s Tarjeta final única: fondo vino #80001E, «¡Suscríbete!»
   en dorado, «Ciencia y tecnología sin humo» en blanco, «@reoxlab»
   en dorado. Nada más.

Los agentes deben llegar a la meta de verdad siguiendo el campo
(sin atravesar obstáculos); si la meta se mueve, el campo se
recalcula y siguen llegando. Movimiento suave entre celdas.

## Código y tests

- src/ con el modelo (rejilla, A*, Dijkstra/campo, agentes,
  benchmark) y el render (Pillow + ffmpeg por tubería o fotogramas).
- TODA función comentada en español: qué hace, parámetros, qué
  devuelve, lo no obvio. Sin excepciones, incluidos tests.
- tests/ con pytest: ruta A* válida y óptima (costo = distancia
  Dijkstra), flechas descienden la distancia, agentes llegan a la
  meta sin cruzar obstáculos, mediciones.json consistente
  (razón = cociente, agentes = 300), determinismo con semilla.
- requirements.txt con versiones instaladas. pytest.ini si hace falta.
- README.md en español: concepto, cómo correr tests/benchmark/render,
  cifras medidas, «Simulado con Python», música CC0 1.0 variante
  ambiente. Sin crédito al creador del reel.

## Entregables en el repo

- video/campo-flujo-9x16-v100.mp4 (45,0 s, 1080x1920, 30 fps, audio)
- video/campo-flujo-portada.png (fotograma t=30 s del vídeo final)
- datos/mediciones.json
- TEXTOS.md: textos de publicación para aprobación (NO publicar ni
  programar nada): bloque IG/FB/Threads, bloque YouTube (título +
  descripción), bloque X de 280 caracteres máximo (cuéntalos y anota
  el conteo). Español, SI, cifras medidas, hashtags sobrios
  (#ReoxLab y de algoritmos/IA; NO #cfd, no es fluidos), pie
  «Música propia CC0 1.0», enlace al repo
  https://github.com/reoxlab/campo-flujo en la descripción.
- INFORME.md: cifras medidas con método, verificación (tests,
  duración/resolución/fps/audio con ffprobe, MD5 del mp4), archivos,
  decisiones y pendientes.
- .gitignore como los proyectos hermanos: .venv/, __pycache__/, *.log
  y video/ (el mp4 y la portada quedan en disco, fuera del repo).

## Git

- git init, rama dev (nunca main), commits con mensajes en español.
- NO hagas push: los remotos los tramita el coordinador.
- No toques nada fuera de /home/rixuko/campo-flujo salvo leer el
  WAV de música y la fuente.

## Verificación antes de terminar

- pytest en verde.
- ffprobe: duración 45,0 s, 1080x1920, 30 fps, pista de audio AAC
  con volumen real (volumedetect, no silencio).
- Extrae fotogramas en t=1, 6, 15, 22, 30, 39, 44 s a video/frames/
  y míralos: texto legible sin solapes, logo presente, agentes
  visibles, tarjeta final correcta. Corrige lo que se vea mal.
- Deja todo commiteado en dev y el INFORME.md al día.
