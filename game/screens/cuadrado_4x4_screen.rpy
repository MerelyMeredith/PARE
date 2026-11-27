## ============================================================================
## PARE | MINIJUEGO: CUADRADO 4x4 (secuencia por tap)
## ============================================================================
## Avanza SOLO cuando el usuario da tap/click. Usa imágenes precargadas en
## memoria (IMAGENES_4X4) para evitar pausas al cambiar de frame.
## El botón de SALIR aparece únicamente si ya vio el video anteriormente.
## ============================================================================

screen cuadrado_4x4_screen():
    modal True
    zorder 100

    add Solid("#0b1120")

    ## Mostrar la imagen precargada actual (índice 0-17 = archivos 6-23)
    add IMAGENES_4X4[indice_4x4]

    ## Área clickeable grande sobre toda la pantalla para avanzar
    button:
        xfill True
        yfill True
        background None
        hover_background None
        action Function(avanzar_frame_4x4)

    ## Indicador de progreso (abajo)
    text "Paso [indice_4x4 + 1] de 18  ·  Da tap para continuar":
        align (0.5, 0.96)
        size 16
        color "#ffffff"

    ## Botón de salir/skip SOLO si ya vio el video
    if video_ya_visto():
        textbutton "Saltar minijuego":
            pos (30, 30)
            action [Function(finalizar_cuadrado), Return()]
            text_size 16
            text_color "#94a3b8"
            text_hover_color "#f87171"


init python:
    def avanzar_frame_4x4():
        """Avanza al siguiente frame precargado; al final, cierra la pantalla."""
        global indice_4x4
        if indice_4x4 < len(IMAGENES_4X4) - 1:
            indice_4x4 += 1
        else:
            ## Ya se mostró la última imagen: registrar y cerrar
            finalizar_cuadrado()
            renpy.return_statement()

    def finalizar_cuadrado():
        """Registra la finalización del minijuego (NO cierra la pantalla)."""
        desbloquear_minijuego("respiracion_4x4")
        renpy.notify("Respiración 4x4 completada")


## Variable de control (índice 0 = archivo 6.jpg)
default indice_4x4 = 0
