# Campo de flujo · Reox Lab v1.0.0

Cuando 300 agentes se dirigen a una misma meta, parte del recorrido se repite. Con A* se calcula una ruta desde cada inicio. En cambio, con el algoritmo de Dijkstra se propaga una onda desde la meta. En cada celda libre se guarda la distancia y, salvo en la meta, una flecha hacia el vecino de menor distancia.

Simulado con Python. En Magi se midieron 78,16 ms para las 300 búsquedas con A* y 1,92 ms para construir el campo. Se obtuvo un cociente de 40,75 con las medianas sin redondear. El alcance de la comparación se detalla en [el informe](INFORME.md).

## Reproducción

Se utilizó Python 3.14.4 con FFmpeg y FFprobe instalados. Para el render se requieren `~/.fonts/Montserrat-Variable.ttf` y `~/musica-reoxlab/reoxlab-tema-ambiente-45s-norm.wav`. Se empleó música propia CC0 1.0, variante ambiente.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
pytest -q
python3 -m src.benchmark
python3 -m src.render
bash verificar.sh
```

El benchmark sustituye `datos/mediciones.json`. Para conservar las cifras del vídeo se omite ese paso. El render toma los valores del archivo y sobrescribe el MP4. Con el último comando se extraen la portada y siete fotogramas, se consultan las pistas y se mide el volumen. Los archivos de `video/` se conservan en disco fuera de Git.
