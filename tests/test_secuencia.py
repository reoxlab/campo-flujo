from src.render import ANTES, DESPUES, G, META, OTRA, P, VISITA, CODIGO


def test_secuencia():
    """Sin parámetros ni retorno, comprueba el empalme de rutas que se dibujan al cambiar la meta."""
    assert len(VISITA) == 412
    assert len(CODIGO) == 6 and "min(" in CODIGO[-1]
    for flujo in (True, False):
        assert len(ANTES[flujo]) == len(DESPUES[flujo]) == len(P)
        for p, r, q in zip(P, ANTES[flujo], DESPUES[flujo]):
            assert r[0] == p and r[-1] == META
            assert r[6] == q[0] and q[-1] == OTRA
            ruta = r[:6] + q
            assert all(b in G[a] for a,b in zip(ruta,ruta[1:]))
