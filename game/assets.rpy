## Declaraciones de imágenes y transformaciones de personajes y escenarios.

## Los sprites ocupan un lienzo 1920x1080; Crop conserva solo la figura.
image geo = Transform(im.Crop("gui/characters/geo/geo_neutral.png", 260, 200, 570, 880), zoom=0.8)
image geo neutral = Transform(im.Crop("gui/characters/geo/geo_neutral.png", 260, 200, 570, 880), zoom=0.8)
image geo alentador = Transform(im.Crop("gui/characters/geo/geo_alentador.png", 260, 200, 570, 880), zoom=0.8)
image geo explicativo = Transform(im.Crop("gui/characters/geo/geo_explicativo.png", 260, 200, 570, 880), zoom=0.8)
image geo sonriendo = Transform(im.Crop("gui/characters/geo/geo_sonriendo.png", 260, 200, 570, 880), zoom=0.8)

image david = Transform(im.Crop("gui/characters/david/david_alegre.png", 230, 200, 460, 880), zoom=0.8)
image david alegre = Transform(im.Crop("gui/characters/david/david_alegre.png", 230, 200, 460, 880), zoom=0.8)
image david aliviado = Transform(im.Crop("gui/characters/david/david_aliviado.png", 230, 200, 460, 880), zoom=0.8)
image david preocupado = Transform(im.Crop("gui/characters/david/david_preocupado.png", 230, 200, 460, 880), zoom=0.8)
image david sorprendido = Transform(im.Crop("gui/characters/david/david_sorprendido.png", 230, 200, 460, 880), zoom=0.8)

image protagonista = Transform(im.Crop("gui/characters/ygritte/ygritte_calmada.png", 180, 200, 565, 880), zoom=0.8)
image protagonista calmada = Transform(im.Crop("gui/characters/ygritte/ygritte_calmada.png", 180, 200, 565, 880), zoom=0.8)
image protagonista concentrada = Transform(im.Crop("gui/characters/ygritte/ygritte_concentrada.png", 180, 200, 565, 880), zoom=0.8)
image protagonista empatica = Transform(im.Crop("gui/characters/ygritte/ygritte_empatica.png", 180, 200, 565, 880), zoom=0.8)
image protagonista energica = Transform(im.Crop("gui/characters/ygritte/ygritte_energica.png", 180, 200, 565, 880), zoom=0.8)
image protagonista sonriendo = Transform(im.Crop("gui/characters/ygritte/ygritte_sonriendo.png", 180, 200, 565, 880), zoom=0.8)

image side geo = Transform("geo", zoom=0.7)
image side david = Transform("david", zoom=0.7)

## Fondos activos; se reutiliza el exterior cuando no hay un recurso específico.
image bg calle = im.Scale("gui/backgrounds/patio_escuela.png", 1920, 1080)
image bg escuela = im.Scale("gui/backgrounds/patio_escuela.png", 1920, 1080)
image bg patio = im.Scale("gui/backgrounds/Patio_PAC.png", 1920, 1080)
image bg salon = im.Scale("gui/backgrounds/salon_clases.png", 1920, 1080)
image bg salon_tutorial = im.Scale("gui/backgrounds/salon_clases_pointandclick.png", 1920, 1080)
image bg pizarron = im.Scale("gui/backgrounds/salon_clases.png", 1920, 1080)
image bg jardin = im.Scale("gui/backgrounds/patio_escuela.png", 1920, 1080)
image bg patio_escuela = im.Scale("gui/backgrounds/patio_escuela.png", 1920, 1080)
image bg salon_clases = im.Scale("gui/backgrounds/salon_clases.png", 1920, 1080)
image bg consultorio = im.Scale("gui/backgrounds/Consultorio.png", 1920, 1080)
image bg menu_principal = "gui/backgrounds/menu_principal.jpg"
image bg inicio = "gui/backgrounds/inicio.png.png"

transform pos_cen_pop:
    pos (720, 220) zoom 0.8 alpha 0.0
    easein 0.15 zoom 1.0 alpha 1.0

transform pos_cen_hop:
    pos (720, 220)
    easein 0.12 yoffset -30
    easeout 0.12 yoffset 0
    easein 0.08 yoffset -10
    easeout 0.08 yoffset 0

transform pos_cen:
    pos (720, 220)

transform pos_der_hop:
    pos (1240, 220)
    easein 0.12 yoffset -30
    easeout 0.12 yoffset 0
    easein 0.08 yoffset -10
    easeout 0.08 yoffset 0

transform pos_der:
    pos (1240, 220)

transform pop_in:
    zoom 0.8 alpha 0.0
    easein 0.15 zoom 1.0 alpha 1.0

transform hop:
    easein 0.12 yoffset -30
    easeout 0.12 yoffset 0
    easein 0.08 yoffset -10
    easeout 0.08 yoffset 0
