"""Rejilla de cuatro vecinos con costo unitario y agentes sin colisiones mutuas."""
from heapq import heappop, heappush
from random import Random

W, H = 34, 42
META = (30, 3)
SEMILLA = 174
OTRA = (4, 5)


def escenario(semilla=SEMILLA):
    """Devuelve adyacencias libres e inicios únicos para la semilla indicada."""
    libres = {(x, y) for x in range(W) for y in range(H)}
    for y, a, b in [(8, 5, 26), (17, 10, 29), (26, 4, 21), (35, 12, 28)]:
        libres -= {(x, y) for x in range(W) if min(abs(x-a), abs(x-b)) > 1}
    for x, y in [(15, 0), (19, 12), (14, 18), (9, 30), (24, 27), (19, 37)]:
        libres -= {(x, j) for j in range(y, y+5)}
    grafo = {p: tuple(q for q in [(x,y-1), (x+1,y), (x,y+1), (x-1,y)]
                      if q in libres) for p in sorted(libres) for x,y in [p]}
    return grafo, Random(semilla).sample([p for p in grafo if p[1] >= 15], 300)


def astar(grafo, inicio, meta):
    """Devuelve ruta inclusiva y expansiones ordenadas entre dos celdas conectadas del grafo."""
    cola = [(0, 0, inicio)]
    costo = {inicio: 0}
    padre = {}
    vistos = []
    while cola:
        _, negativo, p = heappop(cola)
        if -negativo != costo[p]:
            continue
        vistos.append(p)
        if p == meta:
            ruta = [p]
            while p != inicio:
                p = padre[p]
                ruta.append(p)
            return ruta[::-1], vistos
        g = 1 - negativo
        for q in grafo[p]:
            if g < costo.get(q, float('inf')):
                padre[q], costo[q] = p, g
                h = abs(meta[0]-q[0]) + abs(meta[1]-q[1])
                heappush(cola, (g+h, -g, q))
    raise ValueError("Meta inaccesible")


def dijkstra(grafo, meta):
    """Devuelve distancias desde la meta en el grafo simétrico, en orden de extracción."""
    cola = [(0, meta)]
    d = {}
    while cola:
        costo, p = heappop(cola)
        if p in d:
            continue
        d[p] = costo
        for q in grafo[p]:
            if q not in d:
                heappush(cola, (costo+1, q))
    return d


def campo(grafo, meta):
    """Devuelve distancias y flechas del grafo conectado. La meta carece de flecha."""
    d = dijkstra(grafo, meta)
    flecha = {}
    for p in grafo:
        if p != meta:
            vecinos = grafo[p]
            flecha[p] = min(vecinos, key=d.get)
    return d, flecha


def seguir(flecha, inicio):
    """Devuelve las celdas desde el inicio hasta la única celda sin flecha."""
    ruta = [inicio]
    while ruta[-1] in flecha:
        ruta.append(flecha[ruta[-1]])
    return ruta


def posicion(ruta, avance):
    """Interpola coordenadas de la ruta para un avance no negativo en celdas, hasta la meta."""
    i = min(int(avance), len(ruta)-1)
    a, b = ruta[i], ruta[min(i+1, len(ruta)-1)]
    return tuple(x+(y-x)*(avance-i) for x,y in zip(a,b))
