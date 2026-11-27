## ============================================================================
## PARE | MINIJUEGOS TIPO HISTORIETA (VISUAL NOVEL)
## ============================================================================
## Minijuegos que se pueden hacer desde el submenú de Herramientas.
## Estilo "historieta": diálogos guiados con Geo + decisiones ligeras.
## Los videos de apoyo (Canva) se pueden integrar después en cada uno.
## ============================================================================

## ----------------------------------------------------------------------------
## FLUJO: VIDEO → MINIJUEGO CUADRADO 4x4
## ----------------------------------------------------------------------------
label ver_video_4x4:
    ## Reproduce el video de la técnica 4x4 y vuelve al selector
    $ renpy.movie_cutscene("video/tecnica4x4.webm")
    $ marcar_video_visto()
    call screen minigame_selector
    return

## Flujo desde el MENÚ DE MINIJUEGOS: vuelve al selector al terminar
label flujo_cuadrado_4x4:
    $ indice_4x4 = 0
    $ renpy.movie_cutscene("video/tecnica4x4.webm")
    $ marcar_video_visto()
    call screen cuadrado_4x4_screen
    ## Al terminar, volver al menú de minijuegos
    call screen minigame_selector
    return

## Flujo desde FASE 2: vuelve a la historia al terminar
label flujo_cuadrado_4x4_desde_fase:
    $ indice_4x4 = 0
    $ renpy.movie_cutscene("video/tecnica4x4.webm")
    $ marcar_video_visto()
    call screen cuadrado_4x4_screen
    return

## ----------------------------------------------------------------------------
## MINIJUEGO 1: TÉCNICA 5-4-3-2-1 (GROUNDING / ANCLAJE)
## ----------------------------------------------------------------------------
label minijuego_grounding:
    scene bg jardin with fade
    show geo at pos_cen_pop
    geo "Hola. Cuando sientas que el estrés te sobrepasa, puedes 'anclarte' al presente con la técnica 5-4-3-2-1."
    geo "Vamos a practicarla juntos. Nombra cada cosa que te pida, en tu mente o en voz alta."

    geo "Primero: 5 cosas que puedes VER a tu alrededor."
    $ renpy.input("Escribe 5 cosas que ves (separadas por coma):", default="", length=80)

    geo "Bien. Ahora 4 cosas que puedes TOCAR."
    $ renpy.input("Escribe 4 cosas que tocas:", default="", length=80)

    geo "3 cosas que puedes ESCUCHAR."
    $ renpy.input("Escribe 3 cosas que escuchas:", default="", length=80)

    geo "2 cosas que puedes OLER."
    $ renpy.input("Escribe 2 cosas que hueles:", default="", length=80)

    geo "Y 1 cosa que puedes SABOREAR."
    $ renpy.input("Escribe 1 cosa que saboreas:", default="", length=80)

    show geo at pos_cen_hop
    geo "¡Excelente! Ya estás de vuelta en el aquí y el ahora. Esta técnica la puedes usar en cualquier momento."

    $ desbloquear_minijuego("grounding_54321")

    menu:
        "Volver a Herramientas":
            $ renpy.hide_screen("minigame_selector")
            call screen minigame_selector
        "Repetir ejercicio":
            jump minijuego_grounding

## ----------------------------------------------------------------------------
## MINIJUEGO 2: URNA DE PENSAMIENTOS POSITIVOS
## ----------------------------------------------------------------------------
label minijuego_urna:
    scene bg salon_clases with fade
    show geo at pos_cen_pop
    geo "La urna de pensamientos positivos es un lugar para guardar frases que te ayuden en días difíciles."
    geo "Escribe tres frases valiosas sobre ti o sobre lo que has aprendido."

    $ frase_pos1 = renpy.input("Frase positiva 1:", default="", length=60)
    $ frase_pos2 = renpy.input("Frase positiva 2:", default="", length=60)
    $ frase_pos3 = renpy.input("Frase positiva 3:", default="", length=60)

    show geo at pos_cen_hop
    geo "Tus frases ya están guardadas en tu urna digital."
    geo "Puedes leerlas cuando lo necesites para recordar lo valioso que hay en ti."

    $ desbloquear_minijuego("urna_pensamientos")

    menu:
        "Volver a Herramientas":
            $ renpy.hide_screen("minigame_selector")
            call screen minigame_selector
        "Escribir otras frases":
            jump minijuego_urna
