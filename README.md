# novela-grafica-one-piece

**Como conocí a tu padre**: novela gráfica en blanco y negro, con grafismo de manga de aventuras. Un club de voleibol en la sierra, una colocadora, un central y un balonazo.

<img src="web/0.webp" alt="Portada de Como conocí a tu padre" width="420">

**Estado (29-12-2026):** personajes aprobados y cuatro páginas terminadas: portada, dedicatoria y páginas 6 y 7. La edición completa de 32 páginas está aparcada.

## Qué hay

| Archivo | Contenido |
| --- | --- |
| `Prueba_personajes_2_A4.pdf` | Prueba para imprimir: 7 páginas A4 en gris, a 450 ppp |
| `PLAN.md` | Guion de las 32 páginas |
| `web/index.html` | Visor de las páginas y del guion |
| `portada.py`, `fichas.py`, `paginas.py` | Páginas ya dibujadas |
| `claudia.py`, `pablo.py`, `secund.py`, `cabezas.py` | Caras de los personajes |
| `cuerpo.py`, `figura.py`, `poses.py`, `gente.py`, `busto.py` | Cuerpos, poses y ropa |
| `fondos.py`, `fx.py`, `pen.py` | Escenarios, globos, onomatopeyas, tinta y tramas |
| `cabezas2.py` | En pruebas: perfiles, nucas, Lucía, Diego y público |
| `montar.py` | Dibuja las páginas y monta el PDF |

## Cómo generar el PDF

En Debian o Ubuntu hacen falta `libegl1`, `libgl1` y `libgles2`.

```bash
pip install -r requirements.txt
python3 montar.py render portada:0,portada:d,fichas:c,fichas:p,fichas:t,paginas:a,paginas:b
python3 montar.py pdf prueba.pdf 'Como conocí a tu padre' 0,d,c,p,t,a,b
```

Para ver una sola página en borrador: `python3 paginas.py a .5` crea `f_a.png`.

Unidades de dibujo: 1 = 0,1 mm, así que un A4 mide 2100 × 2970.

## Por dónde seguir

1. Corregir en `cabezas2.py` el mechón de Claudia de perfil, que le tapa el ojo, y su nuca, que parece cortada a tijera.
2. Vestuario de calle, objetos y escenarios que faltan.
3. Páginas 3 a 5 y 8 a 32, según `PLAN.md`.

## Tipografías

`fonts/` incluye solo las que usa el proyecto. Cada una conserva su licencia, SIL OFL o Apache 2.0, en `fonts/licencias/`.
