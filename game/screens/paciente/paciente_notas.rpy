## Ruta: game/screens/paciente/paciente_notas.rpy
## Descripción: Permite al paciente escribir y consultar sus notas personales.

init python:
    from datetime import datetime

    MAX_CARACTERES_NOTA_PACIENTE = 50
    MAX_NOTAS_PACIENTE = 10

    def guardar_nota_paciente(nota):
        nota = nota.strip() if nota else ""
        if not nota:
            return

        if len(nota) > MAX_CARACTERES_NOTA_PACIENTE:
            renpy.notify("La nota no puede superar 50 caracteres.")
            return

        if getattr(persistent, "notas_paciente", None) is None:
            persistent.notas_paciente = []

        if len(persistent.notas_paciente) >= MAX_NOTAS_PACIENTE:
            renpy.notify("Ya tienes 10 notas. Elimina una para guardar otra.")
            return

        persistent.notas_paciente.append({
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "nota": nota,
        })
        renpy.save_persistent()

    def eliminar_nota_paciente(indice):
        notas = getattr(persistent, "notas_paciente", None)
        if notas is None or indice < 0 or indice >= len(notas):
            return
        del notas[indice]
        renpy.save_persistent()


screen paciente_notas():
    tag paciente
    modal True
    zorder 220
    default nota = ""

    use aura_window_base("PARTICIPANTE")

    $ notas_paciente = getattr(persistent, "notas_paciente", None) or []
    $ total_notas = len(notas_paciente)

    frame:
        xpos int(config.screen_width * 0.35)
        ypos int(config.screen_height * 0.04)
        xsize int(config.screen_width * 0.62)
        ysize int(config.screen_height * 0.92)
        padding (30, 24)
        background "#202020"

        vbox:
            spacing 14
            text "Mis notas personales" size 32 bold True color "#ffffff"
            text "Puedes escribir cómo te has sentido, tus avances o algo que quieras conversar." size 18 color "#bdbdbd"

            frame:
                xfill True
                padding (18, 14)
                background "#303030"
                vbox:
                    spacing 12
                    text "Nueva nota" size 22 bold True color "#e0e0e0"
                    frame:
                        xfill True
                        background "#414141"
                        padding (10, 8)
                        input:
                            value ScreenVariableInputValue("nota")
                            length MAX_CARACTERES_NOTA_PACIENTE
                            xfill True
                            color "#ffffff"
                    text "[len(nota)]/[MAX_CARACTERES_NOTA_PACIENTE] caracteres · [total_notas]/[MAX_NOTAS_PACIENTE] notas" size 16 color "#bdbdbd"
                    if total_notas >= MAX_NOTAS_PACIENTE:
                        text "Has alcanzado el máximo. Elimina una nota para guardar otra." size 16 color "#e0b36a"
                    hbox:
                        spacing 12
                        textbutton "Guardar nota":
                            style "aura_pill_button"
                            text_style "aura_pill_button_text"
                            sensitive total_notas < MAX_NOTAS_PACIENTE
                            action [
                                Function(guardar_nota_paciente, nota),
                                SetScreenVariable("nota", ""),
                            ]

            text "Mis notas guardadas" size 22 bold True color "#e0e0e0"
            viewport:
                ysize int(config.screen_height * 0.45)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 12
                    if not notas_paciente:
                        text "Aún no has escrito ninguna nota." size 18 italic True color "#bdbdbd"
                    for indice, registro in enumerate(notas_paciente):
                        frame:
                            xfill True
                            padding (18, 14)
                            background "#303030"
                            vbox:
                                hbox:
                                    xfill True
                                    text "[registro['fecha']]" size 16 bold True color "#bdbdbd"
                                    textbutton "Eliminar":
                                        style "aura_pill_button"
                                        text_style "aura_pill_button_text"
                                        action Confirm(
                                            "¿Quieres eliminar esta nota?",
                                            Function(eliminar_nota_paciente, indice),
                                        )
                                text "[registro['nota']]" size 18 color "#ffffff"

            hbox:
                spacing 20
                textbutton "Cerrar":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    action Hide("paciente_notas")
