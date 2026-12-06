## Ruta: game/screens/psicologo/psicologo_hub.rpy
## Descripción: Reúne los accesos a las ventanas del módulo del psicólogo.
## Aún no está enlazada al menú principal.

screen psicologo_hub():
    tag psicologo
    modal True
    zorder 220
    use aura_window_base("PSICÓLOGO", "bg consultorio")

    frame:
        xpos int(config.screen_width * 0.35)
        ypos int(config.screen_height * 0.14)
        xsize int(config.screen_width * 0.62)
        ysize int(config.screen_height * 0.72)
        padding (45, 40)
        background "#202020"

        vbox:
            xalign 0.5
            yalign 0.5
            xsize int(config.screen_width * 0.48)
            spacing 20
            text "Módulo del psicólogo" size 34 bold True color "#ffffff" xalign 0.5

            textbutton "Progreso":
                style "aura_pill_button"
                text_style "aura_pill_button_text"
                xfill True
                action Show("psicologo_progreso")
            textbutton "Historial de sesiones":
                style "aura_pill_button"
                text_style "aura_pill_button_text"
                xfill True
                action Show("psicologo_sesiones")
            textbutton "Notas de seguimiento":
                style "aura_pill_button"
                text_style "aura_pill_button_text"
                xfill True
                action Show("psicologo_seguimiento")
            textbutton "Configuracion":
                style "aura_pill_button"
                text_style "aura_pill_button_text"
                xfill True
                action Show("psicologo_configuracion")
            textbutton "Cerrar":
                style "aura_pill_button"
                text_style "aura_pill_button_text"
                xfill True
                action Hide("psicologo_hub")
