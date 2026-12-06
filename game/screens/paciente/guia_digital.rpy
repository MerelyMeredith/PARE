## Ruta: game/screens/paciente/guia_digital.rpy
## Descripción: Muestra los textos personales del participante por sesión.

init python:
    GUIA_SECCIONES = (
        ("Introducción", ("s0_", "s1_")),
        ("Fases de la vida", ("s2_",)),
        ("Virtudes y momentos positivos", ("s3_",)),
        ("Plan de metas", ("s4_",)),
        ("Giro de 180 grados", ("s5_",)),
        ("Control emocional y disfrute", ("s6_",)),
    )

    GUIA_ETIQUETAS = {
        "s1_expectativas": "Expectativas personales",
        "s1_frasco_1": "Frase positiva 1",
        "s1_frasco_2": "Frase positiva 2",
        "s1_frasco_3": "Frase positiva 3",
        "s2_linea_infancia": "Recuerdo de infancia",
        "s2_linea_escolar": "Etapa escolar",
        "s2_linea_actual": "Momento reciente",
        "s2_hecho": "Situación positiva",
        "s2_sentir": "Cómo me hizo sentir",
        "s2_comunidad": "Aprendizaje compartido",
        "s3_comentario": "Logros o dificultades",
        "s3_espejo": "Mi espejo positivo",
        "s3_cofre_1": "Halago 1",
        "s3_cofre_2": "Halago 2",
        "s3_cofre_3": "Halago 3",
        "s3_comunidad": "Aprendizaje compartido",
        "s4_comunidad": "Estrategia compartida",
        "s5_habito_propio": "Hábito a transformar",
        "s5_giro": "Giro de 180 grados",
        "s5_accion": "Acción concreta",
        "s5_comunidad": "Iniciativa personal",
        "s6_cuando": "Último momento feliz",
        "s6_evento": "Situación vivida",
        "s6_emociones": "Emociones y sensaciones",
        "s6_comunidad": "Actividad de disfrute",
    }

    def guia_textos(seccion):
        guia = getattr(persistent, "guia_digital", {}) or {}
        respuestas_anteriores = getattr(persistent, "respuestas", {}) or {}
        prefijos = dict(GUIA_SECCIONES)[seccion]
        resultado = []
        claves = sorted(set(guia).union(respuestas_anteriores).intersection(GUIA_ETIQUETAS))
        for clave in claves:
            if clave.startswith(prefijos):
                etiqueta = GUIA_ETIQUETAS[clave]
                valor = guia.get(clave, respuestas_anteriores.get(clave))
                resultado.append((etiqueta, valor))
        return resultado

    def guia_tiene_textos(seccion):
        return len(guia_textos(seccion)) > 0


screen guia_digital():
    tag guia
    modal True
    zorder 220
    default seccion_activa = "Introducción"

    use aura_window_base("PARTICIPANTE", "bg salon_clases")

    frame:
        xpos int(config.screen_width * 0.35)
        ypos int(config.screen_height * 0.04)
        xsize int(config.screen_width * 0.62)
        ysize int(config.screen_height * 0.92)
        padding (28, 24)
        background "#202020"

        hbox:
            spacing 24

            vbox:
                xsize int(config.screen_width * 0.205)
                spacing 10
                text "Guía Digital" size 30 bold True color "#ffffff"
                text "Participante: [persistent.nombre if persistent.nombre else 'Participante']" size 17 color "#bdbdbd"
                text "Aquí ves tus textos personales. Las selecciones y escalas quedan para el psicólogo." size 16 color "#bdbdbd"

                for nombre, prefijos in GUIA_SECCIONES:
                    textbutton nombre:
                        style "aura_pill_button"
                        text_style "aura_pill_button_text"
                        xfill True
                        ysize 58
                        action SetScreenVariable("seccion_activa", nombre)
                        selected seccion_activa == nombre

                textbutton "Mis notas":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    xfill True
                    ysize 58
                    action Show("paciente_notas")

                textbutton "Cerrar":
                    style "aura_pill_button"
                    text_style "aura_pill_button_text"
                    xfill True
                    ysize 58
                    action Hide("guia_digital")

            vbox:
                xsize int(config.screen_width * 0.365)
                spacing 14

                text "[seccion_activa]" size 28 bold True color "#e2e2e2"

                viewport:
                    ysize int(config.screen_height * 0.78)
                    mousewheel True
                    draggable True
                    scrollbars "vertical"

                    vbox:
                        spacing 14

                        if not guia_tiene_textos(seccion_activa):
                            text "Aún no hay textos personales guardados en esta sección." size 20 italic True color "#bdbdbd"

                        for etiqueta, valor in guia_textos(seccion_activa):
                            frame:
                                xfill True
                                padding (20, 14)
                                background "#303030"
                                vbox:
                                    spacing 8
                                    text "[etiqueta]" size 19 bold True color "#e0e0e0"
                                    if isinstance(valor, (list, tuple, set)):
                                        for elemento in valor:
                                            text "- [elemento]" size 18 color "#f1f1f1"
                                    elif isinstance(valor, bool):
                                        text ("Sí" if valor else "No") size 18 color "#f1f1f1"
                                    else:
                                        text "[valor]" size 18 color "#f1f1f1"
