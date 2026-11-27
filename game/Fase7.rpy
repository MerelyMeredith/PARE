## ============================================================================
## PARE | FASE 7 = S6: CONTROL EMOCIONAL (MIS GUSTOS AL RESCATE Y GOCE)
## ============================================================================
## Diálogos nuevos del documento: SCRIP S1-S6_nuevos dialogos.docx
## ============================================================================

label Fase7:
    $ guardar_perfil_jugador(perfil_nombre, 7)

    # Bienvenida
    scene bg vista_aerea with fade
    narrator "AURA+ sube de nivel, cuida tu mente."
    scene bg salon_clases with fade
    show geo at pos_cen_pop
    geo "¡Hola de nuevo! Te damos la bienvenida a la Sesión 6 de AURA plus (+). Hoy iniciaremos el eje de Control Emocional, aprendiendo a conectar con la capacidad de disfrutar y valorar momentos felices."

    # Entrenamiento autógeno
    show geo at pos_cen
    geo "Para iniciar con mente abierta, realizaremos una técnica especial para liberar la tensión del cuerpo: el Entrenamiento Autógeno."
    scene bg jardin with fade
    narrator "Busca una postura cómoda. Cierra suavemente los ojos. Respira profundamente."
    narrator "Inhala despacio... exhala liberando todo el aire..."
    narrator "Repite en silencio: 'Estoy completamente tranquilo... Estoy completamente tranquilo...'"
    narrator "Siente que la temperatura de tus pies aumenta... se traslada a tus piernas... a tu tronco... a tus manos... a tu rostro."
    narrator "Imagínate como un ser en calma, tranquilo y satisfecho con tu vida."
    narrator "Vendrán a tu recuerdo actividades que te agradan, personas importantes, metas cumplidas."
    narrator "Ahora, a la cuenta de tres, abre lentamente los ojos: Uno... Dos... Tres."
    show geo at pos_cen_hop
    geo "Disfruta de esta sensación de bienestar que se queda contigo."

    # Revisión de giro de 180°
    scene bg salon_clases with fade
    show geo at pos_cen
    geo "En la sesión anterior iniciaste tu Giro de 180 grados. ¿Cómo te fue poniendo en práctica tus acciones de cambio?"
    menu:
        "Logré realizar mis acciones y me sentí con mayor bienestar.":
            $ registrar_telemetry("S6_GIRO", "Logré mis acciones", "asertividad", +2, 5.0)
            geo "¡Qué gran alegría! Tus propias decisiones generan un cambio positivo en cómo te sientes."
        "Intenté cambiar mis respuestas impulsivas y noté mejoras.":
            $ registrar_telemetry("S6_GIRO", "Mejoré mis relaciones", "amabilidad", +2, 5.0)
            geo "¡Un avance enorme! Pausar y responder con serenidad demuestra gran madurez emocional."
        "Me costó mantener el hábito, pero continuaré.":
            $ registrar_telemetry("S6_GIRO", "Continuaré practicando", "asertividad", +1, 5.0)
            geo "¡Esa actitud de perseverancia es valiosísima! Cada nuevo intento suma a tu crecimiento."

    show geo at pos_cen_hop
    geo "La transformación personal no ocurre de la noche a la mañana: se construye paso a paso con cada pequeña decisión."

    # Mis gustos al rescate - Kit de recarga emocional
    show geo at pos_cen
    geo "El autocuidado implica dedicar tiempo a las actividades que nos apasionan. En Mis gustos al rescate, elabora un listado de las cosas que más disfrutas hacer."
    geo "Opciones: dibujar, escuchar música, tocar un instrumento, escribir, fotografía, deporte, paseo, bailar, estiramientos, naturaleza, videojuegos, películas, leer, podcasts, rompecabezas, mascota, cocinar, platicar con amigos, baño relajante, comida familiar."
    $ s6_gusto1 = renpy.input("Actividad 1 que más disfruto:", default="", length=50)
    $ s6_gusto2 = renpy.input("Actividad 2 que más disfruto:", default="", length=50)
    $ s6_gusto3 = renpy.input("Actividad 3 que más disfruto:", default="", length=50)
    show geo at pos_cen_hop
    geo "¡Tu Kit de Recarga Emocional está listo! Acude a él cuando necesites un respiro."

    # ¿Por qué estaba feliz la última vez?
    show geo at pos_cen
    geo "Recordar momentos de alegría revive emociones positivas. ¿Cuándo fue la última vez que te sentiste muy feliz?"
    $ s6_cuando = renpy.input("¿Cuándo fue?", default="", length=50)
    $ s6_evento = renpy.input("¿Qué ocurrió en ese momento?", default="", length=60)
    $ s6_emociones = renpy.input("¿Qué emociones y sensaciones sentiste en tu cuerpo?", default="", length=60)
    show geo at pos_cen_hop
    geo "¡Hermoso recuerdo! Revivir la felicidad te demuestra que tienes la capacidad de generar y disfrutar momentos agradables."

    # Reflexiones comunitarias
    geo "Camila dice: 'Recuerdo la tarde que fui al parque con mis primos; me hizo sonreír.'"
    geo "Mateo dice: 'Escribir mis gustos me recordó que llevaba semanas sin tocar la guitarra; voy a retomarla.'"
    $ s6_aprendizaje = renpy.input("¿Qué actividad de goce te gustaría retomar esta semana?", default="", length=60)

    # Compromiso semanal
    geo "Esta semana: selecciona y realiza al menos una actividad que disfrutes, describe tu experiencia y practica tu entrenamiento autógeno."

    # Escalas finales
    show geo at pos_cen_hop
    geo "¡Felicitaciones por completar la Sesión 6! ¿Cómo te sientes después de la sesión?"
    menu:
        "Bien (8-10)":
            $ registrar_telemetry("S6_ESCALA", "Bien", "amabilidad", +1, 5.0)
        "Regular (5-7)":
            $ registrar_telemetry("S6_ESCALA", "Regular", "asertividad", +1, 5.0)
        "Mal (1-4)":
            $ registrar_telemetry("S6_ESCALA", "Mal", "evitacion", +1, 5.0)

    geo "¡Felicitaciones por completar la Sesión 6! Tus registros han quedado guardados. Nos vemos en la Sesión 7 para aprender estrategias de afrontamiento de problemas."
    narrator "AURA+ sube de nivel, cuida tu mente."

    $ exportar_progreso_csv()
    jump Menu
