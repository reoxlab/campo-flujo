import json
from pathlib import Path
from statistics import median
from src.modelo import escenario, META, OTRA, campo, astar, seguir, posicion

G, P = escenario()
M = json.loads(Path("datos/mediciones.json").read_text())


def validar(ruta, inicio, meta, d):
    """Comprueba extremos y pasos de la ruta contra las distancias d. No devuelve valores."""
    assert ruta[0] == inicio and ruta[-1] == meta
    assert len(ruta)-1 == d[inicio]
    for i, (a,b) in enumerate(zip(ruta,ruta[1:])):
        assert b in G[a]
        assert posicion(ruta, i+.5) == tuple((x+y)/2 for x,y in zip(a,b))


def test_astar():
    """Sin parámetros ni retorno, verifica optimalidad y conteos para la muestra completa."""
    d, _ = campo(G, META)
    total = 0
    for p in P:
        ruta, vistos = astar(G,p,META)
        validar(ruta,p,META,d)
        total += len(vistos)
    assert total == M["astar"]["expandidos"]
    assert len(astar(G,P[0],META)[1]) == M["ejemplo"]


def test_cambio():
    """Sin parámetros ni retorno, comprueba el descenso y la llegada antes y después del cambio."""
    puntos = P
    for meta in (META, OTRA):
        d, f = campo(G,meta)
        assert len(f)+1 == len(d) == len(G) == M["campo"]["expandidos"]
        assert all(q in G[p] and d[q]+1 == d[p] for p,q in f.items())
        rutas = [seguir(f,p) for p in puntos]
        for p,r in zip(puntos,rutas):
            validar(r,p,meta,d)
        puntos = [r[min(6,len(r)-1)] for r in rutas]


def test_datos():
    """Sin parámetros ni retorno, contrasta semilla, medianas y tasas con el registro."""
    assert escenario(M["semilla"]) == (G,P)
    assert len(set(P)) == M["agentes"] == 300
    assert M["razon"] == M["astar"]["ms"]/M["campo"]["ms"]
    for s in (M["campo"], M["astar"]):
        assert len(s["muestras_ms"]) == M["repeticiones"] >= 15
        assert median(s["muestras_ms"]) == s["ms"]
        assert s["replanificaciones_s_derivadas"] == 1000/s["ms"]
