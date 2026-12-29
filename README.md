# ✏️ Catálogo de robots pintores y escribientes

Versión 0.8.0 · 29/12/2026

Fecha: 29/12/2026. Pequeño catálogo de diseños de robots que dibujan o
escriben con bolígrafo/rotulador, pensado para aula y taller: qué es cada
uno, cómo se mueve, qué cuesta montarlo y para qué sirve enseñar.
Precios y licencias según la fuente citada en cada ficha; confirmar antes
de comprar o redistribuir.

## Resumen

| Robot | Tipo | Cerebro | Motores | Área | Coste orientativo | Ideal para |
|---|---|---|---|---|---|---|
| Easy CNC Drawing Machine (DIY Machines) | Cartesiano en voladizo sobre tablero | Arduino Uno → en nuestro caso ESP32 D1 R32 | 2× NEMA 17 + servo | 225×250 mm | ~75 £ en componentes (autor, sin tablero) | El nuestro: A4, G-code, homing |
| Pico Plotter (Kevin McAleer) | Mini CNC cartesiano de sobremesa | Raspberry Pi Pico + MicroPython | 3× 28BYJ-48 | Pequeña, tipo mini CNC | BOM del autor ~42 £ en packs | Aprender MicroPython y G-code barato |
| Drawing Robot (henryarnold) | Clon AxiDraw imprimible | Arduino Uno + CNC Shield | 2× NEMA 17 + servo | 240×300 mm | 75–100 USD (fuentes antiguas) | Escribir sobre cuadernos y libros |
| BrachioGraph (Daniele Procida) | Brazo de 2 servos | Raspberry Pi (Zero basta) | 3× servos SG90 | ~15 cm, trazo tembloroso | ~15 € | El más barato: una hora, palitos y pegamento |
| Plotter vertical Pico (HackSpace) | Góndola colgante de dos cables | Raspberry Pi Pico | 2× 28BYJ-48 + servo | Pared/pizarra, escalable | Muy bajo | Dibujar en grande en pared o pizarra |
| BurgerBot V2 (Kevin McAleer) | Tortuga móvil con rotulador | Pico W + MicroPython | 2 ruedas + servo | Suelo/papel grande | Bajo, impreso en 3D | LOGO/turtle: programar el movimiento |
| midTbot ESP32 (Barton Dring) | CoreXY con placa propia | ESP32 + FluidNC | 2× paso a paso + servo | ~100×100 mm prudente, ajustar | Kit/placa propia, 8 STL | G-code y CoreXY bien hecho |
| Ductus (Daniel Yordanov) | Cartesiano + red neuronal de caligrafía | ESP32 placa propia + PyTorch en el PC | 2× NEMA 17 + servo | Varillas 500×400 mm | PCB a medida (PCBWay) | IA que aprende tu letra |
| Arduino mini CNC plotter (DAZ_projects) | Mini cartesiano imprimible | Arduino + GRBL | Paso a paso pequeños | Raíles de 200 mm | Muy bajo, 7 STL CC BY | El clásico de YouTube, origen del Pico Plotter |
| AxiDraw / NextDraw (Evil Mad Scientist / Bantam) | Comercial, cabezal extensible | Placa propia, extensión de Inkscape | 2× paso a paso + servo | 300×218 mm (V3) | Varios cientos de € | Referencia comercial de precisión |
| Scarab (unnecessary_engineering) | Brazo SCARA impreso en 3D | Arduino + PC/navegador (cinemática inversa en el PC) | Paso a paso, reducción 1:8 + electroimán | Sobremesa, no publicado | Sin precio: Kickstarter en pre-lanzamiento | SCARA que dibuja, clasifica y juega |
| Impresora i3 convertida (Reven / Brian Low) | Portabolígrafos en una i3 | La electrónica de la impresora (Marlin) | Los de la impresora, Z-lift sin servo | ~207×172 mm en MK3S; ~200×290 en Hephestos XL | Solo imprimir el soporte | Reutilizar una i3 jubilada o sin extrusor |

## Comparativa de características y dificultad

Dificultad estimada por nosotros de 1 (una tarde, sin experiencia) a 5
(proyecto serio de taller), pensando en montarlo desde cero con
impresora 3D disponible. Precisión y velocidad son orientativas según
cada diseño, no medidas nuestras.

| Robot | Impresión 3D | Electrónica | Software | Precisión | Velocidad | Dificultad | Tiempo estimado | Nivel |
|---|---|---|---|---|---|---|---|---|
| BrachioGraph | No hace falta | 3 servos a la Pi | Python, listo | Baja, trazo tembloroso | Media | 1/5 | ~1 h | Primaria en adelante |
| BurgerBot V2 | Carcasa completa | Pico W, motores de ruedas | MicroPython LOGO | Baja, depende del suelo | Lenta | 2/5 | Una tarde | Primaria/secundaria |
| Impresora i3 convertida | Solo el portabolígrafos | La de la impresora | vpype + vpype-gcode, Z-lift | Buena, la de la impresora | Media (eje Z lento al subir/bajar) | 2/5 | Una tarde | Secundaria en adelante |
| Plotter vertical HackSpace | Pocas piezas, sin soportes | Pico + 2× ULN2003 + servo | Arduino IDE | Media-baja, geometría de cables | Lenta (28BYJ) | 2/5 | Una tarde | Secundaria |
| Arduino mini CNC (DAZ) | 7 STL, raíles 200 mm | Arduino + drivers | GRBL + Inkscape | Media-baja | Lenta | 3/5 | Un fin de semana | Secundaria/bachillerato |
| Pico Plotter (McAleer) | Juego completo mini CNC | Pico + 3× 28BYJ + finales | MicroPython + CNCjs | Media-baja, holgura 28BYJ | Lenta | 3/5 | Un fin de semana | Secundaria/bachillerato |
| Easy CNC (DIY Machines) | 10 STL, ~200 g | Uno/ESP32 + CNC Shield + TMC2208 | FluidNC/GRBL + vpype | Buena, homing con finales | Rápida (NEMA 17) | 3/5 | Un fin de semana | Bachillerato/FP |
| Drawing Robot (henryarnold) | Muchas piezas, ~20 h | Uno + CNC Shield + A4988 | GRBL | Buena | Rápida | 4/5 | Varios días | FP/maker avanzado |
| midTbot ESP32 (Dring) | 8 STL | Placa propia, soldadura SMD posible | FluidNC, config.yaml | Buena, CoreXY | Rápida | 4/5 | Varios días | FP/maker avanzado |
| Scarab (unnecessary_engineering) | Juego completo, aún sin publicar | Arduino + paso a paso | Cinemática inversa en PC/navegador, ángulos por USB | Media, homing manual de momento | Lenta (reducción 1:8) | 4/5 (estimada, si hay guía) | Varios días (estimado) | FP/maker avanzado |
| Ductus (Yordanov) | 10 STL, varillas 500×400 | PCB propia a encargar, TMC2209 | PyTorch + firmware ESP32 | Buena, y letra «humana» | Rápida | 5/5 | Semanas, con entrenamiento | Universidad/investigación |
| AxiDraw/NextDraw | Ninguna, viene montado | Cerrada | Extensión de Inkscape | Muy buena, <0,1 mm | Muy rápida | 1/5 usar, — montar | Listo al abrir la caja | Profesional |

Lectura rápida: para empezar en aula, BrachioGraph o BurgerBot; para
aprender G-code barato, Pico Plotter o el mini CNC de DAZ; para una
máquina A4 seria de taller, el de DIY Machines; y Ductus es el proyecto
de fin de curso que deja a todo el mundo con la boca abierta.

## Fichas

### 1. Easy 3D Printable CNC Drawing Machine — DIY Machines (Lewis)

![Easy CNC Drawing Machine](https://media.printables.com/media/prints/94363/images/969620_2618d0f3-64c3-44a1-96a1-0a9d304a8430/thumbs/cover/1200x630/jpg/large_display_cnc_machine_94363.jpg)

*Foto de DIY Machines (Lewis), CC BY, desde su modelo en Printables.*

El elegido para nuestro montaje. Raíl lineal de 300 mm en un lateral del
tablero, balsa que se desplaza sobre él y dos varillas Ø8 en voladizo que
entran y salen por rodamientos lineales; el bolígrafo va fijo en la punta
y un microservo lo sube y baja. 10 piezas impresas, finales de carrera y
homing. Licencia CC BY según la ficha consultada.

- STL: https://www.printables.com/model/94363-easy-3d-printable-cnc-drawing-machine-draw-on-cake
- Guía: https://www.hackster.io/diy-machines/simple-3d-printable-arduino-cnc-drawing-machine-89e405
- Firmware/config del autor: https://github.com/DIY-Machines/CNC-DrawingMachine
- En casa: ESP32 D1 R32 + FluidNC para uso normal y firmware MicroPython
  propio para explicar el funcionamiento (ver `micropython_v1/`).

### 2. Pico Plotter — Kevin McAleer

![2. Pico Plotter](https://www.kevsrobots.com/projects/pico_plotter/assets/cover.jpg)

*Render de Kevin McAleer, desde la página del proyecto.*

Mini plotter cartesiano imprimible en 3D, rediseñado en Fusion 360 a partir
del Arduino mini CNC plotter de Daz_projects, con finales de carrera y
portabolígrafos robusto pensado para Sharpies. Cerebro Raspberry Pi Pico
con MicroPython: tres ficheros (`stepper.py`, `main.py`,
`gcode-interpreter.py`) que reciben G-code, pensado para enviarlo desde
CNCjs. Motores 28BYJ-48 baratos con sus placas ULN2003. BOM del autor:
pack de 5 motores 17,99 £, Pico 4 £, cables Dupont, microinterruptores y
«servo helper», unos 42 £ en packs (sobra material para más unidades).

- Proyecto: https://wp.kevsrobots.com/projects/pico_plotter/index.html
- Código: repo `pico_plotter` en https://github.com/kevinmcaleer
- Vídeos: «Raspberry Pi Pico Plotter» partes 1 y 2 en su canal.
- Interés didáctico: es el espejo en Pico de nuestro firmware MicroPython,
  pero recibiendo G-code de verdad; perfecto para comparar enfoques en clase.
- A vigilar: los 28BYJ-48 son lentos y con holgura de engranajes; precisión
  y velocidad muy por debajo de los NEMA 17 del DIY Machines.

### 3. Drawing Robot — henryarnold

![3. Drawing Robot](https://i.ytimg.com/vi/vTD7USqdXJI/maxresdefault.jpg)

*Imagen del vídeo de henryarnold enlazado en su Thingiverse, CC BY.*

Clon imprimible del AxiDraw: cabezal que se extiende más allá de la máquina
y se puede poner sobre un cuaderno encuadernado. Arduino Uno, CNC Shield,
GRBL, 2× NEMA 17, varillas M8 y husillo. Área indicada 240×300 mm.
Impresión larga (~20 h según la guía) y rellenos altos. Licencia CC BY
según ficha espejo; confirmar en Thingiverse antes de redistribuir.

- Thingiverse: https://www.thingiverse.com/thing:2349232
- Plan B si el uso sobre cuadernos se vuelve prioritario.

### 4. BrachioGraph — Daniele Procida

![4. BrachioGraph](https://www.brachiograph.art/_images/basic-construction.jpg)

*Foto de Daniele Procida / BrachioGraph, desde su tutorial.*

El plotter más barato posible: dos palitos, tres servos SG90, una pinza de
la ropa y una Raspberry Pi. Brazo articulado de dos segmentos; el trazo
tiembla y esa es su gracia. Unos 15 € y una hora de montaje, sin impresora
3D. Software en Python con vectorización de imágenes.

- Web y documentación: https://www.brachiograph.art/
- Interés didáctico: cinemática inversa de 2 articulaciones explicada con
  las manos; ideal como primer robot escribiente en aula.

### 5. Plotter vertical con Pico — HackSpace magazine

![5. Plotter vertical](https://www.raspberrypi.com/app/uploads/2022/05/finished-800x600.jpg)

*Foto de HackSpace magazine / Raspberry Pi, desde su artículo.*

Góndola con el rotulador colgando de dos cables enrollados en carretes,
cada uno con un 28BYJ-48 en una esquina superior de un tablero o pared;
un microservo levanta la punta. Piezas impresas sin soportes. Escala a
pizarra o pared cambiando la separación de los motores.

- Artículo: https://www.raspberrypi.com/news/make-a-raspberry-pi-pico-pen-plotter/
- Interés didáctico: geometría de cables (la posición sale de dos
  longitudes), muy visual para trigonometría.

### 6. BurgerBot V2 — Kevin McAleer

![6. BurgerBot V2](https://www.kevsrobots.com/assets/img/blog/burgerbot/burgerbot_v2.jpg)

*Foto de Kevin McAleer, desde su blog.*

Robot tortuga redondo impreso en 3D, Pico W y MicroPython, con soporte
para Sharpie y comandos tipo LOGO. No mueve el bolígrafo sobre el papel:
se mueve él. Para enseñar programación de movimiento (avanza, gira) con
resultado dibujado.

- Proyecto: https://www.kevsrobots.com/blog/burgerbot_v2.html
- Curso: https://www.kevsrobots.com/learn/burgerbot/00_intro.html

### 7. midTbot ESP32 — Barton Dring (bdring)

![7. midTbot ESP32](https://raw.githubusercontent.com/bdring/midTbot_esp32/master/Docs/images/20190721_091821.jpg)

*Foto de Barton Dring (bdring), desde su repositorio.*

Plotter CoreXY con ESP32 y placa controladora propia, del autor de
FluidNC: dos motores fijos mueven el cabezal con una sola correa en
configuración CoreXY, servo para subir y bajar el lápiz, 8 piezas
impresas y flujo de trabajo por G-code. La wiki histórica habla de
Grbl_ESP32; el autor recomienda hoy FluidNC, con la configuración en
`config.yaml` en vez de los comandos `$` antiguos.

- Repositorio: https://github.com/bdring/midTbot_esp32
- Interés didáctico: la cinemática CoreXY explicada en una máquina
  pequeña y el salto de Grbl_ESP32 a FluidNC en el mismo proyecto.
- Aportación propia enlazada: tutorial de montaje en español preparado
  con Claude a partir del repositorio y su wiki, con apéndice de
  sustitutos imprimibles y librería MicroPython `midtbot_draw.py` para
  generar G-code de figuras y texto (fuente de trazo propia, con ñ y
  tildes), por archivo o por Telnet/WiFi con un segundo ESP32:
  https://claude.ai/share/0d3631ee-e6c4-4fd5-9c3e-a26514dd609b
  Ojo: lo nuevo está probado solo en simulación, no en un midTbot real,
  y el área de 100×100 mm de la librería es un valor prudente a ajustar.

### 8. AxiDraw / NextDraw — referencia comercial

![8. AxiDraw](https://cdn.evilmadscientist.com/catalog/emskits/axidraw/v3gen3c/imgmed/8@2x.jpg)

*Foto de Evil Mad Scientist, desde su catálogo.*

El patrón con el que se comparan los demás: cabezal extensible, 80
pasos/mm, repetibilidad mejor que 0,1 mm, extensión de Inkscape. El V3
recorre 300×218 mm; la gama ha pasado a Bantam Tools como NextDraw.
Precio de varios cientos de euros: sirve para enseñar qué se compra con
ese dinero (precisión, software pulido) frente a los diseños abiertos.
El AxiDraw ya no se fabrica; su sucesor es el NextDraw 8511 de Bantam
Tools, con el mismo recorrido 300×218 mm.

- Comparativa AxiDraw/NextDraw con precios y estado a 22/12/2026:
  https://art42.net/print/axidraw-vs-nextdraw/

### 9. Ductus — Daniel Yordanov (milar111)

![9. Ductus](https://raw.githubusercontent.com/milar111/Ductus/main/docs/img/plotter.jpg)

*Foto de Daniel Yordanov (milar111), desde su repositorio.*

El más distinto del catálogo: no usa una fuente, aprende tu caligrafía.
Una red de síntesis de escritura a mano (LSTM con atención, tras el
trabajo de Alex Graves de 2013) genera los vectores del bolígrafo; una
segunda red lee el resultado y descarta lo ilegible antes de dibujar.
Para enseñarle tu letra copias frases en una tableta gráfica y entrena
unas horas con tu tinta. La máquina es un cartesiano con varillas de
8 mm (500 mm en X, 400 en Y), rodamientos LM8UU, correa GT2, dos
NEMA 17, servo para el bolígrafo y placa propia con ESP32-WROOM-32E,
drivers TMC2209 intercambiables y web propia por WiFi. Código, modelo,
firmware, PCB en KiCad con gerbers y guía de montaje en el repo.
Ojo a la licencia de los pesos: vienen de la base IAM On-Line
Handwriting, libre solo para investigación no comercial.

- Repo: https://github.com/milar111/Ductus
- Proyecto: https://hackaday.io/project/207811-ductus-a-plotter-that-writes-in-your-handwriting
- Interés didáctico: IA generativa con salida física y verificable, y
  debate servido sobre falsificar la letra de otro.

### 10. Arduino mini CNC plotter — DAZ_projects

![10. Arduino mini CNC](https://i.ytimg.com/vi/WtUIBxfddjw/maxresdefault.jpg)

*Imagen del vídeo de DAZ_projects enlazado en su Thingiverse, CC BY.*

El clásico de YouTube (2020) del que desciende el Pico Plotter de
McAleer: mini cartesiano imprimible con raíles de 200 mm, 7 STL y
licencia CC BY, controlado con Arduino y GRBL. Documentación escueta
—el vídeo manda—, pero con muchos montajes publicados por la comunidad.

- Thingiverse: https://www.thingiverse.com/thing:4579436
- Interés didáctico: comparar el original con el rediseño de McAleer
  enseña cómo evoluciona un diseño abierto.


### 11. Scarab — unnecessary_engineering

![Scarab escribiendo](imagenes/scarab.jpg)

*Captura del reel de unnecessary_engineering en Instagram, con su
crédito; enlace al vídeo original en la ficha.*

Brazo SCARA de sobremesa impreso en 3D que, además de dibujar, coge
piezas con un electroimán y juega al tres en raya. Arduino y motores
paso a paso con reducción por engranajes 1:8; la cinemática inversa se
resuelve en el PC (la campaña promete control desde el navegador) y el
firmware solo recibe los ángulos por USB: nada de GRBL. Nació como
SCARA paralelo de 5 barras con una goma en el codo contra el backlash y
ha pasado a SCARA serie. De momento es un prototipo en pre-lanzamiento
en Kickstarter: sin STL, código ni precio publicados, y con el homing
aún manual según el propio autor. A vigilar: si la campaña entrega
ficheros y guía, será el SCARA paso a paso del catálogo. Interesa
sobre todo como muestra de una geometría distinta a la cartesiana: en
la captura se ven la base giratoria, el engranaje grande de la
articulación, el brazo en voladizo y un microservo azul junto al
portarrotulador, que presumiblemente sube y baja la punta.

- Kickstarter (pre-lanzamiento): https://www.kickstarter.com/projects/sc96/scarab-3d-printable-arduino-scara-robot-arm-diy
- Escribiendo «scarab»: https://www.instagram.com/reel/DhaOFRTICpD/
- Tres en raya: https://www.instagram.com/reel/DhVTQv_qeTH/
- Pick-and-place: https://www.instagram.com/reel/DhTgrwDqGsc/
- Interés didáctico: cinemática inversa con paso a paso (el BrachioGraph
  es con servos), engranajes y backlash, y arquitectura «el PC piensa,
  el Arduino ejecuta»; y no solo dibuja: también manipula piezas.

### 12. Impresora i3 convertida en plotter — Reven y Brian Low

![Pen plotter attachment para Prusa MK3s](https://media.printables.com/media/prints/63385/images/660567_fa187a5e-0dfb-4440-9ded-f15f6469d8d3/thumbs/cover/1200x630/png/plotter.png)

*Render de Reven, desde su modelo en Printables.*

La impresora que ya tienes, dibujando: un portabolígrafos impreso se
atornilla al ventilador del extrusor de una Prusa MK3/MK3S y la máquina
pasa a ser un plotter cartesiano sin desmontar nada y sin dejar de
imprimir en 3D. No hay servo: el bolígrafo sube y baja con el eje Z, y
una goma elástica le da la tolerancia que la cama no tiene. Reven
diseñó módulos intercambiables para varios bolígrafos —incluida una
pinza sin tornillos que mantiene la alineación para dibujar en varios
colores— y un calibrador para que la altura de la punta sea siempre la
misma. El área útil queda en unos 207×172 mm: la cama es de 250×210,
pero el bolígrafo va desplazado respecto a la boquilla y hay que contar
con ese offset en el G-code. Brian Low documentó el flujo completo con
vpype y vpype-gcode, el mismo que usamos en el DIY Machines, con
scripts y calibración. La misma idea existe para Ender 3 (fraz75,
Dawn_of_Justize), Anet A8 (jameskite) y Geeetech i3 Pro B con cabezal
intercambiable completo. Y si la i3 ya no tiene extrusor, como nuestra
BQ Hephestos XL de base larga (20×30 cm, RAMPS/Mega y Marlin), la
conversión puede ser permanente: portabolígrafos con muelle en el
carro, G-code sin temperaturas y a dibujar en A4 holgado.

- Portabolígrafos: https://www.printables.com/model/63385-pen-plotter-attachment-for-prusa-mk3s
- Flujo vpype y calibración: https://github.com/brianlow/plotter
- Variante Ender 3: https://www.thingiverse.com/thing:3892232
- Interés didáctico: reutilizar una impresora jubilada, G-code con
  Z-lift frente a servo, offsets de herramienta y calibración de altura;
  el plotter más barato si la i3 ya está en el taller.
- A vigilar: hacer home sin el bolígrafo puesto, que cuelga bajo la
  boquilla y choca con la cama; y confirmar la licencia en la ficha de
  Printables antes de redistribuir.

## Cómo seguir el catálogo

- Añadir foto o render verificado de cada uno solo desde la fuente del
  autor, con su crédito; nada de imágenes generadas sin analizar la
  mecánica (norma de la casa desde el 26/12/2026).
- Candidato a revisar antes de incluir: Pen Plotter CoreXY de Johannes
  (en curso). Ductus y el mini CNC de DAZ_projects entraron en la 0.2.0
  tras revisarlos en su fuente.
- Scarab entra como muestra de geometría SCARA; no se sigue su campaña
  de Kickstarter.

## Licencia y créditos

El texto de este catálogo es de Jose Antonio Vacas (@javacasm) y se
publica con licencia CC BY-SA 4.0:
https://creativecommons.org/licenses/by-sa/4.0/deed.es

Cada robot es obra de su creador, citado en su ficha con enlace a la
fuente original, y conserva su propia licencia. Este catálogo no
redistribuye STL, código ni fotos de los proyectos: enlaza a donde sus
autores los publican. Si eres autor de uno de ellos y quieres corregir
tu ficha o retirarla, abre un issue.
