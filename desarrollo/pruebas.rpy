# Menú temporal para probar S0-S6; se sustituirá al integrar la navegación.
# Archivo: desarrollo/pruebas.rpy

label pruebas_sesiones:
    menu:
        "Continuar" if hay_sesion_para_continuar():
            $ sesion_a_cargar = persistent.ultima_sesion
            jump cargar_sesion

        "Guía de uso / S0 - [estado_sesion('s0')]":
            if estado_sesion("s0") == "En curso":
                $ sesion_a_cargar = "s0"
                jump cargar_sesion
            else:
                jump s0

        "S1 Tutorial Introducción a AURA+ - [estado_sesion('s1')]":
            if estado_sesion("s1") == "En curso":
                $ sesion_a_cargar = "s1"
                jump cargar_sesion
            else:
                jump s1

        "Sesión 2 / S2 - [estado_sesion('s2')]":
            if estado_sesion("s2") == "En curso":
                $ sesion_a_cargar = "s2"
                jump cargar_sesion
            else:
                jump s2

        "Sesión 3 / S3 - [estado_sesion('s3')]":
            if estado_sesion("s3") == "En curso":
                $ sesion_a_cargar = "s3"
                jump cargar_sesion
            else:
                jump s3

        "Sesión 4 / S4 - [estado_sesion('s4')]":
            if estado_sesion("s4") == "En curso":
                $ sesion_a_cargar = "s4"
                jump cargar_sesion
            else:
                jump s4

        "Sesión 5 / S5 - [estado_sesion('s5')]":
            if estado_sesion("s5") == "En curso":
                $ sesion_a_cargar = "s5"
                jump cargar_sesion
            else:
                jump s5

        "Sesión 6 / S6 - [estado_sesion('s6')]":
            if estado_sesion("s6") == "En curso":
                $ sesion_a_cargar = "s6"
                jump cargar_sesion
            else:
                jump s6

    jump pruebas_sesiones
