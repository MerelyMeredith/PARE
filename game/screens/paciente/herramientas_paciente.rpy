## Ruta: game/screens/paciente/herramientas_paciente.rpy
## Descripción: Pantalla provisional de acceso a futuras herramientas del paciente.

screen herramientas_paciente():
    tag herramientas
    modal True
    zorder 220
    add "bg salon"
    use aura_window_base("PARTICIPANTE", Solid("#00000000"))

    frame:
        xpos int(config.screen_width * 0.35)
        ypos int(config.screen_height * 0.3)
        xsize int(config.screen_width * 0.62)
        ysize int(config.screen_height * 0.4)
        padding (40, 40)
        background "#202020"

        vbox:
            spacing 24
            xalign 0.5
            yalign 0.5
            text "Herramientas" size 34 bold True color "#ffffff"
            text "Este módulo estará disponible próximamente." size 22 color "#bdbdbd"
            textbutton "Cerrar":
                style "aura_pill_button"
                text_style "aura_pill_button_text"
                action Hide("herramientas_paciente")
