# SPEC — campo-flujo (vídeo corto Reox Lab)

- **Publicación:** martes 25 de mayo de 2027, 19:00 CST, 5 redes
  (Facebook en la Página «Reox Lab», Instagram, Threads, YouTube, X) +
  TikTok en tanda posterior. Aprobado por Francisco el 2026-12-15.
- **Fuente interna:** reel keroen.dev Dg-aNe-G33Y (flow field contra A*
  para 300 unidades). Sin leyenda de crédito en vídeo ni textos.

## Concepto

¿Por qué los juegos de estrategia no corren A* para cada unidad? 300
agentes buscando la misma meta: A* individual contra campo de flujo
(una sola onda de Dijkstra desde la meta y cada celda con su flecha).
Se mide el costo real de cada enfoque.

## Simulación (Python en Magi)

- Rejilla con obstáculos (o recorte del grafo vial de Morelia de la
  serie Algoritmos, si encaja sin forzar), 300 agentes, meta móvil.
- Cifras medidas: tiempo de cálculo A* ×300 contra un campo de flujo,
  nodos explorados, FPS resultantes en la simulación. Nada copiado del
  reel: el «4 FPS» y «60 FPS» del original se miden o no se dicen.
- Agentes en movimiento llenando el 9:16, flechas del campo visibles.

## Formato (esqueleto maestro §2.3)

- 45,0 s, 1080×1920, 30 fps, español, unidades SI. Logo v2 en cabecera;
  pastilla «Simulado con Python». Tema musical propio CC0 por slug.
- Gancho con promesa, bucle abierto al entrar al contraste, fragmento
  de código fijo 1–6 líneas a mitad.
- Una cifra por plano; tarjeta de suscripción solo al final.
- Toda función comentada en español.

## Repos y verificación

- Gitea privado fpena/campo-flujo + GitHub público reoxlab/campo-flujo,
  rama dev.
- Verificación completa antes de programar; FB/YT/X se programan 28
  días antes (20 abr 2027 19:00/19:15), FB siempre Página «Reox Lab»,
  YT @reoxlab, X ≤280 caracteres.
