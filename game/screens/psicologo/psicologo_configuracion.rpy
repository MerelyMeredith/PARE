## Ruta: game/screens/psicologo/psicologo_configuracion.rpy
## Descripción: Permite guardar el nombre y la institución del psicólogo.

screen psicologo_configuracion():
    tag psicologo
    modal True
    zorder 220
    default nombre_profesional = persistent.psicologo_nombre
    default institucion = persistent.psicologo_institucion

    use aura_window_base("PSICÓLOGO", "bg consultorio")

    frame:
        xpos int(config.screen_width * 0.35)
        ypos int(config.screen_height * 0.14)
        xsize int(config.screen_width * 0.62)
        ysize int(config.screen_height * 0.72)
        padding (35, 30)
        background "#202020"

        vbox:
            spacing 16
            text "Configuración del psicólogo" size 32 bold True color "#ffffff"

            text "Nombre profesional" size 20 bold True color "#d1d1d1"
            frame:
                xfill True
                background "#414141"
                padding (10, 8)
                input:
                    value ScreenVariableInputValue("nombre_profesional")
                    length 120
                    xfill True
                    color "#ffffff"

            text "Institución" size 20 bold True color "#d1d1d1"
            frame:
                xfill True
                background "#414141"
                padding (10, 8)
                input:
                    value ScreenVariableInputValue("institucion")
                    length 160
                    xfill True
                    color "#ffffff"

            hbox:
                spacing 10
                textbutton "Guardar":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    action [
                        SetField(persistent, "psicologo_nombre", nombre_profesional),
                        SetField(persistent, "psicologo_institucion", institucion),
                        Function(renpy.save_persistent),
                        Notify("Configuracion guardada"),
                    ]
                textbutton "Progreso":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    action Show("psicologo_progreso")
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
                    action Hide("psicologo_configuracion")
