## Ruta: game/screens/psicologo_hub.rpy
## Descripción: Reúne los accesos a las ventanas del módulo del psicólogo.
## Aún no está enlazada al menú principal.

screen psicologo_hub():
    tag psicologo
    modal True
    zorder 220
    add Solid("#eaf3f8")

    frame:
        align (0.5, 0.5)
        xsize 900
        padding (40, 40)
        background "#ffffff"

        vbox:
            spacing 25
            text "Modulo del psicologo" size 34 bold True color "#16384f"

            textbutton "Progreso":
                action Show("psicologo_progreso")
            textbutton "Historial de sesiones":
                action Show("psicologo_sesiones")
            textbutton "Notas de seguimiento":
                action Show("psicologo_seguimiento")
            textbutton "Configuracion":
                action Show("psicologo_configuracion")
            textbutton "Cerrar":
                action Hide("psicologo_hub")
