## ============================================================================
## PARE | PANTALLA DE VIDEO: TÉCNICA 4x4
## ============================================================================
## Se muestra ANTES del minijuego para enseñar cómo se realiza.
## Al cerrarlo se marca como visto (persistente).
## ============================================================================

screen video_respiracion_screen():
    modal True
    zorder 100

    add Solid("#000000")

    ## Video (Movie displayable)
    add Movie("video/tecnica4x4.webm", size=(1920, 1080))

    ## Botón de cerrar: marca el video como visto al salir
    textbutton "Cerrar video":
        pos (1780, 30)
        action [Function(marcar_video_visto), Hide("video_respiracion_screen")]
        text_size 16
        text_color "#ffffff"
        text_hover_color "#38bdf8"
