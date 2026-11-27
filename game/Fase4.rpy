## ============================================================================
## PARE | FASE 4 = S3: AUTOACEPTACIÓN Y EL REFLEJO EN EL ESPEJO
## ============================================================================
## Diálogos nuevos del documento: SCRIP S1-S6_nuevos dialogos.docx
## ============================================================================

label Fase4:
    $ guardar_perfil_jugador(perfil_nombre, 4)

    # Bienvenida
    scene bg vista_aerea with fade
    narrator "AURA+ sube de nivel, cuida tu mente."
    scene bg salon_clases with fade
    show geo at pos_cen_pop
    geo "¡Hola de nuevo! Te damos la bienvenida a la Sesión 3 del programa digital de acompañamiento AURA plus (+). Hoy daremos un paso muy especial enfocado en la autoaceptación, reconociendo tus virtudes, talentos y aprendiendo a valorar lo grandioso que eres."

    # Relajación progresiva
    show geo at pos_cen
    geo "Antes de explorar tus fortalezas, conectaremos con nuestro cuerpo y liberaremos tensiones a través de nuestra pausa de Relajación Progresiva."
    scene bg jardin with fade
    narrator "Manos, brazos, cabeza y cuello, ojos y nariz, boca y mandíbula, hombros y pecho, estómago y piernas... tensiona... ahora relaja."
    show geo at pos_cen_hop
    geo "Disfruta de esta sensación de tranquilidad. Respira hondo y abre lentamente los ojos."

    # Revisión de tareas
    scene bg salon_clases with fade
    show geo at pos_cen
    geo "Durante esta semana practicaste la Línea de Tiempo Positiva y tu Detector de Optimismo diario. ¿Cómo te fue al realizar tus tareas en casa?"
    menu:
        "Pude registrar mis momentos positivos diariamente con facilidad.":
            $ registrar_telemetry("S3_TAREAS", "Registro diario fácil", "asertividad", +2, 5.0)
            geo "¡Qué excelente constante! Entrenar a tu mente para identificar lo bueno de cada día es una de las mejores herramientas para construir bienestar."
        "Me costó trabajo recordar, pero lo intenté.":
            $ registrar_telemetry("S3_TAREAS", "Lo intenté", "amabilidad", +2, 5.0)
            geo "¡Tu esfuerzo vale muchísimo! Cada día es una nueva oportunidad."
        "Me sirvió mucho para cambiar mi estado de ánimo.":
            $ registrar_telemetry("S3_TAREAS", "Cambió mi ánimo", "asertividad", +3, 5.0)
            geo "¡Ese es el poder del enfoque positivo! Tienes una herramienta maravillosa en tus manos."

    # Espejo positivo
    show geo at pos_cen
    geo "La autoaceptación es la capacidad de valorar tus características con satisfacción y tranquilidad. Imagina que estás frente a un espejo especial que solo refleja los aspectos positivos de ti."
    $ s3_espejo = renpy.input("¿Qué crees que diría ese espejo sobre ti?", default="", length=60)
    show geo at pos_cen_hop
    geo "¡Hermosas palabras! Todo lo que escribiste refleja tu valor real como persona."

    # Cofre de cosas chidas
    show geo at pos_cen
    geo "Nadie conoce tan bien como tú tus habilidades, valores y talentos. Guardemos tus fortalezas en tu cofre de cosas chidas sobre ti."
    geo "Virtudes: Amabilidad, Autocontrol, Buen corazón, Buen oyente, Confiabilidad, Constancia, Creatividad, Empatía, Generosidad, Gratitud, Honestidad, Humildad, Optimismo, Respeto, Sentido del humor, Superación, Trabajo en equipo, Valentía."
    $ s3_halago1 = renpy.input("Halago 1:", default="", length=60)
    $ s3_halago2 = renpy.input("Halago 2:", default="", length=60)
    $ s3_halago3 = renpy.input("Halago 3:", default="", length=60)
    show geo at pos_cen_hop
    geo "¡Tus halagos han quedado protegidos en tu cofre! Podrás acudir a ellos siempre que necesites recordar tus fortalezas."

    # Reflexiones comunitarias
    geo "Camila dice: 'Al principio me daba pena halagarme, pero al escribirlo sentí paz y me di cuenta de que valgo mucho.'"
    geo "Mateo dice: 'Descubrí que a veces soy muy duro conmigo mismo. Ver mi reflejo positivo me ayudó a recordar mis virtudes.'"
    $ s3_aprendizaje = renpy.input("¿Qué aprendizaje positivo te llevas?", default="", length=60)

    # Compromiso semanal
    geo "Esta semana: lee en voz alta al menos uno de tus halagos cada día, practica la relajación progresiva y anota tu estado de ánimo diario."

    # Escalas finales
    show geo at pos_cen_hop
    geo "¡Felicitaciones por completar la Sesión 3! ¿Cómo te sientes después de la sesión?"
    menu:
        "Bien (8-10)":
            $ registrar_telemetry("S3_ESCALA", "Bien", "amabilidad", +1, 5.0)
        "Regular (5-7)":
            $ registrar_telemetry("S3_ESCALA", "Regular", "asertividad", +1, 5.0)
        "Mal (1-4)":
            $ registrar_telemetry("S3_ESCALA", "Mal", "evitacion", +1, 5.0)

    geo "¡Grandioso trabajo! Tus registros han quedado guardados. Nos vemos en la Sesión 4 para seguir cuidando tu mente."
    narrator "AURA+ sube de nivel, cuida tu mente."

    $ exportar_progreso_csv()
    jump Menu
