# S1 Tutorial Introducción a AURA+
# Archivo: sesion_uno.rpy

label s1:
    $ iniciar_sesion("s1")
    call intro_aura
    $ punto_guardado()

    scene bg calle with fade
    pause 2.0

    scene bg salon with fade
    show geo at pos_cen
    geo "¡Hola! Te damos la bienvenida al programa digital de acompañamiento preventivo para el riesgo suicida en adolescentes AURA plus (+), este espacio pensado para ayudarte a fortalecer tu bienestar psicológico y potenciar tus virtudes. Yo soy Geo y seré tu guía a lo largo de este programa."

    scene bg pizarron with fade
    show geo at pos_cen
    geo "Comenzaremos creando tu tarjeta digital de presentación, escribe tu nombre y comparte cómo te gustaría que los demás te identifiquen en la comunidad AURA+"
    call screen campo("Ingresa tu nombre aquí", "Guardar en mi Guía Digital", False)
    $ persistent.nombre = _return
    $ renpy.save_persistent()
    geo "¡Excelente! Tu tarjeta ya forma parte del muro del grupo."
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "Todo proyecto requiere de nuestra voluntad y motivación. ¿Qué te impulsó a unirte al programa AURA+ y qué esperas de esta experiencia?"

    scene bg pizarron with fade
    show geo at pos_cen
    call screen seleccion('Elige tus metas', ['Aprender a manejar el estrés o emociones difíciles', 'Conocerme mejor y valorar mis fortalezas', 'Conectar con otros adolescentes y saber cómo pedir ayuda'], 0, 3, 'Guardar')
    $ guardar("s1_metas", _return)
    call screen campo('Escribe tus expectativas personales', 'Guardar', True)
    $ guardar("s1_expectativas", _return)
    geo "Tus respuestas quedarán registradas en tu Guía Digital del Participante para recordar tu punto de partida."
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "AURA+ se basa en la psicología positiva y busca potenciar tu bienestar a través de tres ejes centrales:"

    scene bg pizarron with fade
    show geo at pos_cen
    call screen lista('Tres ejes de AURA+', ['Aprender a valorarte, reconocer tus capacidades y proponerte metas optimistas.', 'Desarrollar herramientas para afrontar problemas y disfrutar de experiencias positivas.', 'Fortalecer tus relaciones, servir a los demás y saber pedir ayuda cuando la necesites.'], 'Continuar')

    scene bg salon with fade
    show geo at pos_cen
    geo "Además, en cada sesión practicaremos ejercicios de respiración y relajación para ayudarte a regular tu cuerpo y calmar tu mente."
    $ punto_guardado()
    geo "Para que este programa sea un espacio seguro para todos, estableceremos compromisos de grupo"

    scene bg pizarron with fade
    show geo at pos_cen
    call screen lista('Compromisos de grupo', ['Respeto: Valorar las opiniones y vivencias de los demás sin juzgar.', 'Confidencialidad: Lo compartido dentro de la comunidad se mantiene protegido.', 'Asistencia y Práctica: Compromiso de realizar las actividades y poner en práctica los ejercicios.'], 'Acepto los acuerdos y firmo mi compromiso con el grupo AURA+.')
    $ guardar("s1_acuerdos", True)
    $ punto_guardado()

    scene bg jardin with fade
    show geo at pos_cen
    geo "Para cerrar la sesión, realizaremos una pausa activa: la Respiración Natural Completa para reducir tensiones fisiológicas."
    call respiracion_natural
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "Tu tarea de esta semana es el frasco de Pensamientos Positivos. Escribe tres frases positivas que te sean útiles para recordar aspectos valiosos de tu vida."

    scene bg pizarron with fade
    show geo at pos_cen
    call screen campo('Frase positiva 1', 'Guardar', False)
    $ guardar("s1_frasco_1", _return)
    call screen campo('Frase positiva 2', 'Guardar', False)
    $ guardar("s1_frasco_2", _return)
    call screen campo('Frase positiva 3', 'Guardar', False)
    $ guardar("s1_frasco_3", _return)

    scene bg salon with fade
    show geo at pos_cen
    geo "¡Excelente trabajo! Has completado la primera sesión. Tus frases quedarán guardadas en tu frasco digital para leerlas durante la semana. Nos vemos en la sesión 2 para seguir fortaleciendo tu bienestar."

    $ terminar_sesion("s1")
    call cierre_aura
    jump Menu
