## Ruta: game/screens/compartido/tema.rpy
## Descripción: Comparte el fondo, panel lateral y botones del tema AURA+.

style aura_pill_button is button:
    background AlphaMask(Solid("#a0a0a0"), Frame("gui/button/choice_idle_background.png", gui.choice_button_borders))
    hover_background AlphaMask(Solid("#c1c1c1"), Frame("gui/button/choice_idle_background.png", gui.choice_button_borders))
    padding (24, 12) 
    xminimum 170 
    yminimum 56 

style aura_pill_button_text is button_text:
    size 20
    color "#202020"
    hover_color "#111111"

screen aura_window_base(rol, fondo=None):
    if fondo is None:
        add Solid("#ffffff4c") 
    else:
        add fondo 

    frame:
        xpos 0
        ypos 0
        xsize int(config.screen_width * 0.32)
        ysize config.screen_height
        background "#ffffff80"

    text "AURA+":
        xpos int(config.screen_width * 0.055)
        ypos int(config.screen_height * 0.22)
        xsize int(config.screen_width * 0.23)
        text_align 0.5
        font "fonts/comicz.ttf"
        size int(config.screen_height * 0.09)
        color "#ffffff"

    text rol:
        xpos int(config.screen_width * 0.04)
        ypos int(config.screen_height * 0.42)
        xsize int(config.screen_width * 0.24)
        text_align 0.5
        size int(config.screen_height * 0.026)
        bold True
        color "#404040"
