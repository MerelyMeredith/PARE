## ============================================================================
## PARE | MINIJUEGO: RESPIRACIÓN EN CUADRO (4x4)
## ============================================================================
## Técnica enseñada por Ygritte en los videos de apoyo.
## Inhalar 4s → Sostener 4s → Exhalar 4s → Vacío 4s
## ============================================================================

screen breathing_4x4_screen(target_cycles=3):
    modal True
    zorder 100

    add Solid("#070d18")

    default breath_phase = 0          # 0: Inhala, 1: Sostén, 2: Exhala, 3: Vacío
    default breath_seconds_left = 4
    default breath_current_cycle = 1
    default breath_target_cycles = target_cycles

    timer 1.0 repeat True action Function(update_breath)

    vbox:
        align (0.5, 0.10)
        spacing 10

        text "RESPIRACIÓN EN CUADRO (4x4)":
            size 32
            bold True
            color COLOR_ACENTO
            xalign 0.5

        text "Guía de Geo: \"Apaga el estrés usando solo tu respiración.\"":
            size 18
            italic True
            color COLOR_TEXTO
            xalign 0.5

    # Visualizador central: cuadrado terapéutico
    frame:
        align (0.5, 0.45)
        xsize 420
        ysize 420
        background Solid(COLOR_SECUNDARIO)

        frame:
            align (0.5, 0.5)
            xsize 360
            ysize 360
            background Solid("#1e293b")
            at square_guide_glow

            vbox:
                align (0.5, 0.5)
                spacing 16

                text "[breath_phase_name(breath_phase)]":
                    size 24
                    bold True
                    color COLOR_ACENTO
                    xalign 0.5

                text "[breath_seconds_left]":
                    size 84
                    bold True
                    color COLOR_TEXTO
                    xalign 0.5

                text "segundos":
                    size 16
                    color "#94a3b8"
                    xalign 0.5

    # Instrucción inferior
    vbox:
        align (0.5, 0.80)
        spacing 8

        text "[breath_phase_desc(breath_phase)]":
            size 20
            color COLOR_TEXTO
            xalign 0.5

        text "Ciclo [breath_current_cycle] de [breath_target_cycles]":
            size 16
            color COLOR_ACENTO
            xalign 0.5

    # Botón de salida
    button:
        align (0.5, 0.94)
        xsize 360
        ysize 46
        background Solid(COLOR_SECUNDARIO)
        hover_background Solid("#334155")
        action [Function(finalizar_respiracion), Return()]
        text "Me siento más tranquilo (Continuar)":
            align (0.5, 0.5)
            size 15
            color COLOR_TEXTO


## ----------------------------------------------------------------------------
## Lógica en Python
## ----------------------------------------------------------------------------
init python:
    def breath_phase_name(p):
        names = {
            0: "1. INHALA",
            1: "2. SOSTÉN",
            2: "3. EXHALA",
            3: "4. VACÍO",
        }
        return names.get(p, "")

    def breath_phase_desc(p):
        descs = {
            0: "Sube por un lado del cuadrado, inhalando despacio por la nariz.",
            1: "Cruza por arriba, aguantando el aire con calma.",
            2: "Baja por el otro lado, soltando el aire por la boca.",
            3: "Cruza por abajo, quedándote sin aire... estás a salvo.",
        }
        return descs.get(p, "")

    target_cycles_breath = 3

    def update_breath():
        global breath_phase, breath_seconds_left
        global breath_current_cycle, breath_target_cycles

        breath_seconds_left -= 1

        if breath_seconds_left <= 0:
            breath_seconds_left = 4
            breath_phase = (breath_phase + 1) % 4

            if breath_phase == 0:
                breath_current_cycle += 1
                if breath_current_cycle > breath_target_cycles:
                    finalizar_respiracion()
                    renpy.return_statement()
                    return

    def finalizar_respiracion():
        global breath_exercise_completed
        breath_exercise_completed = True
        desbloquear_minijuego("respiracion_4x4")
        renpy.notify("Has completado la respiración 4x4.")


## ----------------------------------------------------------------------------
## Transformación del cuadrado guía
## ----------------------------------------------------------------------------
transform square_guide_glow:
    zoom 1.0 alpha 0.85
    easein 2.0 zoom 1.05 alpha 1.0
    easeout 2.0 zoom 1.0 alpha 0.85
    repeat
