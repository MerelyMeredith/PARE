## Ruta: game/screens/psicologo_progreso.rpy
## Descripción: Presenta el progreso y las respuestas del participante.

screen psicologo_progreso():
    tag psicologo
    modal True
    zorder 220
    add Solid("#eaf3f8")

    frame:
        pos (80, 60)
        xsize 1760
        ysize 960
        padding (40, 40)
        background "#ffffff"

        vbox:
            spacing 20
            text "Progreso del participante" size 34 bold True color "#16384f"

            hbox:
                spacing 30
                vbox:
                    xsize 760
                    spacing 12
                    text "Datos generales" size 24 bold True color "#24658a"
                    text "Nombre: [perfil_nombre if perfil_nombre else 'Participante']" size 20
                    text "Genero: [perfil_genero]" size 20
                    text "Fase alcanzada: [perfil_fase_actual]" size 20

                vbox:
                    xsize 760
                    spacing 12
                    text "Indicadores" size 24 bold True color "#24658a"
                    text "Asertividad: [perfil_puntuacion_asertividad]" size 20
                    text "Amabilidad: [perfil_puntuacion_amabilidad]" size 20
                    text "Evitacion: [perfil_evitacion]" size 20
                    text "Agresividad: [perfil_agresividad]" size 20

            text "Respuestas registradas" size 24 bold True color "#24658a"
            viewport:
                ysize 480
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 10
                    for clave, valor in respuestas_para_psicologo():
                        frame:
                            xfill True
                            padding (18, 12)
                            background "#edf6fa"
                            vbox:
                                text "[clave]" size 17 bold True color "#16384f"
                                text "[valor]" size 18

            hbox:
                spacing 20
                textbutton "Sesiones":
                    action Show("psicologo_sesiones")
                textbutton "Seguimiento":
                    action Show("psicologo_seguimiento")
                textbutton "Cerrar":
                    action Hide("psicologo_progreso")
