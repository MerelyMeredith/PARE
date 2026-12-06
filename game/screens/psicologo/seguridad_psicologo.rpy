## Ruta: game/screens/psicologo/seguridad_psicologo.rpy
## Descripción: Solicita un PIN numérico antes de abrir el módulo del psicólogo.

init python:
    import hashlib
    import hmac
    import math
    import os
    import time

    PSICOLOGO_PIN_ITERACIONES = 600000
    PSICOLOGO_PIN_BYTES_SAL = 16

    def pin_psicologo_valido(pin):
        return (
            isinstance(pin, str)
            and len(pin) == 4
            and all(digito in "0123456789" for digito in pin)
        )

    def guardar_pin_psicologo(pin):
        if not pin_psicologo_valido(pin):
            raise ValueError("El PIN debe contener exactamente cuatro dígitos.")

        salt = os.urandom(PSICOLOGO_PIN_BYTES_SAL)
        digest = hashlib.pbkdf2_hmac(
            "sha256",
            pin.encode("ascii"),
            salt,
            PSICOLOGO_PIN_ITERACIONES,
        )
        persistent.psicologo_pin_salt = salt.hex()
        persistent.psicologo_pin_hash = digest.hex()
        persistent.psicologo_pin = None

    def inicializar_pin_psicologo():
        salt = getattr(persistent, "psicologo_pin_salt", None)
        digest = getattr(persistent, "psicologo_pin_hash", None)

        if salt is not None and digest is not None:
            return
        if salt is not None or digest is not None:
            raise RuntimeError("El almacenamiento del PIN del psicólogo está incompleto.")

        pin_anterior = getattr(persistent, "psicologo_pin", None)
        if pin_anterior is None:
            if getattr(persistent, "psicologo_pin_cambiado", False):
                raise RuntimeError("No se encontró el PIN anterior del psicólogo.")
            pin_anterior = "0000"

        if not pin_psicologo_valido(pin_anterior):
            raise RuntimeError("El PIN anterior del psicólogo tiene un formato no válido.")

        guardar_pin_psicologo(pin_anterior)
        renpy.save_persistent()

    def verificar_pin_psicologo(pin):
        if not pin_psicologo_valido(pin):
            return False

        salt_hex = getattr(persistent, "psicologo_pin_salt", None)
        digest_hex = getattr(persistent, "psicologo_pin_hash", None)
        if not isinstance(salt_hex, str) or not isinstance(digest_hex, str):
            raise RuntimeError("No se encontró el PIN protegido del psicólogo.")

        try:
            salt = bytes.fromhex(salt_hex)
            digest_esperado = bytes.fromhex(digest_hex)
        except ValueError as error:
            raise RuntimeError("El PIN protegido del psicólogo está dañado.") from error

        if len(salt) != PSICOLOGO_PIN_BYTES_SAL or len(digest_esperado) != 32:
            raise RuntimeError("El PIN protegido del psicólogo tiene un formato no válido.")

        digest_ingresado = hashlib.pbkdf2_hmac(
            "sha256",
            pin.encode("ascii"),
            salt,
            PSICOLOGO_PIN_ITERACIONES,
        )
        return hmac.compare_digest(digest_ingresado, digest_esperado)

    def psicologo_pin_bloqueado():
        return persistent.psicologo_bloqueo_hasta > time.time()

    def psicologo_pin_segundos_bloqueo():
        return max(0, int(math.ceil(persistent.psicologo_bloqueo_hasta - time.time())))

    def iniciar_acceso_psicologo():
        inicializar_pin_psicologo()
        store.psicologo_pin_ingresado = ""
        store.psicologo_pin_mensaje = ""
        store.psicologo_pin_modo = "ingresar"
        store.psicologo_pin_nuevo = ""
        renpy.show_screen("seguridad_psicologo")

    def agregar_digito_pin_psicologo(digito):
        if not isinstance(digito, str) or len(digito) != 1 or digito not in "0123456789":
            raise ValueError("El PIN solo acepta dígitos numéricos.")

        if store.psicologo_pin_modo == "ingresar" and psicologo_pin_bloqueado():
            return

        if len(store.psicologo_pin_ingresado) >= 4:
            return

        store.psicologo_pin_ingresado += digito
        store.psicologo_pin_mensaje = ""

        if len(store.psicologo_pin_ingresado) == 4:
            pin_ingresado = store.psicologo_pin_ingresado
            store.psicologo_pin_ingresado = ""

            if store.psicologo_pin_modo == "ingresar":
                if not verificar_pin_psicologo(pin_ingresado):
                    persistent.psicologo_intentos_fallidos += 1
                    if persistent.psicologo_intentos_fallidos >= 3:
                        persistent.psicologo_intentos_fallidos = 0
                        persistent.psicologo_bloqueo_hasta = time.time() + 60
                        store.psicologo_pin_mensaje = "PIN incorrecto. Acceso bloqueado durante 60 segundos."
                    else:
                        store.psicologo_pin_mensaje = "PIN incorrecto."
                    renpy.save_persistent()
                else:
                    persistent.psicologo_intentos_fallidos = 0
                    renpy.save_persistent()
                    if not persistent.psicologo_pin_cambiado:
                        store.psicologo_pin_modo = "nuevo"
                    else:
                        renpy.show_screen("psicologo_hub")
            elif store.psicologo_pin_modo == "nuevo":
                if verificar_pin_psicologo(pin_ingresado):
                    store.psicologo_pin_mensaje = "El nuevo PIN debe ser distinto del actual."
                else:
                    store.psicologo_pin_nuevo = pin_ingresado
                    store.psicologo_pin_modo = "confirmar"
            elif store.psicologo_pin_modo == "confirmar":
                if pin_ingresado != store.psicologo_pin_nuevo:
                    store.psicologo_pin_mensaje = "Los PIN no coinciden. Confirma de nuevo."
                else:
                    guardar_pin_psicologo(pin_ingresado)
                    persistent.psicologo_pin_cambiado = True
                    renpy.save_persistent()
                    store.psicologo_pin_nuevo = ""
                    renpy.show_screen("psicologo_hub")
            else:
                raise RuntimeError("Estado de cambio de PIN no válido.")

    def borrar_digito_pin_psicologo():
        store.psicologo_pin_ingresado = store.psicologo_pin_ingresado[:-1]
        store.psicologo_pin_mensaje = ""

screen seguridad_psicologo():
    tag psicologo
    modal True
    zorder 230

    use aura_window_base("SEGURIDAD", "bg consultorio")

    frame:
        xpos int(config.screen_width * 0.35)
        ypos int(config.screen_height * 0.12)
        xsize int(config.screen_width * 0.62)
        ysize int(config.screen_height * 0.76)
        padding (35, 30)
        background "#202020"

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 20

            if psicologo_pin_modo == "ingresar":
                text "Acceso al módulo del psicólogo" size 32 bold True color "#ffffff" xalign 0.5
                text "Ingresa tu PIN de 4 dígitos" size 22 color "#d1d1d1" xalign 0.5
            elif psicologo_pin_modo == "nuevo":
                text "Cambio obligatorio de PIN" size 32 bold True color "#ffffff" xalign 0.5
                text "Crea un PIN nuevo de 4 dígitos" size 22 color "#d1d1d1" xalign 0.5
            else:
                text "Confirma tu nuevo PIN" size 32 bold True color "#ffffff" xalign 0.5
                text "Ingresa otra vez los 4 dígitos" size 22 color "#d1d1d1" xalign 0.5

            hbox:
                xalign 0.5
                spacing 24
                for indice in range(4):
                    text ("●" if indice < len(psicologo_pin_ingresado) else "○") size 34 color "#ffffff"

            if psicologo_pin_mensaje:
                text "[psicologo_pin_mensaje]" size 18 color "#ff8080" xalign 0.5

            if psicologo_pin_modo == "ingresar" and psicologo_pin_bloqueado():
                if not psicologo_pin_mensaje:
                    text "Se realizaron 3 intentos incorrectos." size 18 color "#ff8080" xalign 0.5
                text "Podrás intentarlo de nuevo en [psicologo_pin_segundos_bloqueo()] segundos." size 22 color "#ffffff" xalign 0.5
                timer 1.0 repeat True action Function(renpy.restart_interaction)
                textbutton "Cancelar":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    xsize 170
                    ysize 64
                    xalign 0.5
                    action Hide("seguridad_psicologo")
            else:
                grid 3 4:
                    xalign 0.5
                    spacing 12

                    for digito in ("1", "2", "3", "4", "5", "6", "7", "8", "9"):
                        textbutton digito:
                            style "aura_pill_button"
                            text_style "aura_pill_button_text"
                            xsize 170
                            ysize 64
                            action Function(agregar_digito_pin_psicologo, digito)

                    textbutton "Borrar":
                        style "aura_pill_button"
                        text_style "aura_pill_button_text"
                        xsize 170
                        ysize 64
                        action Function(borrar_digito_pin_psicologo)

                    textbutton "0":
                        style "aura_pill_button"
                        text_style "aura_pill_button_text"
                        xsize 170
                        ysize 64
                        action Function(agregar_digito_pin_psicologo, "0")

                    textbutton "Cancelar":
                        style "aura_pill_button"
                        text_style "aura_pill_button_text"
                        xsize 170
                        ysize 64
                        action Hide("seguridad_psicologo")
