## Ruta: game/screens/menu_principal_screen.rpy
## Descripción: Presenta el menú principal y los accesos a sesiones del paciente.

default psicologo_logo_taps = 0
default psicologo_logo_last_tap = 0.0

init python:
    import time

    def registrar_tap_logo_aura():
        ahora = time.monotonic()
        if ahora - store.psicologo_logo_last_tap > 2.5:
            store.psicologo_logo_taps = 0

        store.psicologo_logo_last_tap = ahora
        store.psicologo_logo_taps += 1

        if store.psicologo_logo_taps == 3:
            store.psicologo_logo_taps = 0
            renpy.show_screen("psicologo_hub")


screen menu_principal_screen():
    tag menu
    modal True
    zorder 100

    add Solid("#000000")

    frame:
        xpos 0
        ypos 0
        xsize int(config.screen_width * 0.32)
        ysize config.screen_height
        background "#292929"

    text "AURA+":
        xpos int(config.screen_width * 0.055)
        ypos int(config.screen_height * 0.25)
        xsize int(config.screen_width * 0.23)
        text_align 0.5
        font "fonts/comicz.ttf"
        size int(config.screen_height * 0.105)
        color "#ffffff"

    button:
        xpos int(config.screen_width * 0.055)
        ypos int(config.screen_height * 0.25)
        xsize int(config.screen_width * 0.23)
        ysize int(config.screen_height * 0.12)
        background None
        action Function(registrar_tap_logo_aura)

    textbutton "PERFIL":
        xpos int(config.screen_width * 0.022)
        ypos int(config.screen_height * 0.51)
        xsize int(config.screen_width * 0.275)
        ysize int(config.screen_height * 0.12)
        background AlphaMask(Solid("#a0a0a0"), Frame("gui/button/choice_idle_background.png", gui.choice_button_borders))
        hover_background AlphaMask(Solid("#c1c1c1"), Frame("gui/button/choice_idle_background.png", gui.choice_button_borders))
        text_size int(config.screen_height * 0.025)
        text_color "#202020"
        text_hover_color "#111111"
        action Show("perfil_paciente")

    textbutton "HERRAMIENTAS":
        xpos int(config.screen_width * 0.022)
        ypos int(config.screen_height * 0.66)
        xsize int(config.screen_width * 0.275)
        ysize int(config.screen_height * 0.12)
        background AlphaMask(Solid("#a0a0a0"), Frame("gui/button/choice_idle_background.png", gui.choice_button_borders))
        hover_background AlphaMask(Solid("#c1c1c1"), Frame("gui/button/choice_idle_background.png", gui.choice_button_borders))
        text_size int(config.screen_height * 0.025)
        text_color "#202020"
        text_hover_color "#111111"
        action Show("herramientas_paciente")

    textbutton "SALIR":
        xpos 0
        ypos int(config.screen_height * 0.90)
        xsize int(config.screen_width * 0.085)
        ysize int(config.screen_height * 0.075)
        background AlphaMask(Solid("#a0a0a0"), Frame("gui/button/choice_idle_background.png", gui.choice_button_borders))
        hover_background AlphaMask(Solid("#c1c1c1"), Frame("gui/button/choice_idle_background.png", gui.choice_button_borders))
        text_size int(config.screen_height * 0.02)
        text_color "#202020"
        text_hover_color "#111111"
        action Quit(confirm=True)

    for index, clave in enumerate(SESIONES_PARE):
        $ x = int(config.screen_width * (0.40 + index * 0.04))
        $ y = int(config.screen_height * (0.25 + index * 0.105))

        textbutton "[clave.upper()]":
            xpos x
            ypos y
            xsize int(config.screen_width * 0.30)
            ysize int(config.screen_height * 0.082)
            background AlphaMask(Solid("#999999"), Frame("gui/button/choice_idle_background.png", gui.choice_button_borders))
            hover_background AlphaMask(Solid("#c1c1c1"), Frame("gui/button/choice_idle_background.png", gui.choice_button_borders))
            text_size int(config.screen_height * 0.024)
            text_color "#202020"
            text_hover_color "#111111"
            text_xalign 0.08
            action [SetVariable("sesion_a_cargar", clave), Jump("cargar_sesion")]
