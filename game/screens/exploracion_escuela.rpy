## ============================================================================
## PARE | EXPLORACIÓN POINT-AND-CLICK (PUERTA Y PUPITRE)
## ============================================================================
## Botones "👆 Toca aquí" colocados exactamente sobre los objetos del fondo.
## Si existe gui/button/toca_aqui.png, se usa esa imagen; si no, se usa un
## botón de color con texto como respaldo.
## ============================================================================

## Transformación: resplandor pulsante + suave elevación
transform hotspot_pulse:
    subpixel True
    alpha 0.85
    easein 0.9 alpha 1.0 yoffset -4
    easeout 0.9 alpha 0.85 yoffset 0
    repeat

## ¿Existe la imagen del botón? (se evalúa una vez al iniciar)
init python:
    import os
    TIENE_BOTON_IMAGEN = os.path.exists(
        os.path.join(config.basedir, "game", "gui", "button", "toca_aqui.png")
    )

## ----------------------------------------------------------------------------
## PANTALLA: ENTRADA DE LA ESCUELA (botón sobre la puerta central)
## ----------------------------------------------------------------------------
screen entrada_escuela_exploration():
    modal True
    zorder 50

    add "bg entrada_escuela"

    ## HOTSPOT sobre el portón central
    if TIENE_BOTON_IMAGEN:
        button:
            pos (870, 850)
            xsize 180
            ysize 54
            background "gui/button/toca_aqui.png"
            hover_background "gui/button/toca_aqui.png"
            at hotspot_pulse
            action [
                SetVariable("patio_inspeccion_puerta", True),
                Hide("entrada_escuela_exploration"),
                Jump("transicion_entrada_aula")
            ]
    else:
        button:
            pos (870, 850)
            xsize 180
            ysize 54
            background Solid("#38bdf8cc")
            hover_background Solid("#fbbf24")
            at hotspot_pulse
            action [
                SetVariable("patio_inspeccion_puerta", True),
                Hide("entrada_escuela_exploration"),
                Jump("transicion_entrada_aula")
            ]

            text "Toca aquí":
                align (0.5, 0.5)
                size 16
                bold True
                color "#0b1120"

## ----------------------------------------------------------------------------
## PANTALLA: SALÓN DE CLASES (botón sobre el pupitre frontal)
## ----------------------------------------------------------------------------
screen aula_exploration():
    modal True
    zorder 50

    add "bg salon_clases"

    ## HOTSPOT sobre el pupitre frontal derecho
    if TIENE_BOTON_IMAGEN:
        button:
            pos (1360, 933)
            xsize 180
            ysize 54
            background "gui/button/toca_aqui.png"
            hover_background "gui/button/toca_aqui.png"
            at hotspot_pulse
            action [
                SetVariable("aula_inspeccion_mochila", True),
                Hide("aula_exploration"),
                Jump("encuentro_david")
            ]
    else:
        button:
            pos (1360, 933)
            xsize 180
            ysize 54
            background Solid("#38bdf8cc")
            hover_background Solid("#fbbf24")
            at hotspot_pulse
            action [
                SetVariable("aula_inspeccion_mochila", True),
                Hide("aula_exploration"),
                Jump("encuentro_david")
            ]

            text "Toca aquí":
                align (0.5, 0.5)
                size 16
                bold True
                color "#0b1120"

## Variables de estado de exploración
default patio_inspeccion_puerta = False
default aula_inspeccion_mochila = False
