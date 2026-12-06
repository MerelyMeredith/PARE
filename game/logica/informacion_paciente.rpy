## ============================================================================
## PARE | INFORMACIÓN DEL PARTICIPANTE
## ============================================================================
## Ruta: game/logica/informacion_paciente.rpy
## Descripción: Gestiona los datos del perfil y las puntuaciones del participante.

## ----------------------------------------------------------------------------
## 1. VARIABLES DEL PERFIL
## ----------------------------------------------------------------------------
## ----------------------------------------------------------------------------
## 2. FUNCIONES AUXILIARES
## ----------------------------------------------------------------------------
init python:
    def guardar_perfil_jugador(nombre, fase):
        """Guarda el nombre y la fase en el perfil al concretar una sesión."""
        global perfil_fase_actual
        persistent.nombre = nombre.strip() if nombre and nombre.strip() else "Participante"
        perfil_fase_actual = fase
        renpy.save_persistent()
        renpy.notify("Perfil actualizado: {} (Fase {})".format(persistent.nombre, perfil_fase_actual))

    def guardar_frases_urna(f1, f2, f3):
        """Guarda las tres frases positivas de la urna (Sesión 1)."""
        global perfil_frase1, perfil_frase2, perfil_frase3
        perfil_frase1 = f1.strip() if f1 else ""
        perfil_frase2 = f2.strip() if f2 else ""
        perfil_frase3 = f3.strip() if f3 else ""
