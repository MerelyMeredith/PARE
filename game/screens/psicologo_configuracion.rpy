## Ruta: game/screens/psicologo_configuracion.rpy
## Descripción: Permite guardar el nombre y la institución del psicólogo.

screen psicologo_configuracion():
    tag psicologo
    modal True
    zorder 220
    add Solid("#eaf3f8")
    default nombre_profesional = persistent.psicologo_nombre
    default institucion = persistent.psicologo_institucion

    frame:
        pos (300, 180)
        xsize 1320
        ysize 720
        padding (40, 40)
        background "#ffffff"

        vbox:
            spacing 24
            text "Configuracion del psicologo" size 34 bold True color "#16384f"

            text "Nombre profesional" size 20 bold True
            input:
                value ScreenVariableInputValue("nombre_profesional")
                length 120
                xfill True

            text "Institucion" size 20 bold True
            input:
                value ScreenVariableInputValue("institucion")
                length 160
                xfill True

            hbox:
                spacing 20
                textbutton "Guardar":
                    action [
                        SetField(persistent, "psicologo_nombre", nombre_profesional),
                        SetField(persistent, "psicologo_institucion", institucion),
                        Function(renpy.save_persistent),
                        Notify("Configuracion guardada"),
                    ]
                textbutton "Progreso":
                    action Show("psicologo_progreso")
                textbutton "Sesiones":
                    action Show("psicologo_sesiones")
                textbutton "Seguimiento":
                    action Show("psicologo_seguimiento")
                textbutton "Cerrar":
                    action Hide("psicologo_configuracion")
