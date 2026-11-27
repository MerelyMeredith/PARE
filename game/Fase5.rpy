## ============================================================================
## PARE | FASE 5 = S4: MI PRIORIDAD HOY (CUMPLIMIENTO DE METAS)
## ============================================================================
## Diálogos nuevos del documento: SCRIP S1-S6_nuevos dialogos.docx
## ============================================================================

label Fase5:
    $ guardar_perfil_jugador(perfil_nombre, 5)

    # Bienvenida
    scene bg vista_aerea with fade
    narrator "AURA+ sube de nivel, cuida tu mente."
    scene bg salon_clases with fade
    show geo at pos_cen_pop
    geo "¡Hola de nuevo! Te damos la bienvenida a la Sesión 4 de AURA plus (+). Hoy aprenderemos a canalizar nuestras motivaciones estableciendo metas a corto plazo y creando un plan claro para alcanzarlas paso a paso."

    # Relajación progresiva
    show geo at pos_cen
    geo "Antes de proyectar tus metas, liberaremos las tensiones del cuerpo con nuestra pausa de relajación."
    scene bg jardin with fade
    narrator "Manos, brazos, cabeza y cuello, ojos, boca, hombros, estómago, piernas y pies... tensiona... ahora relaja."
    show geo at pos_cen_hop
    geo "Disfruta de esta sensación de tranquilidad."

    # Revisión de hábitos
    scene bg salon_clases with fade
    show geo at pos_cen
    geo "En la sesión anterior guardaste tus fortalezas en el cofre. ¿Qué tan frecuente leíste tus frases en voz alta durante la semana?"
    menu:
        "Leí mis cumplidos en voz alta diariamente y me sentí más seguro.":
            $ registrar_telemetry("S4_HABITO", "Leí diariamente", "asertividad", +2, 5.0)
            geo "¡Excelente trabajo! Recordar tus virtudes te da la energía para asumir nuevos retos."
        "Los leí un par de días cuando necesité un impulso.":
            $ registrar_telemetry("S4_HABITO", "Los leí un par de días", "amabilidad", +2, 5.0)
            geo "¡Muy bien! Cada impulso de confianza cuenta."
        "Me costó recordar, pero me comprometo a continuar.":
            $ registrar_telemetry("S4_HABITO", "Me comprometo a continuar", "asertividad", +1, 5.0)
            geo "¡Tu compromiso es lo más importante!"

    # Mapa de metas
    show geo at pos_cen
    geo "Tener metas claras nos da dirección y propósito. En la actividad Mi prioridad hoy definirás una meta personal a corto plazo y los pasos para lograrla."
    menu:
        "Organización y Estudio":
            $ s4_categoria = "Organización y Estudio"
            $ s4_meta = "Organizar mi tiempo diario de estudio para evitar estresarme antes de las evaluaciones."
        "Salud y Bienestar Físico":
            $ s4_categoria = "Salud y Bienestar Físico"
            $ s4_meta = "Integrar 30 minutos de actividad física 3 veces por semana."
        "Relaciones e Interacción Social":
            $ s4_categoria = "Relaciones e Interacción Social"
            $ s4_meta = "Dedicar tiempo de calidad para conversar con mi familia sin pantallas."
        "Crecimiento Personal y Pasatiempos":
            $ s4_categoria = "Crecimiento Personal y Pasatiempos"
            $ s4_meta = "Retomar un pasatiempo que me genera felicidad."

    $ registrar_telemetry("S4_META", s4_categoria, "asertividad", +2, 5.0)
    $ s4_pasos = renpy.input("Selecciona 2 o 3 pasos concretos que seguirás esta semana:", default="", length=80)

    # Obstáculos y soluciones
    show geo at pos_cen
    geo "¿Qué dificultad podrías encontrar y cómo la vas a superar?"
    menu:
        "Se me olvida o lo postergo":
            geo "Solución: Configura un recordatorio diario o una nota visible en tu habitación."
        "Siento cansancio o pereza":
            geo "Solución: Empieza con una meta muy pequeña de 5 a 10 minutos e incrementa gradualmente."
        "Me distraigo con el celular":
            geo "Solución: Guarda el celular en otra habitación durante tu tiempo de enfoque."

    show geo at pos_cen_hop
    geo "¡Grandioso! Al dividir tus objetivos en pequeños pasos, alcanzarlos se vuelve mucho más sencillo."

    # Reflexiones comunitarias
    geo "Camila dice: 'Mi objetivo fue dedicar 15 minutos diarios a tocar la guitarra; me ayudó a liberar tensión.'"
    geo "Mateo dice: 'Mi meta fue cenar en la mesa con mi familia sin celular; me sentí más acompañado.'"
    $ s4_aprendizaje = renpy.input("¿Qué estrategia de tus compañeros te inspira?", default="", length=60)

    # Compromiso semanal
    geo "Tu compromiso: ejecuta diariamente los pasos de tu plan, registra tu experiencia y practica tu pausa de relajación."

    # Escalas finales
    show geo at pos_cen_hop
    geo "¡Felicitaciones por completar la Sesión 4! ¿Cómo te sientes después de la sesión?"
    menu:
        "Bien (8-10)":
            $ registrar_telemetry("S4_ESCALA", "Bien", "amabilidad", +1, 5.0)
        "Regular (5-7)":
            $ registrar_telemetry("S4_ESCALA", "Regular", "asertividad", +1, 5.0)
        "Mal (1-4)":
            $ registrar_telemetry("S4_ESCALA", "Mal", "evitacion", +1, 5.0)

    geo "¡Grandioso trabajo! Tus registros han quedado guardados. Nos vemos en la Sesión 5 para trabajar tu crecimiento personal."
    narrator "AURA+ sube de nivel, cuida tu mente."

    $ exportar_progreso_csv()
    jump Menu
