## ============================================================================
## PARE | SELECTOR DE MINIJUEGOS / HERRAMIENTAS (SUBMENÚ)
## ============================================================================
## Usa minijuego_pantalla.jpg como fondo. ElBotón "EL CUADRADO 4X4" ya está
## dibujado en la imagen; se coloca un botón transparente encima para que
## al darle click reproduzca el video y luego la secuencia interactiva.
## ============================================================================

screen minigame_selector():
    tag submenu
    modal True
    zorder 110

    ## Fondo de la pantalla de minijuegos
    add "bg minijuego"

    ## Botón transparente sobre "EL CUADRADO 4X4" dibujado
    ## (panel derecho, ~x:1180-1660, y:315-505)
    button:
        pos (1180, 315)
        xsize 480
        ysize 190
        background None
        hover_background Solid("#ffffff22")
        action [Hide("minigame_selector"), Jump("flujo_cuadrado_4x4")]

    ## Botón Salir al menú principal (abajo izquierda,visible)
    textbutton "Salir":
        pos (1150, 840)
        xsize 480
        ysize 60
        background "#4a90b8"
        hover_background "#2d5a7b"
        text_size 20
        text_color "#ffffff"
        text_hover_color "#ffffff"
        action [Hide("minigame_selector"), Jump("Menu")]
