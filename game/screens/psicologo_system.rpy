## Ruta: game/screens/psicologo_system.rpy
## Descripción: Guarda preferencias y notas, y aporta datos a las pantallas del psicólogo.

default persistent.psicologo_nombre = ""
default persistent.psicologo_institucion = ""
default persistent.notas_psicologo = []

init python:
    from datetime import datetime

    def guardar_nota_psicologo(nota):
        nota = nota.strip() if nota else ""
        if not nota:
            return
        if getattr(persistent, "notas_psicologo", None) is None:
            persistent.notas_psicologo = []
        persistent.notas_psicologo.append({
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "nota": nota,
        })
        renpy.save_persistent()

    def respuestas_para_psicologo():
        respuestas = getattr(persistent, "respuestas", {}) or {}
        return sorted(respuestas.items())

    def nombre_sesion_psicologo(clave):
        nombres = {
            "s0": "Guia de uso",
            "s1": "Introduccion a AURA+",
            "s2": "Fases de la vida",
            "s3": "Virtudes y momentos positivos",
            "s4": "Plan de metas",
            "s5": "Giro de 180 grados",
            "s6": "Control emocional y disfrute",
        }
        return nombres.get(clave, clave)
