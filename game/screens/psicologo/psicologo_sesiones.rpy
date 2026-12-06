## Ruta: game/screens/psicologo/psicologo_sesiones.rpy
## Descripción: Muestra el estado de cada sesión del participante.

screen psicologo_sesiones():
    tag psicologo
    modal True
    zorder 220
    use aura_window_base("PSICÓLOGO", "bg consultorio")

    frame:
        xpos int(config.screen_width * 0.35)
        ypos int(config.screen_height * 0.04)
        xsize int(config.screen_width * 0.62)
        ysize int(config.screen_height * 0.92)
        padding (28, 24)
        background "#202020"

        vbox:
            spacing 16
            text "Historial de sesiones" size 32 bold True color "#ffffff"

            viewport:
                ysize int(config.screen_height * 0.64)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 14
                    for clave in SESIONES_PARE:
                        frame:
                            xfill True
                            padding (18, 14)
                            background "#303030"
                            hbox:
                                spacing 18
                                vbox:
                                    xsize int(config.screen_width * 0.36)
                                    text "[clave.upper()]  [nombre_sesion_psicologo(clave)]" size 20 bold True color "#ffffff"
                                    text "Estado: [estado_sesion(clave)]" size 17 color "#d1d1d1"
                                if estado_sesion(clave) == "Completada":
                                    text "Completada" size 18 bold True color "#a8d5a2"
                                elif estado_sesion(clave) == "En curso":
                                    text "En curso" size 18 bold True color "#f2cb72"
                                else:
                                    text "Pendiente" size 18 color "#bdbdbd"

            hbox:
                spacing 12
                textbutton "Progreso":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    action Show("psicologo_progreso")
                textbutton "Seguimiento":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    action Show("psicologo_seguimiento")
                textbutton "Cerrar":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    action Show("psicologo_hub")
