"""Medición local de la planificación completa de cada método."""
import json
import platform
from statistics import median
from time import perf_counter_ns
from .modelo import W, H, SEMILLA, META, escenario, astar, campo


def medir():
    """Sin argumentos, devuelve medianas en ms y muestras alternadas tras dos calentamientos."""
    grafo, inicios = escenario()
    series = {"astar": [], "campo": []}
    for i in range(19):
        for nombre in list(series)[::(-1)**i]:
            t = perf_counter_ns()
            if nombre == "astar":
                rutas = [astar(grafo, p, META) for p in inicios]
            else:
                d, flecha = campo(grafo, META)
            ms = (perf_counter_ns()-t)/1e6
            if i >= 2:
                series[nombre].append(ms)
            if nombre == "astar":
                nodos = sum(len(v) for _, v in rutas)
                ejemplo = len(rutas[0][1])
                del rutas
            else:
                libres = len(d)
                del d, flecha
    datos = dict(python=platform.python_version(), semilla=SEMILLA, rejilla=[W,H],
                 libres=libres, agentes=len(inicios), meta=META, ejemplo=ejemplo,
                 calentamientos=2, repeticiones=17)
    for nombre, muestras in series.items():
        ms = median(muestras)
        datos[nombre] = dict(ms=ms, muestras_ms=muestras,
                             expandidos=nodos if nombre=="astar" else libres,
                             replanificaciones_s_derivadas=1000/ms)
    datos["razon"] = datos["astar"]["ms"]/datos["campo"]["ms"]
    return datos


if __name__ == "__main__":
    with open("datos/mediciones.json", "w") as salida:
        print(json.dumps(medir(), indent=2), file=salida)
