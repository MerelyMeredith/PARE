## ============================================================================
## PARE | PANTALLA DEL PIZARRÓN CON EL NOMBRE DEL JUGADOR
## ============================================================================
## Muestra el fondo del pizarrón con el nombre escrito con tipografía de tiza.
## ============================================================================

screen pizarron_nombre_screen():
    modal True
    zorder 90

    ## Fondo del pizarrón
    add "bg pizarron"

    ## Nombre del jugador con tipografía tipo tiza
    vbox:
        align (0.5, 0.35)
        spacing 20

        text "[s1_tarjeta_identificacion]":

            font "fonts/comicz.ttf"
            size 72
            color "#ffffff"
            xalign 0.5
            outlines [(2, "#000000", 0, 0)]

        text "¡Bienvenido al mural del grupo AURA+!":
            font "fonts/segoepr.ttf"
            size 26
            color "#e2e8f0"
            xalign 0.5
            outlines [(1, "#000000", 0, 0)]

    ## Instrucción
    text "Haz clic en continuar para guardar tu tarjeta.":
        align (0.5, 0.85)
        size 18
        color "#cbd5e1"

    textbutton "Continuar":
        align (0.5, 0.92)
        action Return()
        text_size 20
        text_color "#ffffff"
        text_hover_color "#38bdf8"

