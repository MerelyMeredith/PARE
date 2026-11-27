## ============================================================================
## PARE | MENÚ PRINCIPAL (usa menu.jpg de Recursos_graficos)
## ============================================================================
## Botones transparentes sobre los botones dibujados + botón 07 adicional.
## ============================================================================

screen menu_principal_screen():
    tag menu
    modal True
    zorder 100

    add "bg menu"

    ## PERFIL
    button:
        pos (200, 530)
        xsize 570
        ysize 90
        background None
        hover_background Solid("#ffffff22")
        action Show("profile_screen")

    ## Mini juegos
    button:
        pos (200, 700)
        xsize 570
        ysize 190
        background None
        hover_background Solid("#ffffff22")
        action Show("minigame_selector")

    ## Fases numeradas (grid 2x3 dibujado)
    button:
        pos (1230, 350)
        xsize 170
        ysize 90
        background None
        hover_background Solid("#ffffff33")
        action Jump("Fase1")

    button:
        pos (1470, 350)
        xsize 170
        ysize 90
        background None
        hover_background Solid("#ffffff33")
        action Jump("Fase2")

    button:
        pos (1230, 510)
        xsize 170
        ysize 90
        background None
        hover_background Solid("#ffffff33")
        action Jump("Fase3")

    button:
        pos (1470, 510)
        xsize 170
        ysize 90
        background None
        hover_background Solid("#ffffff33")
        action Jump("Fase4")

    button:
        pos (1230, 670)
        xsize 170
        ysize 90
        background None
        hover_background Solid("#ffffff33")
        action Jump("Fase5")

    button:
        pos (1470, 670)
        xsize 170
        ysize 90
        background None
        hover_background Solid("#ffffff33")
        action Jump("Fase6")

    ## Fase 7 (botón adicional abajo del grid)
    textbutton "07":
        pos (1350, 800)
        xsize 170
        ysize 70
        background "#7aa5c4"
        hover_background "#38bdf8"
        text_size 24
        text_bold True
        text_color "#0b2536"
        action Jump("Fase7")

    ## Salir
    textbutton "Salir":
        pos (1790, 1020)
        text_size 16
        text_color "#64748b"
        text_hover_color "#f87171"
        action Quit(confirm=True)
