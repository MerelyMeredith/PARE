## Ruta: game/screens/perfil_paciente.rpy
## Descripción: Permite editar el nombre y género del perfil del paciente.

init python:
    def actualizar_genero_paciente(genero):
        persistent.genero = genero
        global perfil_genero
        perfil_genero = genero
        renpy.save_persistent()

    def actualizar_nombre_paciente(nombre):
        nombre = nombre.strip() if nombre else ""
        if not nombre:
            return
        persistent.nombre = nombre
        global perfil_nombre
        perfil_nombre = nombre
        renpy.save_persistent()

    def pronombre_paciente():
        genero = getattr(persistent, "genero", "neu")
        if genero == "masc":
            return masc
        if genero == "fem":
            return fem
        return neu


screen perfil_paciente():
    tag submenu
    modal True
    zorder 110
    default nombre_editado = persistent.nombre if persistent.nombre else perfil_nombre

    add Solid("#eef4f7")

    frame:
        align (0.5, 0.5)
        xsize 1500
        ysize 820
        padding (50, 40)
        background "#ffffff"

        vbox:
            spacing 24
            text "Mi perfil" size 36 bold True color "#16384f"

            hbox:
                spacing 80

                vbox:
                    xsize 600
                    spacing 18
                    text "Nombre" size 22 bold True color "#24658a"
                    input:
                        value ScreenVariableInputValue("nombre_editado")
                        length 80
                        xfill True
                    textbutton "Guardar nombre":
                        action [Function(actualizar_nombre_paciente, nombre_editado), Notify("Nombre actualizado")]

                    text "Género" size 22 bold True color "#24658a"
                    hbox:
                        spacing 12
                        textbutton "Mujer":
                            action Function(actualizar_genero_paciente, "fem")
                            selected persistent.genero == "fem"
                        textbutton "Hombre":
                            action Function(actualizar_genero_paciente, "masc")
                            selected persistent.genero == "masc"
                        textbutton "No binario":
                            action Function(actualizar_genero_paciente, "neu")
                            selected persistent.genero == "neu"

                    text "Pronombre actual: [pronombre_paciente().suj]" size 18 color "#607d8b"

                vbox:
                    xsize 650
                    spacing 14
                    text "Mi información" size 22 bold True color "#24658a"
                    text "Fase alcanzada: [perfil_fase_actual]" size 20
                    text "Sesiones completadas:" size 20 bold True
                    for clave in SESIONES_PARE:
                        text "[clave.upper()] - [estado_sesion(clave)]" size 18

            hbox:
                spacing 18
                textbutton "Guía Digital":
                    action Show("guia_digital")
                textbutton "Mis notas":
                    action Show("paciente_notas")
                textbutton "Mis respuestas":
                    action Show("guia_digital")
                textbutton "Cerrar":
                    action Hide("perfil_paciente")
