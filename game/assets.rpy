## Declaraciones de imágenes y transformaciones de personajes y escenarios.

## Los sprites ocupan un lienzo 1920x1080; Crop conserva solo la figura.
image geo = Transform(im.Crop("images/characters/geo/geo_neutral.png", 260, 100, 570, 880), zoom=1)
image geo neutral = Transform(im.Crop("images/characters/geo/geo_neutral.png", 260, 200, 570, 880), zoom=1)
image geo alentador = Transform(im.Crop("images/characters/geo/geo_alentador.png", 260, 200, 570, 880), zoom=1)
image geo explicativo = Transform(im.Crop("images/characters/geo/geo_explicativo.png", 260, 200, 570, 880), zoom=1)
image geo sonriendo = Transform(im.Crop("images/characters/geo/geo_sonriendo.png", 260, 200, 570, 880), zoom=1)

image david = Transform(im.Crop("images/characters/david/david_alegre.png", 230, 200, 460, 880), zoom=1)
image david alegre = Transform(im.Crop("images/characters/david/david_alegre.png", 230, 200, 460, 880), zoom=1)
image david aliviado = Transform(im.Crop("images/characters/david/david_aliviado.png", 230, 200, 460, 880), zoom=1)
image david preocupado = Transform(im.Crop("images/characters/david/david_preocupado.png", 230, 200, 460, 880), zoom=1)
image david sorprendido = Transform(im.Crop("images/characters/david/david_sorprendido.png", 230, 200, 460, 880), zoom=1)

image protagonista = Transform(im.Crop("images/characters/ygritte/ygritte_calmada.png", 180, 200, 565, 880), zoom=1)
image protagonista calmada = Transform(im.Crop("images/characters/ygritte/ygritte_calmada.png", 180, 200, 565, 880), zoom=1)
image protagonista concentrada = Transform(im.Crop("images/characters/ygritte/ygritte_concentrada.png", 180, 200, 565, 880), zoom=1)
image protagonista empatica = Transform(im.Crop("images/characters/ygritte/ygritte_empatica.png", 180, 200, 565, 880), zoom=1)
image protagonista energica = Transform(im.Crop("images/characters/ygritte/ygritte_energica.png", 180, 200, 565, 880), zoom=1)
image protagonista sonriendo = Transform(im.Crop("images/characters/ygritte/ygritte_sonriendo.png", 180, 200, 565, 880), zoom=1)

image side geo = Transform("geo", zoom=1)
image side david = Transform("david", zoom=1)

## Fondos activos; se reutiliza el exterior cuando no hay un recurso específico.
image bg calle = Transform("images/backgrounds/patio_escuela.png", zoom=5, nearest=True)
image bg escuela = Transform("images/backgrounds/patio_escuela.png", zoom=5, nearest=True)
image bg patio = Transform("images/backgrounds/Patio_PAC.png", zoom=5, nearest=True)
image bg salon = Transform("images/backgrounds/salon_clases.png", zoom=5, nearest=True)
image bg salon_tutorial = Transform("images/backgrounds/salon_clases_pointandclick.png", zoom=5, nearest=True)
image bg pizarron = Transform("images/backgrounds/salon_clases.png", zoom=5, nearest=True)
image bg jardin = Transform("images/backgrounds/patio_escuela.png", zoom=5, nearest=True)
image bg patio_escuela = Transform("images/backgrounds/patio_escuela.png", zoom=5, nearest=True)
image bg salon_clases = Transform("images/backgrounds/salon_clases.png", zoom=5, nearest=True)
image bg consultorio = Transform("images/backgrounds/Consultorio.png", zoom=5, nearest=True)
image bg menu_principal = "images/backgrounds/menu_principal.jpg"
image bg inicio = "images/backgrounds/inicio.png.png"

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
