## ============================================================================
## PARE | FASE 2 = S1: TUTORIAL INTRODUCCIÓN A AURA+
## ============================================================================
## Diálogos nuevos del documento: SCRIP S1-S6_nuevos dialogos.docx
## Objetivo: Presentar el programa, sensibilizar y establecer vínculo.
## ============================================================================

label Fase2:
    # Introducción - bienvenida (vista aérea)
    scene bg vista_aerea with fade
    narrator "AURA+ sube de nivel, cuida tu mente."

    show geo at pos_cen_pop
    geo "¡Hola! Te damos la bienvenida al programa digital de acompañamiento preventivo para el riesgo suicida en adolescentes AURA plus (+), este espacio pensado para ayudarte a fortalecer tu bienestar psicológico y potenciar tus virtudes."
    geo "Yo soy Geo y seré tu guía a lo largo de este programa."

    # Actividad 1: Tarjeta digital de presentación
    scene bg salon_clases with fade
    show geo at pos_cen
    geo "Comenzaremos creando tu tarjeta digital de presentación. Escribe tu nombre y comparte cómo te gustaría que los demás te identifiquen en la comunidad AURA+."

    $ s1_tarjeta_identificacion = renpy.input("Ingresa tu nombre aquí:", default="", length=25)
    if not s1_tarjeta_identificacion.strip():
        $ s1_tarjeta_identificacion = "Participante"

    $ guardar_perfil_jugador(s1_tarjeta_identificacion, 2)

    # Pizarrón con el nombre
    scene bg pizarron with fade
    call screen pizarron_nombre_screen

    scene bg salon_clases with fade
    show geo at pos_cen_hop
    geo "¡Excelente! Tu tarjeta ya forma parte del muro del grupo."

    # Actividad 2: Metas
    show geo at pos_cen
    geo "Todo proyecto requiere de nuestra voluntad y motivación. ¿Qué te impulsó a unirte al programa AURA+ y qué esperas de esta experiencia?"

    menu:
        "Aprender a manejar el estrés o emociones difíciles":
            $ registrar_telemetry("S1_METAS", "Aprender a manejar el estrés o emociones difíciles", "asertividad", +2, 5.0)
            geo "Entendido. Manejar el estrés es una de nuestras metas principales."
        "Conocerme mejor y valorar mis fortalezas":
            $ registrar_telemetry("S1_METAS", "Conocerme mejor y valorar mis fortalezas", "amabilidad", +2, 5.0)
            geo "Conocerte mejor es el primer paso para sentirte bien contigo mismo."
        "Conectar con otros adolescentes y saber cómo pedir ayuda":
            $ registrar_telemetry("S1_METAS", "Conectar con otros adolescentes y saber cómo pedir ayuda", "amabilidad", +3, 5.0)
            geo "Pedir ayuda cuando lo necesites es una fortaleza, no una debilidad."

    geo "Tus respuestas quedarán registradas en tu Guía Digital del Participante para recordar tu punto de partida."

    # Actividad 3: Tres ejes centrales
    show geo at pos_cen
    geo "AURA+ se basa en la psicología positiva y busca potenciar tu bienestar a través de tres ejes centrales:"
    geo "1. Aprender a valorarte, reconocer tus capacidades y proponerte metas optimistas."
    geo "2. Desarrollar herramientas para afrontar problemas y disfrutar de experiencias positivas."
    geo "3. Fortalecer tus relaciones, servir a los demás y saber pedir ayuda cuando la necesites."

    show geo at pos_cen_hop
    geo "Además, en cada sesión practicaremos ejercicios de respiración y relajación para ayudarte a regular tu cuerpo y calmar tu mente."

    # Actividad 4: Compromisos de grupo
    show geo at pos_cen
    geo "Para que este programa sea un espacio seguro para todos, estableceremos compromisos de grupo:"
    geo "Respeto: Valorar las opiniones y vivencias de los demás sin juzgar."
    geo "Confidencialidad: Lo compartido dentro de la comunidad se mantiene protegido."
    geo "Asistencia y Práctica: Compromiso de realizar las actividades y poner en práctica los ejercicios."

    menu:
        "Acepto los acuerdos y firmo mi compromiso con el grupo AURA+.":
            $ registrar_telemetry("S1_ACUERDOS", "Acepto los acuerdos", "asertividad", +2, 5.0)
            geo "Gracias por tu compromiso."

    # Actividad 5: Respiración Natural Completa + minijuego 4x4
    scene bg jardin with fade
    show geo at pos_cen_hop
    geo "Para cerrar la sesión, realizaremos una pausa activa: la Respiración Natural Completa para reducir tensiones fisiológicas."

    call flujo_cuadrado_4x4_desde_fase

    geo "¡Muy bien! Has practicado la respiración en cuadro."

    # Actividad 6: Frasco de Pensamientos Positivos
    scene bg salon_clases with fade
    show geo at pos_cen_pop
    geo "Tu tarea de esta semana es el frasco de Pensamientos Positivos. Escribe tres frases positivas que te sean útiles para recordar aspectos valiosos de tu vida."

    $ s1_frase1 = renpy.input("Frase positiva 1:", default="", length=50)
    $ s1_frase2 = renpy.input("Frase positiva 2:", default="", length=50)
    $ s1_frase3 = renpy.input("Frase positiva 3:", default="", length=50)

    $ guardar_frases_urna(s1_frase1, s1_frase2, s1_frase3)

    show geo at pos_cen_hop
    geo "¡Excelente trabajo! Has completado la primera sesión. Tus frases quedarán guardadas en tu frasco digital para leerlas durante la semana."
    geo "Nos vemos en la sesión 2 para seguir fortaleciendo tu bienestar."

    # Cierre: leyenda
    narrator "AURA+ sube de nivel, cuida tu mente."

    $ guardar_perfil_jugador(s1_tarjeta_identificacion, 2)
    $ exportar_progreso_csv()

    jump Menu
