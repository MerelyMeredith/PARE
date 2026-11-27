# Autosave and persistent progress

init python:

    if persistent.fase_desbloqueada is None:
        persistent.fase_desbloqueada = 1

    if persistent.fases_completadas is None:
        persistent.fases_completadas = []

    if persistent.nombre_jugador is None:
        persistent.nombre_jugador = "Tú"

    if persistent.meta is None:
        persistent.meta = {}