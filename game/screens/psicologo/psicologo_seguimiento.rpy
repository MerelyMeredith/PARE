## Ruta: game/screens/psicologo/psicologo_seguimiento.rpy
## Descripción: Permite al psicólogo registrar y revisar notas de seguimiento.

screen psicologo_seguimiento():
    tag psicologo
    modal True
    zorder 220
    default nota = ""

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
            text "Notas de seguimiento" size 32 bold True color "#ffffff"

            frame:
                xfill True
                padding (18, 14)
                background "#303030"
                vbox:
                    spacing 10
                    text "Nueva nota" size 22 bold True color "#e0e0e0"
                    frame:
                        xfill True
                        background "#414141"
                        padding (10, 8)
                        input:
                            value ScreenVariableInputValue("nota")
                            length 600
                            xfill True
                            color "#ffffff"
                    hbox:
                        spacing 12
                        textbutton "Guardar nota":
                            style "aura_pill_button"
                            text_style "aura_pill_button_text"
                            action [
                                Function(guardar_nota_psicologo, nota),
                                SetScreenVariable("nota", ""),
                            ]

            text "Notas guardadas" size 22 bold True color "#e0e0e0"
            viewport:
                ysize int(config.screen_height * 0.42)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 12
                    if not getattr(persistent, "notas_psicologo", None):
                        text "No hay notas registradas." size 18 italic True color "#bdbdbd"
                    for registro in persistent.notas_psicologo:
                        frame:
                            xfill True
                            padding (18, 14)
                            background "#303030"
                            vbox:
                                text "[registro['fecha']]" size 16 bold True color "#bdbdbd"
                                text "[registro['nota']]" size 18 color "#ffffff"

            hbox:
                spacing 12
                textbutton "Progreso":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    action Show("psicologo_progreso")
                textbutton "Sesiones":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    action Show("psicologo_sesiones")
                textbutton "Configuración":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    action Show("psicologo_configuracion")
                textbutton "Cerrar":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    action Show("psicologo_hub")
