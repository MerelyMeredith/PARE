## ============================================================================
## PARE | CONFIGURACIÓN BASE Y PERSONAJES
## ============================================================================
## Proyecto: PARE (Programa de Acompañamiento y Regulación Emocional)
## Personajes: Únicamente del documento Script Aura+ Entrega a Ing.txt
## ============================================================================

## ----------------------------------------------------------------------------
## 1. COLORES Y TEMA VISUAL
## ----------------------------------------------------------------------------
define COLOR_FONDO = "#0b1120"
define COLOR_ACENTO = "#38bdf8"
define COLOR_TEXTO = "#f1f5f9"
define COLOR_SECUNDARIO = "#161f30"

## ----------------------------------------------------------------------------
## 2. PERSONAJES (del programa Aura+)
## ----------------------------------------------------------------------------
define geo = Character("Geo", color="#2ec4b6")
define david = Character("David", color="#3a86ff")
define director_escolar = Character("Director", color="#64748b")
define profesor_mate = Character("Profesor de Matemáticas", color="#475569")
define profesora_historia = Character("Profesora de Historia", color="#475569")
define protagonista = Character("Protagonista", color="#f97316")

## ----------------------------------------------------------------------------
## 3. IMÁGENES DE PERSONAJE Y FONDOS
## ----------------------------------------------------------------------------
## Personajes (imágenes de Sprint/Personajes, copiadas a game/gui/characters/)
image geo = "gui/characters/geo.png"
image david = "gui/characters/david.png"
image protagonista = "gui/characters/protagonista.png"
image director = "gui/characters/director.png"
image profe_mate = "gui/characters/profe_mate.png"
image profe_historia = "gui/characters/profe_historia.png"

## Fondos de escena (imágenes reales de Sprint/Fondos)
## Se usa im.Scale para forzar 1920x1080 (algunos tenían dimensiones distintas)
image bg patio_escuela = im.Scale("gui/backgrounds/patio_escuela.jpg", 1920, 1080)
image bg salon_clases = im.Scale("gui/backgrounds/salon_clases.jpg", 1920, 1080)
image bg jardin = im.Scale("gui/backgrounds/jardin.jpg", 1920, 1080)
image bg entrada_escuela = im.Scale("gui/backgrounds/entrada_escuela.jpg", 1920, 1080)
image bg pizarron = im.Scale("gui/backgrounds/pizarron.jpg", 1920, 1080)
image bg vista_aerea = im.Scale("gui/backgrounds/vista_aerea.jpg", 1920, 1080)
image bg inicio = "gui/backgrounds/inicio.jpg"
image bg menu = "gui/backgrounds/menu.jpg"
image bg perfil = "gui/backgrounds/perfil_pantalla.jpg"
image bg minijuego = "gui/backgrounds/minijuego_pantalla.jpg"

## ----------------------------------------------------------------------------
## 3b. PRECARGA DE IMÁGENES DEL CUADRADO 4x4
## ----------------------------------------------------------------------------
## Se precargan las 18 imágenes en memoria para que el minijuego no tenga
## que leerlas del disco en cada tap (evita la pausa al cambiar de frame).
init python:
    IMAGENES_4X4 = [Image("gui/minijuego_4x4/{}.jpg".format(n)) for n in range(6, 24)]

## ----------------------------------------------------------------------------
## 4. TRANSFORMACIONES ATL COMBINADAS (posición + animación)
## ----------------------------------------------------------------------------
## Nota: En Ren'Py, "at" acepta transformaciones, no tuplas. Por eso se
## definen transformaciones que incluyen la posición y la animación juntas.

## Posición centro + pop_in
transform pos_cen_pop:
    pos (720, 220) zoom 0.8 alpha 0.0
    easein 0.15 zoom 1.0 alpha 1.0

## Posición centro + hop
transform pos_cen_hop:
    pos (720, 220)
    easein 0.12 yoffset -30
    easeout 0.12 yoffset 0
    easein 0.08 yoffset -10
    easeout 0.08 yoffset 0

## Posición centro sin animación
transform pos_cen:
    pos (720, 220)

## Posición derecha + hop
transform pos_der_hop:
    pos (1240, 220)
    easein 0.12 yoffset -30
    easeout 0.12 yoffset 0
    easein 0.08 yoffset -10
    easeout 0.08 yoffset 0

## Posición derecha sin animación
transform pos_der:
    pos (1240, 220)

## Animaciones sueltas (sin posición)
transform pop_in:
    zoom 0.8 alpha 0.0
    easein 0.15 zoom 1.0 alpha 1.0

transform hop:
    easein 0.12 yoffset -30
    easeout 0.12 yoffset 0
    easein 0.08 yoffset -10
    easeout 0.08 yoffset 0
