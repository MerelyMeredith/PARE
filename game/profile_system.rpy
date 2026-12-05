## ============================================================================
## PARE | PERFIL DEL JUGADOR Y TELEMETRÍA LIGERA
## ============================================================================
## Ruta: game/profile_system.rpy
## Descripción: Gestiona los datos del perfil y las puntuaciones del participante.

## ----------------------------------------------------------------------------
## 1. VARIABLES DEL PERFIL
## ----------------------------------------------------------------------------
default perfil_nombre = ""
default perfil_genero = "neu"          # masc / fem / neu
default perfil_fase_actual = 1
default perfil_puntuacion_asertividad = 0
default perfil_puntuacion_amabilidad = 0
default perfil_evitacion = 0
default perfil_agresividad = 0
default perfil_telemetry_entries = []

## Frases de la urna de pensamientos (Sesión 1 / Fase 2)
default perfil_frase1 = ""
default perfil_frase2 = ""
default perfil_frase3 = ""


## ----------------------------------------------------------------------------
## 2. FUNCIONES AUXILIARES
## ----------------------------------------------------------------------------
init python:
    import time
    from datetime import datetime

    def actualizar_puntuacion(rasgo, valor):
        """Suma puntos a un rasgo del perfil del jugador."""
        global perfil_puntuacion_asertividad, perfil_puntuacion_amabilidad
        global perfil_evitacion, perfil_agresividad

        if rasgo == "asertividad":
            perfil_puntuacion_asertividad += valor
        elif rasgo == "amabilidad":
            perfil_puntuacion_amabilidad += valor
        elif rasgo == "evitacion":
            perfil_evitacion += valor
        elif rasgo == "agresividad":
            perfil_agresividad += valor

    def guardar_perfil_jugador(nombre, fase):
        """Guarda el nombre y la fase en el perfil al concretar una sesión."""
        global perfil_nombre, perfil_fase_actual
        perfil_nombre = nombre.strip() if nombre and nombre.strip() else "Participante"
        perfil_fase_actual = fase
        renpy.notify("Perfil actualizado: {} (Fase {})".format(perfil_nombre, perfil_fase_actual))

    def registrar_telemetry(decision_id, opcion, rasgo, valor, tiempo_respuesta):
        """Registra una decisión del jugador para telemetría ligera."""
        global perfil_telemetry_entries

        entry = {
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "decision": decision_id,
            "opcion": opcion,
            "rasgo": rasgo,
            "valor": valor,
            "tiempo": round(tiempo_respuesta, 2),
        }
        perfil_telemetry_entries.append(entry)
        actualizar_puntuacion(rasgo, valor)

    def guardar_frases_urna(f1, f2, f3):
        """Guarda las tres frases positivas de la urna (Sesión 1)."""
        global perfil_frase1, perfil_frase2, perfil_frase3
        perfil_frase1 = f1.strip() if f1 else ""
        perfil_frase2 = f2.strip() if f2 else ""
        perfil_frase3 = f3.strip() if f3 else ""
