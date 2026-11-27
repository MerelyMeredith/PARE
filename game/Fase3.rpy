## ============================================================================
## PARE | FASE 3 = S2: FORTALECIENDO EL OPTIMISMO Y LA LÍNEA DE VIDA POSITIVA
## ============================================================================
## Diálogos nuevos del documento: SCRIP S1-S6_nuevos dialogos.docx
## ============================================================================

label Fase3:
    $ guardar_perfil_jugador(perfil_nombre, 3)

    # Bienvenida
    scene bg vista_aerea with fade
    narrator "AURA+ sube de nivel, cuida tu mente."
    scene bg salon_clases with fade
    show geo at pos_cen_pop
    geo "¡Hola de nuevo! Qué alegría tenerte de vuelta en el programa digital AURA plus (+). Hoy iniciaremos nuestra Sesión 2, enfocada en entrenar nuestra mente para reconocer lo positivo de nuestra historia y cultivar el optimismo."

    # Relajación progresiva
    show geo at pos_cen
    geo "Antes de explorar tus recuerdos, prepararemos nuestro cuerpo y mente liberando tensiones acumuladas a través de un ejercicio de Relajación Progresiva."
    scene bg jardin with fade
    narrator "Manos: Empuña fuertemente tus dedos... tensiona... ahora relaja."
    narrator "Brazos: Lleva los codos hacia atrás... tensiona... ahora relaja."
    narrator "Cabeza y cuello, ojos, boca, hombros, estómago, piernas y pies... tensiona... ahora relaja."
    show geo at pos_cen_hop
    geo "Disfruta de esta sensación de tranquilidad. Respira hondo y, cuando estés listo, abre los ojos."

    # Revisión del frasco
    scene bg salon_clases with fade
    show geo at pos_cen
    geo "En la sesión anterior guardaste frases de ánimo en tu frasco de Pensamientos Positivos. ¿Qué tan útil te resultó leerlas durante la semana?"
    menu:
        "Las leí en voz alta diariamente y me dieron tranquilidad.":
            $ registrar_telemetry("S2_FRASCO", "Las leí diariamente", "asertividad", +2, 5.0)
            geo "¡Qué fantástico resultado! Leer tus frases en voz alta todos los días es una forma muy poderosa de reforzar tu autoestima."
        "Las leí un par de días cuando me sentí estresado.":
            $ registrar_telemetry("S2_FRASCO", "Las leí en momentos de estrés", "asertividad", +2, 5.0)
            geo "¡Excelente uso de tus recursos! Acudir a tus frases en momentos de estrés demuestra una gran capacidad para autorregularte."
        "Me costó recordar leerlas, pero quiero volver a intentarlo.":
            $ registrar_telemetry("S2_FRASCO", "Quiero volver a intentarlo", "amabilidad", +2, 5.0)
            geo "¡Tu disposición a volver a intentarlo vale muchísimo! Construir un hábito toma tiempo. Vamos paso a paso."

    geo "¡Muy bien! Recuerda que entrenar el pensamiento positivo es un hábito que se fortalece poco a poco."

    # Línea de tiempo positiva
    show geo at pos_cen
    geo "Nuestra mente a veces recuerda primero los momentos difíciles. Hoy utilizaremos la Línea de Tiempo Positiva para enfocar nuestra atención únicamente en tus vivencias agradables, logros y momentos alegres."
    $ s2_infancia = renpy.input("Infancia: escribe un recuerdo alegre o logro escolar:", default="", length=60)
    $ s2_secundaria = renpy.input("Secundaria: escribe un momento divertido o amistad especial:", default="", length=60)
    $ s2_actual = renpy.input("Actualidad: escribe un evento positivo de los últimos meses:", default="", length=60)
    show geo at pos_cen_hop
    geo "¡Excelente! Cada estrella en tu línea representa tu capacidad para experimentar alegría y superar retos."

    # Detector de optimismo
    show geo at pos_cen
    geo "El optimismo también se practica en el presente. Con el Detector de Optimismo, identifica un hecho positivo que te haya ocurrido hoy."
    $ s2_positivo_hoy = renpy.input("¿Qué situación positiva ocurrió hoy?", default="", length=60)
    $ s2_sentimiento = renpy.input("¿Cómo te hizo sentir ese momento?", default="", length=60)
    geo "Aprender a valorar estos detalles cotidianos construye un 'escudo' de bienestar frente al estrés."

    # Reflexiones comunitarias
    geo "No estás solo(a): Camila dice: 'Pensé que no tenía recuerdos felices, pero al armar la línea me di cuenta de que sí he vivido momentos muy bonitos.'"
    geo "Mateo dice: 'Poner cosas sencillas como reírme con un amigo me hizo sentir que mi día valió la pena.'"
    $ s2_aprendizaje = renpy.input("¿Qué aprendizaje positivo te llevas al leer a tus compañeros?", default="", length=60)

    # Lista de comprobación semanal
    geo "Para mantener activos estos aprendizajes durante la semana:"
    geo "Relajación Progresiva: realiza el ejercicio diariamente."
    geo "Frases Visibles: coloca tus frases en lugares donde las veas todos los días."
    geo "Registro Diario: anota al menos un hecho positivo cada día en tu Guía Digital."

    # Escalas finales
    show geo at pos_cen_hop
    geo "¡Felicitaciones por completar la Sesión 2! ¿Cómo te sientes después de la sesión?"
    menu:
        "Bien (8-10)":
            $ registrar_telemetry("S2_ESCALA", "Bien", "amabilidad", +1, 5.0)
        "Regular (5-7)":
            $ registrar_telemetry("S2_ESCALA", "Regular", "asertividad", +1, 5.0)
        "Mal (1-4)":
            $ registrar_telemetry("S2_ESCALA", "Mal", "evitacion", +1, 5.0)

    geo "¡Grandioso trabajo! Tus registros han quedado guardados. Nos vemos en la Sesión 3 para trabajar en la autoaceptación y el reflejo en el espejo."
    narrator "AURA+ sube de nivel, cuida tu mente."

    $ exportar_progreso_csv()
    jump Menu
