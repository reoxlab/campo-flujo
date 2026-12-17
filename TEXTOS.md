# Propuestas para revisión de Francisco

## Instagram, Facebook y Threads

¿Por qué se calcularían 300 rutas si todos los agentes van a la misma meta?

Con A* se hicieron 300 búsquedas en la misma rejilla. Se midieron 78,16 ms. En cambio, al calcular las distancias desde la meta y guardar una flecha en cada celda de paso, se necesitaron 1,92 ms. ¿Qué ocurre al mover la meta?

Simulado con Python.
https://github.com/reoxlab/campo-flujo

#ReoxLab #Algoritmos
Música propia CC0 1.0

## YouTube

### Título

¿300 rutas o una sola onda? A* frente al campo de flujo

### Descripción

En un juego de estrategia se da la misma orden a 300 unidades. ¿Cuánto cuesta calcular por dónde se debe mover cada una?

Se utilizaron los mismos puntos de partida y la misma meta en una rejilla de 34 × 42 celdas. Para calcular las rutas con A* se obtuvo una mediana de 78,16 ms, mientras que para construir el campo con Dijkstra se obtuvieron 1,92 ms.

Al mover la meta se vuelve a calcular el campo. Las tasas de replanificación se derivaron de los tiempos de cálculo. Se excluyeron el movimiento y el dibujo de los agentes.

Simulado con Python.
https://github.com/reoxlab/campo-flujo

#ReoxLab #Algoritmos #Python
Música propia CC0 1.0

## X (257 caracteres, incluidos los saltos de línea y el enlace completo)

¿300 rutas o una sola onda? Para planificar el recorrido de 300 agentes hacia una misma meta se midieron 78,16 ms con A* y 1,92 ms con un campo de flujo. Simulado con Python.

https://github.com/reoxlab/campo-flujo
#ReoxLab #Algoritmos
Música propia CC0 1.0
