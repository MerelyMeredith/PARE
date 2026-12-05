## Ruta: game/screens/herramientas_paciente.rpy
## Descripción: Pantalla provisional de acceso a futuras herramientas del paciente.

screen herramientas_paciente():
    tag herramientas
    modal True
    zorder 220
    add Solid("#eef4f7")

    frame:
        align (0.5, 0.5)
        xsize 900
        ysize 360
        padding (40, 40)
        background "#ffffff"

        vbox:
            spacing 24
            text "Herramientas" size 34 bold True color "#16384f"
            text "Este módulo estará disponible próximamente." size 22 color "#607d8b"
            textbutton "Cerrar":
                action Hide("herramientas_paciente")
