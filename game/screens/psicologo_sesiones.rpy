## Ruta: game/screens/psicologo_sesiones.rpy
## Descripción: Muestra el estado de cada sesión del participante.

screen psicologo_sesiones():
    tag psicologo
    modal True
    zorder 220
    add Solid("#eaf3f8")

    frame:
        pos (120, 80)
        xsize 1680
        ysize 920
        padding (40, 40)
        background "#ffffff"

        vbox:
            spacing 24
            text "Historial de sesiones" size 34 bold True color "#16384f"

            viewport:
                ysize 690
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 14
                    for clave in SESIONES_PARE:
                        frame:
                            xfill True
                            padding (22, 18)
                            background "#edf6fa"
                            hbox:
                                spacing 30
                                vbox:
                                    xsize 1050
                                    text "[clave.upper()]  [nombre_sesion_psicologo(clave)]" size 21 bold True
                                    text "Estado: [estado_sesion(clave)]" size 18
                                if estado_sesion(clave) == "Completada":
                                    text "Completada" size 18 bold True color "#2f7d32"
                                elif estado_sesion(clave) == "En curso":
                                    text "En curso" size 18 bold True color "#a86e00"
                                else:
                                    text "Pendiente" size 18 color "#607d8b"

            hbox:
                spacing 20
                textbutton "Progreso":
                    action Show("psicologo_progreso")
                textbutton "Seguimiento":
                    action Show("psicologo_seguimiento")
                textbutton "Cerrar":
                    action Hide("psicologo_sesiones")
