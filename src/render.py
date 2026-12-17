"""Composición vertical. Ejecutar desde la raíz con python3 -m src.render."""
import inspect
import json
import math
import subprocess
from functools import cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from .modelo import escenario, META, OTRA, campo, seguir, posicion, astar, W, H

G, P = escenario()
M = json.loads(Path("datos/mediciones.json").read_text())
NEGRO, VINO, ORO, BLANCO = "#131315", "#80001E", "#CCA757", "#FAF7EF"
AZUL = "#71E5DC"
LOGO = Image.open("assets/logo-v2.png").convert("RGB").resize((134,134))
CAM = {m: campo(G,m) for m in (META, OTRA)}
INICIO = [astar(G,p,META) for p in P]
RUTA, VISITA = max((len(v), r, v) for r,v in INICIO)[1:]
CODIGO = inspect.getsource(campo).splitlines()[2:8]


def rutas(flujo, puntos, meta):
    """Devuelve recorridos desde puntos hacia meta por flechas si flujo es verdadero o por A*."""
    if flujo:
        return [seguir(CAM[meta][1],p) for p in puntos]
    return [astar(G,p,meta)[0] for p in puntos]


ANTES = {f: rutas(f,P,META) for f in (True, False)}
DESPUES = {f: rutas(f,[r[6] for r in ANTES[f]],OTRA) for f in ANTES}


@cache
def fuente(tam, peso):
    """Devuelve Montserrat de tamaño en píxeles y peso variable, reutilizable entre cuadros."""
    ft = ImageFont.truetype(str(Path.home()/".fonts/Montserrat-Variable.ttf"),tam)
    ft.set_variation_by_axes([peso])
    return ft


def texto(d,y,s,tam,color=BLANCO,peso=700,x=540,ancla="mm"):
    """Dibuja s en d con centro x,y en píxeles, color, peso, tamaño y ancla dados. Sin retorno."""
    while fuente(tam,peso).getlength(s)>980:
        tam -= 1
    d.text((x,y),s,font=fuente(tam,peso),anchor=ancla,fill=color)


def xy(p):
    """Convierte la posición p en celdas al centro correspondiente en píxeles."""
    return round(78+28*p[0]),round(444+28*p[1])


@cache
def base(meta):
    """Genera y devuelve el tablero fijo con flechas hacia meta, o sin ellas si es None."""
    im = Image.new("RGB",(1080,1920),NEGRO)
    im.paste(LOGO,(54,28))
    d = ImageDraw.Draw(im)
    texto(d,95,"REOX LAB",56,ORO,800,212,"lm")
    d.rounded_rectangle((65,177,506,242),32,VINO)
    texto(d,209,"Simulado con Python",33,BLANCO,600,285)
    d.rounded_rectangle((55,421,1025,1615),15,"#202127","#595248",3)
    for i in range(W):
        for j in range(H):
            p = i,j
            x,y = xy(p)
            if p not in G:
                d.rectangle((x-14,y-14,x+13,y+13),"#B48B54")
                d.rectangle((x-13,y-13,x+12,y+10),"#E0BE80")
                continue
            d.rectangle((x-13,y-13,x+13,y+13),"#282931")
            if meta and p != meta:
                a,b = CAM[meta][1][p]
                u,v = a-i,b-j
                c = "#698D92"
                d.line((x-7*u,y-7*v,x+7*u,y+7*v),c,2)
                d.line([(x+u-5*v,y+v+5*u),(x+7*u,y+7*v),(x+u+5*v,y+v-5*u)],c,2)
    return im


def numero(n):
    """Devuelve n redondeado a dos decimales con coma española."""
    return f"{n:.2f}".replace(".",",")


def cuadro(k):
    """Devuelve el cuadro RGB de índice k a 30 Hz. Los cambios ocurren en centros de celda."""
    t = k/30
    if t >= 42:
        im = Image.new("RGB",(1080,1920),VINO)
        d = ImageDraw.Draw(im)
        texto(d,805,"¡Suscríbete!",133,ORO,800)
        texto(d,980,"Ciencia y tecnología sin humo",55)
        texto(d,1140,"@reoxlab",84,ORO)
        return im
    flujo = t<3 or 20<=t<26 or t>=30
    meta = META
    rr = ANTES[flujo]
    avance = t*4
    cifra = numero(M["campo" if flujo else "astar"]["ms"])+" ms"
    pie = "Mediana de planificación"
    titulo = "Campo de flujo"
    if t<3:
        titulo = "¿300 rutas o una sola onda?"
        cifra, pie = "Al final, el costo exacto en ms", "Una meta para todo el grupo"
    elif t<10:
        titulo = "A*  /  Un agente"
        cifra, pie = str(len(VISITA))+" nodos", "Mayor exploración de la muestra"
        rr, avance = [RUTA], max(0,(t-6.5)/3.3)*(len(RUTA)-1)
    elif t<20 or t>=26:
        largo = t<20
        s = t-(10 if largo else 26 if t<30 else 30)
        cambio = 4 if largo else 2 if flujo else 1.5
        pausa = 0 if flujo else 0.8
        titulo = "Campo de flujo" if flujo else "A*  /  Rutas individuales"
        avance = 6*s/cambio
        if s>=cambio:
            meta, rr = OTRA, DESPUES[flujo]
            avance = max(0,s-cambio-pausa)*(2 if largo else 2.25 if flujo else 3)
            if s < cambio+pausa:
                cifra = f"{min(300,1+int(420*(s-cambio)))} rutas"
                pie = "Se recalcula A* · Pausa ilustrativa"
            elif largo and s<5:
                cifra, pie = "300 rutas", "Se recalculó una por agente"
        if t>=36:
            titulo = "Una onda basta"
            avance = 9+(t-36)*11
            cifra, pie = "×"+numero(M["razon"])+" más rápido", "Campo de flujo frente a A*"
            if t>=38:
                metodo = "astar" if t<40 else "campo"
                titulo = "Llegada por el campo"
                cifra = numero(M[metodo]["replanificaciones_s_derivadas"])+" replanificaciones/s"
                pie = ("A* individual" if t<40 else "Campo de flujo")+" · Tasa derivada"
    else:
        avance = (t-20)*2
        titulo = "Dijkstra desde la meta"
        cifra,pie = "Cada flecha apunta al vecino", "con menor distancia a la meta"
        if t>=24:
            titulo,cifra,pie = "Y eso no es lo peor…","Mueve la meta","Se repite el mismo cambio"
    im = base(meta if flujo else None).copy()
    d = ImageDraw.Draw(im)
    texto(d,329,titulo,78)
    if 3<=t<10:
        for p in VISITA[:int(len(VISITA)*min(1,(t-3)/3))]:
            x,y = xy(p)
            d.rectangle((x-12,y-12,x+12,y+12),"#983452")
        if t>=6:
            d.line([xy(p) for p in RUTA[:2+int((t-6)*2*len(RUTA))]],AZUL,8)
    for i,r in enumerate(rr):
        a = avance
        if t>=36:
            a = 9+max(0,len(r)-10)*(t-36)/(3.4+i%25*.1)
        x,y = xy(posicion(r,a))
        rad = 13 if len(rr)==1 else 9
        d.circle((x,y),rad,AZUL if flujo else BLANCO,NEGRO,2)
    x,y = xy(meta)
    d.circle((x,y),32+round(4*math.sin(6*t)),VINO,BLANCO,4)
    d.circle((x,y),19,BLANCO)
    d.circle((x,y),10,VINO)
    if 20<=t<24:
        ImageDraw.Draw(im,"RGBA").rounded_rectangle((26,794,1054,1246),24,(11,11,16,235),ORO,3)
        for i,linea in enumerate(CODIGO):
            texto(d,851+i*66,linea,38,AZUL if i in (0,5) else BLANCO,600,54,"lm")
    texto(d,1722,cifra,98 if len(cifra)<19 else 57,ORO,800)
    texto(d,1832,pie,45,BLANCO,550)
    return im


if __name__ == "__main__":
    Path("video").mkdir(exist_ok=True)
    wav = Path.home()/"musica-reoxlab/reoxlab-tema-ambiente-45s-norm.wav"
    with subprocess.Popen(["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24",
                           "-s","1080x1920","-r","30","-i","-","-i",str(wav),"-c:v","libx264",
                           "-preset","veryfast","-crf","16","-pix_fmt","yuv420p","-c:a","aac",
                           "-b:a","256k","-movflags","+faststart","video/campo-flujo-9x16-v100.mp4"],
                          stdin=subprocess.PIPE) as proceso:
        for k in range(1350):
            proceso.stdin.write(cuadro(k).tobytes())
        proceso.stdin.close()
        if proceso.wait():
            raise RuntimeError("Falló FFmpeg")
