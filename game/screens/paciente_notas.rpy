## Ruta: game/screens/paciente_notas.rpy
## Descripción: Permite al paciente escribir y consultar sus notas personales.

default persistent.notas_paciente = []

init python:
    from datetime import datetime

    def guardar_nota_paciente(nota):
        nota = nota.strip() if nota else ""
        if not nota:
            return
        if getattr(persistent, "notas_paciente", None) is None:
            persistent.notas_paciente = []
        persistent.notas_paciente.append({
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "nota": nota,
        })
        renpy.save_persistent()


screen paciente_notas():
    tag paciente
    modal True
    zorder 220
    add Solid("#f3f7fb")
    default nota = ""

    frame:
        pos (150, 70)
        xsize 1620
        ysize 940
        padding (40, 40)
        background "#ffffff"

        vbox:
            spacing 18
            text "Mis notas personales" size 34 bold True color "#16384f"
            text "Puedes escribir como te has sentido, tus avances o algo que quieras conversar." size 18 color "#607d8b"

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
                                Function(guardar_nota_paciente, nota),
                                SetScreenVariable("nota", ""),
                            ]

            text "Mis notas guardadas" size 22 bold True color "#24658a"
            viewport:
                ysize 480
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 12
                    if not getattr(persistent, "notas_paciente", None):
                        text "Aun no has escrito ninguna nota." size 18 italic True color "#607d8b"
                    for registro in persistent.notas_paciente:
                        frame:
                            xfill True
                            padding (18, 14)
                            background "#edf6fa"
                            vbox:
                                text "[registro['fecha']]" size 16 bold True color "#607d8b"
                                text "[registro['nota']]" size 18

            hbox:
                spacing 20
                textbutton "Cerrar":
                    action Hide("paciente_notas")
