# Persistencia y control del ciclo de vida de las sesiones
# Archivo: game/persistencia_sesiones.rpy

define SESIONES_PARE = ("s0", "s1", "s2", "s3", "s4", "s5", "s6")
define PREFIJO_GUARDADO_SESION = "pare_sesion_v2_"
define config.rollback_enabled = False
define config.allow_skipping = False

init python:
    def guardar(clave, valor):
        persistent.respuestas[clave] = valor
        renpy.save_persistent()

    def guardar_en_guia(clave, valor):
        if getattr(persistent, "guia_digital", None) is None:
            persistent.guia_digital = {}
        persistent.guia_digital[clave] = valor
        guardar(clave, valor)

    def estado_sesion(clave):
        return persistent.estado.get(clave, "Pendiente")

    def hay_sesion_para_continuar():
        clave = persistent.ultima_sesion
        return clave in SESIONES_PARE and estado_sesion(clave) == "En curso"

    def punto_guardado():
        clave = store.sesion_actual
        if clave not in SESIONES_PARE:
            raise RuntimeError("No hay una sesión activa que se pueda guardar.")

        persistent.ultima_sesion = clave
        renpy.save_persistent()
        renpy.save(PREFIJO_GUARDADO_SESION + clave)

    def iniciar_sesion(clave):
        if clave not in SESIONES_PARE:
            raise ValueError("Identificador de sesión no válido: {}".format(clave))

        store.sesion_actual = clave
        store.quick_menu = False
        if estado_sesion(clave) != "Completada":
            persistent.estado[clave] = "En curso"
        persistent.ultima_sesion = clave
        renpy.save_persistent()
        renpy.show_screen("boton_volver")

    def terminar_sesion(clave):
        if clave != store.sesion_actual:
            raise RuntimeError("La sesión que se intenta terminar no está activa.")

        persistent.estado[clave] = "Completada"
        renpy.save_persistent()
        renpy.hide_screen("confirmar_salida_sesion")
        renpy.hide_screen("boton_volver")
        renpy.unlink_save(PREFIJO_GUARDADO_SESION + clave)
        store.sesion_actual = ""

    def ordenar(opciones, elegidas):
        return [opcion for opcion in opciones if opcion in elegidas]


label cargar_sesion:
    if sesion_a_cargar not in SESIONES_PARE:
        $ raise ValueError("Identificador de sesión no válido: {}".format(sesion_a_cargar))

    if estado_sesion(sesion_a_cargar) != "En curso":
        jump expression sesion_a_cargar

    $ nombre_guardado = PREFIJO_GUARDADO_SESION + sesion_a_cargar
    if renpy.can_load(nombre_guardado):
        $ renpy.load(nombre_guardado)
    else:
        $ renpy.notify("No se encontró el guardado de esta sesión; se iniciará desde el principio.")
        jump expression sesion_a_cargar
