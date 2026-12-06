## Ruta: game/screens/psicologo/psicologo_progreso.rpy
## Descripción: Presenta el progreso y las respuestas del participante.

screen psicologo_progreso():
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
            spacing 14
            text "Progreso del participante" size 32 bold True color "#ffffff"

            hbox:
                spacing 20
                vbox:
                    xsize int(config.screen_width * 0.28)
                    spacing 10
                    text "Datos generales" size 22 bold True color "#d1d1d1"
                    text "Nombre: [persistent.nombre if persistent.nombre else 'Participante']" size 18 color "#ffffff"
                    text "Género: [persistent.genero if persistent.genero else 'neu']" size 18 color "#ffffff"
                    text "Fase alcanzada: [perfil_fase_actual]" size 18 color "#ffffff"

                vbox:
                    xsize int(config.screen_width * 0.28)
                    spacing 10
                    text "Indicadores" size 22 bold True color "#d1d1d1"
                    text "Asertividad: [perfil_puntuacion_asertividad]" size 18 color "#ffffff"
                    text "Amabilidad: [perfil_puntuacion_amabilidad]" size 18 color "#ffffff"
                    text "Evitación: [perfil_evitacion]" size 18 color "#ffffff"
                    text "Agresividad: [perfil_agresividad]" size 18 color "#ffffff"

            text "Respuestas registradas" size 22 bold True color "#d1d1d1"
            viewport:
                ysize int(config.screen_height * 0.48)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 10
                    for clave, valor in respuestas_para_psicologo():
                        frame:
                            xfill True
                            padding (18, 12)
                            background "#303030"
                            vbox:
                                text "[clave]" size 17 bold True color "#d1d1d1"
                                text "[valor]" size 18 color "#ffffff"

            hbox:
                spacing 12
                textbutton "Sesiones":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    action Show("psicologo_sesiones")
                textbutton "Seguimiento":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    action Show("psicologo_seguimiento")
                textbutton "Cerrar":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    action Show("psicologo_hub")
