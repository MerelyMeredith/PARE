# Pantallas reutilizables para las sesiones
# Ruta: game/screens/compartido/componentes_sesion.rpy

screen boton_volver():
    zorder 200
    key "game_menu" action Show("confirmar_salida_sesion")
    textbutton "Volver":
        align (0.02, 0.98)
        action Show("confirmar_salida_sesion")

screen confirmar_salida_sesion():
    modal True
    zorder 300
    key "game_menu" action Hide("confirmar_salida_sesion")
    add Solid("#00000099")
    frame:
        align (0.5, 0.5)
        xsize 0.8
        padding (30, 30)
        vbox:
            spacing 25
            text "¿Quieres salir?" xalign 0.5
            hbox:
                spacing 30
                xalign 0.5
                textbutton "No" action Hide("confirmar_salida_sesion")
                textbutton "Sí":
                    action [
                        Function(punto_guardado),
                        Hide("confirmar_salida_sesion"),
                        Hide("boton_volver"),
                        Jump("Menu"),
                    ]

screen punto(texto):
    modal True
    textbutton texto:
        align (0.5, 0.5)
        action Return()

screen campo(pregunta, boton="Guardar", opcional=False):
    modal True
    default texto = ""
    frame:
        xalign 0.5
        yalign 0.08
        xsize 0.9
        padding (30, 30)
        vbox:
            spacing 20
            text pregunta
            input value ScreenVariableInputValue("texto") length 300 pixel_width 900 copypaste True
            textbutton boton:
                action Return(texto.strip())
                sensitive (opcional or texto.strip() != "")

screen seleccion(titulo, opciones, minimo, maximo, boton="Guardar"):
    modal True
    default elegidas = set()
    frame:
        align (0.5, 0.3)
        xsize 0.9
        ysize 0.75
        padding (30, 30)
        vbox:
            spacing 15
            text titulo
            viewport:
                ysize 0.75
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 12
                    for o in opciones:
                        textbutton o:
                            action ToggleSetMembership(elegidas, o)
                            sensitive (o in elegidas or len(elegidas) < maximo)
            textbutton boton:
                action Return(ordenar(opciones, elegidas))
                sensitive len(elegidas) >= minimo

screen escala(pregunta):
    modal True
    default valor = 5
    frame:
        align (0.5, 0.4)
        xsize 0.8
        padding (30, 30)
        vbox:
            spacing 20
            text pregunta
            bar value ScreenVariableValue("valor", range=9, offset=1, step=1)
            text "[valor]" xalign 0.5
            textbutton "Guardar" action Return(valor) xalign 0.5

screen lista(titulo, items, boton="Continuar"):
    modal True
    frame:
        align (0.5, 0.35)
        xsize 0.9
        padding (30, 30)
        vbox:
            spacing 20
            text titulo
            viewport:
                ysize 0.55
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 12
                    for i in items:
                        text i
            textbutton boton action Return()

screen tarjetas(obstaculos, boton):
    modal True
    default abierta = -1
    frame:
        align (0.5, 0.3)
        xsize 0.9
        ysize 0.75
        padding (30, 30)
        vbox:
            spacing 15
            text "Obstáculos y soluciones"
            viewport:
                ysize 0.75
                mousewheel True
                draggable True
                vbox:
                    spacing 15
                    for n, par in enumerate(obstaculos):
                        textbutton (par[1] if abierta == n else par[0]):
                            action SetScreenVariable("abierta", -1 if abierta == n else n)
            textbutton boton action Return()
