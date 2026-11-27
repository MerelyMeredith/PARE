## ============================================================================
## PARE | PERFIL DEL JUGADOR Y TELEMETRÍA LIGERA
## ============================================================================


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
default perfil_minijuegos_desbloqueados = set()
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
    import csv
    import os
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

    def desbloquear_minijuego(nombre):
        """Registra un minijuego como desbloqueado en el perfil."""
        perfil_minijuegos_desbloqueados.add(nombre)

    def guardar_perfil_jugador(nombre, fase):
        """Guarda el nombre y la fase en el perfil al concretar una sesión."""
        global perfil_nombre, perfil_fase_actual
        perfil_nombre = nombre.strip() if nombre and nombre.strip() else "Participante"
        perfil_fase_actual = fase
        desbloquear_minijuego("respiracion_4x4")
        renpy.notify("Perfil actualizado: {} (Fase {})".format(perfil_nombre, perfil_fase_actual))

    def video_ya_visto():
        """Retorna True si el usuario ya vio el video de la técnica 4x4."""
        return getattr(persistent, "video_4x4_visto", False)

    def marcar_video_visto():
        """Marca el video de la técnica 4x4 como visto (persistente)."""
        persistent.video_4x4_visto = True
        renpy.save_persistent()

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
        desbloquear_minijuego("urna_pensamientos")

    def exportar_progreso_csv():
        """Exporta el progreso del jugador a un CSV simple (sin PIN)."""
        nombre = perfil_nombre.strip() if perfil_nombre else ""
        safe = "".join(c for c in nombre if c.isalnum() or c in (' ', '_')).strip().replace(" ", "_")
        if not safe:
            safe = "Jugador"

        filename = "progreso_{}.csv".format(safe)
        filepath = os.path.join(config.basedir, filename)

        try:
            with open(filepath, "w", newline="", encoding="utf-8-sig") as f:
                w = csv.writer(f, delimiter=";")
                w.writerow(["PARE | REPORTE DE PROGRESO"])
                w.writerow(["Fecha", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
                w.writerow(["Jugador", nombre if nombre else "Sin nombre"])
                w.writerow(["Género", perfil_genero])
                w.writerow(["Fase alcanzada", perfil_fase_actual])
                w.writerow([])
                w.writerow(["RASGO", "PUNTAJE", "DESCRIPCIÓN"])
                w.writerow(["Asertividad", perfil_puntuacion_asertividad, "Comunicación respetuosa y límites saludables"])
                w.writerow(["Amabilidad", perfil_puntuacion_amabilidad, "Cooperación y apoyo interpersonal"])
                w.writerow(["Evitación", perfil_evitacion, "Retirada pasiva o escape emocional"])
                w.writerow(["Agresividad", perfil_agresividad, "Reactividad impulsiva o confrontación"])
                w.writerow([])
                w.writerow(["URNA DE PENSAMIENTOS (Sesión 1)"])
                w.writerow(["Frase 1", perfil_frase1])
                w.writerow(["Frase 2", perfil_frase2])
                w.writerow(["Frase 3", perfil_frase3])
                w.writerow([])
                w.writerow(["MINIJUEGOS DESBLOQUEADOS"])
                for mj in sorted(perfil_minijuegos_desbloqueados):
                    w.writerow([mj, "", ""])

            renpy.notify("Progreso exportado: {}".format(filename))
            return filepath
        except Exception as ex:
            renpy.log("Error CSV: {}".format(ex))
            renpy.notify("Error al exportar el archivo: {}".format(ex))
            return None
