## ============================================================================
## PARE | FASE 6 = S5: GIRO DE 180 GRADOS (CRECIMIENTO PERSONAL)
## ============================================================================
## Diálogos nuevos del documento: SCRIP S1-S6_nuevos dialogos.docx
## ============================================================================

label Fase6:
    $ guardar_perfil_jugador(perfil_nombre, 6)

    # Bienvenida
    scene bg vista_aerea with fade
    narrator "AURA+ sube de nivel, cuida tu mente."
    scene bg salon_clases with fade
    show geo at pos_cen_pop
    geo "¡Te damos la bienvenida a la Sesión 5 de AURA+! Hoy exploraremos el crecimiento personal mediante la dinámica Giro de 180 grados, aprendiendo a transformar hábitos o pensamientos que no te ayudan en actitudes positivas."

    # Relajación progresiva
    show geo at pos_cen
    geo "Para iniciar con mente abierta, realizaremos nuestra pausa de Relajación Progresiva."
    scene bg jardin with fade
    narrator "Manos, brazos, cabeza, ojos, boca, hombros, estómago, piernas y pies... tensiona... ahora relaja."
    show geo at pos_cen_hop
    geo "Disfruta de esta sensación de tranquilidad."

    # Revisión de plan de metas
    scene bg salon_clases with fade
    show geo at pos_cen
    geo "En la sesión anterior diseñaste un plan para tu meta a corto plazo. ¿Cómo te sentiste al realizar los primeros pasos durante la semana?"
    menu:
        "Avancé y me sentí satisfecho con mis logros.":
            $ registrar_telemetry("S5_PLAN", "Avancé satisfecho", "asertividad", +2, 5.0)
            geo "¡Excelente trabajo! Reconocer y celebrar tus propios logros fortalece tu confianza."
        "Encontré obstáculos, pero ajusté mi plan.":
            $ registrar_telemetry("S5_PLAN", "Ajusté mi plan", "asertividad", +3, 5.0)
            geo "¡Eso es resiliencia en acción! Ajustar tu estrategia es una habilidad valiosísima."
        "Me costó empezar, pero volveré a intentarlo.":
            $ registrar_telemetry("S5_PLAN", "Volveré a intentarlo", "amabilidad", +2, 5.0)
            geo "¡Tu disposición a volver a intentarlo es lo más importante!"

    show geo at pos_cen_hop
    geo "Sin importar en qué punto del camino te encuentres hoy, lo fundamental es que continúas aquí cuidando de ti."

    # Giro de 180°
    show geo at pos_cen
    geo "Transformar lo que no nos gusta requiere determinación. En la actividad Giro de 180 grados, identifica un aspecto que deseas cambiar y la actitud positiva opuesta."
    menu:
        "Dejar mis tareas para el último momento":
            $ s5_giro = "Planificar mis actividades y comenzar mis deberes con tiempo."
            $ s5_accion = "Avanzar 20 minutos en mis tareas al llegar a casa antes de revisar redes."
        "Reaccionar con enojo cuando me critican":
            $ s5_giro = "Escuchar con serenidad, hacer una pausa y responder con respeto."
            $ s5_accion = "Respirar tres veces profundamente antes de contestar."
        "Pensar 'no puedo' y compararme":
            $ s5_giro = "Confiar en mis capacidades y ver errores como aprendizajes."
            $ s5_accion = "Cambiar 'no puedo' por 'voy a intentarlo paso a paso'."
        "Aislarme cuando mi familia quiere conversar":
            $ s5_giro = "Mantener una actitud abierta y dispuesta a convivir."
            $ s5_accion = "Salir de mi habitación para cenar y compartir mi día."

    $ registrar_telemetry("S5_GIRO", s5_giro, "asertividad", +2, 5.0)
    geo "Tu Giro de 180°: [s5_giro]"
    geo "Acción de cambio: [s5_accion]"
    $ s5_texto = renpy.input("¿Qué hábito deseas transformar esta semana?", default="", length=60)
    show geo at pos_cen_hop
    geo "¡Excelente decisión! Reconocer lo que podemos mejorar es el primer paso para crecer como persona."

    # Reflexiones comunitarias
    geo "Camila dice: 'Decidí cambiar mi hábito de responder de mala gana a mis papás; tuve una semana más tranquila en casa.'"
    geo "Mateo dice: 'Transformé mi pensamiento de no puedo por voy a intentarlo paso a paso y me sentí con menos miedo.'"
    $ s5_aprendizaje = renpy.input("¿Cómo te sientes al tomar la iniciativa de cambiar?", default="", length=60)

    # Compromiso semanal
    geo "Esta semana: anota las conductas diferentes que realizaste, describe cómo te sentiste y practica tu rutina de relajación."

    # Escalas finales
    show geo at pos_cen_hop
    geo "¡Felicitaciones por completar la Sesión 5! ¿Cómo te sientes después de la sesión?"
    menu:
        "Bien (8-10)":
            $ registrar_telemetry("S5_ESCALA", "Bien", "amabilidad", +1, 5.0)
        "Regular (5-7)":
            $ registrar_telemetry("S5_ESCALA", "Regular", "asertividad", +1, 5.0)
        "Mal (1-4)":
            $ registrar_telemetry("S5_ESCALA", "Mal", "evitacion", +1, 5.0)

    geo "¡Felicitaciones! Nos vemos en el próximo módulo para explorar el control emocional y la capacidad de disfrute."
    narrator "AURA+ sube de nivel, cuida tu mente."

    $ exportar_progreso_csv()
    jump Menu
