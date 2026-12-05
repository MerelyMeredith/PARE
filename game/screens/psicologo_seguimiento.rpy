## Ruta: game/screens/psicologo_seguimiento.rpy
## Descripción: Permite al psicólogo registrar y revisar notas de seguimiento.

screen psicologo_seguimiento():
    tag psicologo
    modal True
    zorder 220
    add Solid("#eaf3f8")
    default nota = ""

    frame:
        pos (150, 70)
        xsize 1620
        ysize 940
        padding (40, 40)
        background "#ffffff"

        vbox:
            spacing 18
            text "Notas de seguimiento" size 34 bold True color "#16384f"

            frame:
                xfill True
                padding (20, 18)
                background "#edf6fa"
                vbox:
                    text "Nueva nota" size 22 bold True color "#24658a"
                    input:
                        value ScreenVariableInputValue("nota")
                        length 600
                        xfill True
                    hbox:
                        spacing 20
                        textbutton "Guardar nota":
                            action [
                                Function(guardar_nota_psicologo, nota),
                                SetScreenVariable("nota", ""),
                            ]

            text "Notas guardadas" size 22 bold True color "#24658a"
            viewport:
                ysize 540
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 12
                    if not getattr(persistent, "notas_psicologo", None):
                        text "No hay notas registradas." size 18 italic True color "#607d8b"
                    for registro in persistent.notas_psicologo:
                        frame:
                            xfill True
                            padding (18, 14)
                            background "#edf6fa"
                            vbox:
                                text "[registro['fecha']]" size 16 bold True color "#607d8b"
                                text "[registro['nota']]" size 18

            hbox:
                spacing 20
                textbutton "Progreso":
                    action Show("psicologo_progreso")
                textbutton "Sesiones":
                    action Show("psicologo_sesiones")
                textbutton "Configuracion":
                    action Show("psicologo_configuracion")
                textbutton "Cerrar":
                    action Hide("psicologo_seguimiento")
