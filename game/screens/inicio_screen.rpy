## ============================================================================
## PARE | PANTALLA DE INICIO (usa inicio.jpg de Recursos_graficos)
## ============================================================================

screen inicio_screen():
    modal True
    zorder 200

    add "bg inicio"

    ## Botón para entrar al menú (abajo centrado)
    textbutton "Comenzar":
        align (0.5, 0.93)
        text_size 24
        text_color "#ffffff"
        text_hover_color "#38bdf8"
        action [Hide("inicio_screen"), Jump("Menu")]
