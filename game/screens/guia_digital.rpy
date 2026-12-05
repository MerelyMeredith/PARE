## Ruta: game/screens/guia_digital.rpy
## Descripción: Organiza las respuestas del participante por sesión.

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
        "s0_david": "Situación con David",
        "s1_metas": "Metas",
        "s1_expectativas": "Expectativas personales",
        "s1_acuerdos": "Compromiso con el grupo",
        "s1_frasco_1": "Frase positiva 1",
        "s1_frasco_2": "Frase positiva 2",
        "s1_frasco_3": "Frase positiva 3",
        "s1_animo_inicial": "Ánimo inicial",
        "s1_final_1": "Ánimo final",
        "s1_final_2": "Claridad de contenidos",
        "s1_final_3": "Comprensión de actividades",
        "s1_final_4": "Aplicación en el día a día",
        "s2_revision": "Revisión de la semana",
        "s2_linea_infancia": "Recuerdo de infancia",
        "s2_linea_escolar": "Etapa escolar",
        "s2_linea_actual": "Momento reciente",
        "s2_hecho": "Situación positiva",
        "s2_sentir": "Cómo me hizo sentir",
        "s2_comunidad": "Aprendizaje compartido",
        "s2_animo_inicial": "Ánimo inicial",
        "s2_final_1": "Ánimo final",
        "s2_final_2": "Claridad de contenidos",
        "s2_final_3": "Comprensión de actividades",
        "s2_final_4": "Aplicación en el día a día",
        "s3_revision": "Revisión de la semana",
        "s3_comentario": "Logros o dificultades",
        "s3_espejo": "Mi espejo positivo",
        "s3_virtudes": "Virtudes seleccionadas",
        "s3_cofre_1": "Halago 1",
        "s3_cofre_2": "Halago 2",
        "s3_cofre_3": "Halago 3",
        "s3_comunidad": "Aprendizaje compartido",
        "s3_animo_inicial": "Ánimo inicial",
        "s3_final_1": "Ánimo final",
        "s3_final_2": "Claridad de contenidos",
        "s3_final_3": "Comprensión de actividades",
        "s3_final_4": "Aplicación en el día a día",
        "s4_revision": "Revisión de la semana",
        "s4_meta": "Meta seleccionada",
        "s4_pasos": "Pasos semanales",
        "s4_comunidad": "Estrategia compartida",
        "s4_animo_inicial": "Ánimo inicial",
        "s4_final_1": "Ánimo final",
        "s4_final_2": "Claridad de contenidos",
        "s4_final_3": "Comprensión de actividades",
        "s4_final_4": "Aplicación en el día a día",
        "s5_revision": "Revisión de la semana",
        "s5_habito": "Hábito seleccionado",
        "s5_habito_propio": "Hábito a transformar",
        "s5_giro": "Giro de 180 grados",
        "s5_accion": "Acción concreta",
        "s5_comunidad": "Iniciativa personal",
        "s5_animo_inicial": "Ánimo inicial",
        "s5_final_1": "Ánimo final",
        "s5_final_2": "Claridad de contenidos",
        "s5_final_3": "Comprensión de actividades",
        "s5_final_4": "Aplicación en el día a día",
        "s6_revision": "Revisión de la semana",
        "s6_kit": "Actividades de recarga",
        "s6_cuando": "Último momento feliz",
        "s6_evento": "Situación vivida",
        "s6_emociones": "Emociones y sensaciones",
        "s6_comunidad": "Actividad de disfrute",
        "s6_animo_inicial": "Ánimo inicial",
        "s6_final_1": "Ánimo final",
        "s6_final_2": "Claridad de contenidos",
        "s6_final_3": "Comprensión de actividades",
        "s6_final_4": "Aplicación en el día a día",
    }

    def guia_respuestas(seccion):
        respuestas = getattr(persistent, "respuestas", {}) or {}
        prefijos = dict(GUIA_SECCIONES)[seccion]
        resultado = []
        for clave in sorted(respuestas):
            if clave.startswith(prefijos):
                etiqueta = GUIA_ETIQUETAS.get(clave, clave.replace("_", " ").title())
                resultado.append((etiqueta, respuestas[clave]))
        return resultado

    def guia_tiene_respuestas(seccion):
        return len(guia_respuestas(seccion)) > 0


screen guia_digital():
    tag guia
    modal True
    zorder 220
    add Solid("#eef4f7")
    default seccion_activa = "Introducción"

    frame:
        pos (60, 40)
        xsize 1800
        ysize 1000
        padding (35, 30)
        background "#ffffff"

        hbox:
            spacing 35

            vbox:
                xsize 390
                spacing 12
                text "Guía Digital" size 34 bold True color "#16384f"
                text "Participante: [perfil_nombre if perfil_nombre else 'Participante']" size 18 color "#607d8b"

                for nombre, prefijos in GUIA_SECCIONES:
                    textbutton nombre:
                        xfill True
                        action SetScreenVariable("seccion_activa", nombre)
                        selected seccion_activa == nombre

                textbutton "Mis notas":
                    xfill True
                    action Show("paciente_notas")

                textbutton "Cerrar":
                    xfill True
                    action Hide("guia_digital")

            vbox:
                xsize 1330
                spacing 18

                text "[seccion_activa]" size 30 bold True color "#24658a"

                viewport:
                    ysize 840
                    mousewheel True
                    draggable True
                    scrollbars "vertical"

                    vbox:
                        spacing 14

                        if not guia_tiene_respuestas(seccion_activa):
                            text "Aún no hay respuestas registradas en esta sección." size 20 italic True color "#607d8b"

                        for etiqueta, valor in guia_respuestas(seccion_activa):
                            frame:
                                xfill True
                                padding (22, 16)
                                background "#edf6fa"
                                vbox:
                                    spacing 8
                                    text "[etiqueta]" size 19 bold True color "#16384f"
                                    if isinstance(valor, (list, tuple, set)):
                                        for elemento in valor:
                                            text "- [elemento]" size 18
                                    elif isinstance(valor, bool):
                                        text ("Sí" if valor else "No") size 18
                                    else:
                                        text "[valor]" size 18
