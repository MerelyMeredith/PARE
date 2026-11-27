## ============================================================================
## PARE | DEMOSTRACIÓN DE BOTONES CÁPSULA GENERADOS POR REN'PY
## ============================================================================
## Botones tipo cápsula: azul celeste, borde azul oscuro, número blanco
## con sombra desplazada abajo-derecha (efecto de relieve).
## ============================================================================

## ----------------------------------------------------------------------------
## Estilos
## ----------------------------------------------------------------------------
style demo_capsula is button:
    background Frame("gui/button/demo/capsula_idle.png", 35, 35)
    hover_background Frame("gui/button/demo/capsula_hover.png", 35, 35)
    xsize 320
    ysize 70

style demo_capsula_text is button_text:
    size 26
    bold True
    color "#ffffff"
    outlines [(2, "#2d5a7b", 2, 2)]   # sombra: (grosor, color, x, y)

style demo_capsula_fase is button:
    background Frame("gui/button/demo/capsula_fase_idle.png", 35, 35)
    hover_background Frame("gui/button/demo/capsula_fase_hover.png", 35, 35)
    xsize 170
    ysize 70

style demo_capsula_fase_text is button_text:
    size 24
    bold True
    color "#ffffff"
    outlines [(2, "#2d5a7b", 2, 2)]

style demo_capsula_hotspot is button:
    background Frame("gui/button/demo/capsula_hotspot_idle.png", 27, 27)
    hover_background Frame("gui/button/demo/capsula_hotspot_hover.png", 27, 27)
    xsize 180
    ysize 54

style demo_capsula_hotspot_text is button_text:
    size 16
    bold True
    color "#ffffff"
    outlines [(2, "#2d5a7b", 2, 2)]

## ----------------------------------------------------------------------------
## Pantalla
## ----------------------------------------------------------------------------
screen demo_botones_screen():
    modal True
    zorder 100

    add Solid("#0b1120")

    text "BOTONES CÁPSULA GENERADOS POR REN'PY":
        size 32
        bold True
        color "#38bdf8"
        align (0.5, 0.06)

    text "Azul celeste · Borde azul oscuro · Texto blanco con sombra":
        size 16
        color "#94a3b8"
        align (0.5, 0.11)

    ## --- TIPO 1: principales ---
    text "TIPO 1 - Botón principal (320x70)":
        pos (120, 190)
        size 16
        color "#f1f5f9"

    button:
        style "demo_capsula"
        pos (120, 225)
        action Notify("Comenzar")
        text "Comenzar":
            style "demo_capsula_text"
            align (0.5, 0.5)

    button:
        style "demo_capsula"
        pos (480, 225)
        action Notify("Mi Perfil")
        text "Mi Perfil":
            style "demo_capsula_text"
            align (0.5, 0.5)

    button:
        style "demo_capsula"
        pos (840, 225)
        action Notify("Mini juegos")
        text "Mini juegos":
            style "demo_capsula_text"
            align (0.5, 0.5)

    ## --- TIPO 2: fases ---
    text "TIPO 2 - Fase numerada (170x70)":
        pos (120, 350)
        size 16
        color "#f1f5f9"

    hbox:
        pos (120, 385)
        spacing 15
        for n in ["01", "02", "03", "04", "05", "06", "07"]:
            button:
                style "demo_capsula_fase"
                action Notify("Fase " + n)
                text n:
                    style "demo_capsula_fase_text"
                    align (0.5, 0.5)

    ## --- TIPO 3: hotspot ---
    text "TIPO 3 - Hotspot 'Toca aquí' (180x54)":
        pos (120, 500)
        size 16
        color "#f1f5f9"

    button:
        style "demo_capsula_hotspot"
        pos (120, 535)
        action Notify("Puerta")
        text "Toca aquí":
            style "demo_capsula_hotspot_text"
            align (0.5, 0.5)

    button:
        style "demo_capsula_hotspot"
        pos (340, 535)
        action Notify("Pupitre")
        text "Toca aquí":
            style "demo_capsula_hotspot_text"
            align (0.5, 0.5)

    ## --- TIPO 4: textbutton ---
    text "TIPO 4 - Textbutton simple (16px, hover azul oscuro)":
        pos (120, 650)
        size 16
        color "#f1f5f9"

    hbox:
        pos (120, 685)
        spacing 30
        textbutton "Cerrar":
            action Notify("Cerrar")
            text_size 16
            text_color "#ffffff"
            text_hover_color "#38bdf8"
        textbutton "Exportar":
            action Notify("Exportar")
            text_size 16
            text_color "#ffffff"
            text_hover_color "#38bdf8"
        textbutton "Volver":
            action Notify("Volver")
            text_size 16
            text_color "#ffffff"
            text_hover_color "#38bdf8"

    textbutton "← Volver al menú":
        pos (1500, 980)
        text_size 18
        text_color "#f87171"
        text_hover_color "#fca5a5"
        action Return()
