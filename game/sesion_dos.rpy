# S2: Optimismo y línea de vida positiva
# Archivo: sesion_dos.rpy

label s2:
    $ iniciar_sesion("s2")
    call intro_aura
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "¡Hola de nuevo! Qué alegría tenerte de vuelta en el programa digital AURA plus (+) . Hoy iniciaremos nuestra Sesión 2 , enfocada en entrenar nuestra mente para reconocer lo positivo de nuestra historia y cultivar el optimismo."
    geo "Antes de explorar tus recuerdos, prepararemos nuestro cuerpo y mente liberando tensiones acumuladas a través de un ejercicio de Relajación Progresiva ."
    call relajacion_s2
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "En la sesión anterior guardaste frases de ánimo en tu frasco de Pensamientos Positivos . ¿Qué tan útil te resultó leerlas durante la semana?"

    scene bg pizarron with fade
    show geo at pos_cen
    menu:
        "Las leí en voz alta diariamente y me dieron tranquilidad.":
            $ guardar("s2_revision", 'Las leí en voz alta diariamente y me dieron tranquilidad.')
            geo "¡Qué fantástico resultado! Leer tus frases en voz alta todos los días es una forma muy poderosa de reforzar tu autoestima y entrenar a tu mente para enfocarse en lo positivo. Experimentar esa tranquilidad es la recompensa de tu constancia. ¡Sigue alimentando ese gran hábito!"
        "Las leí un par de días cuando me sentí estresado.":
            $ guardar("s2_revision", 'Las leí un par de días cuando me sentí estresado.')
            geo "¡Excelente uso de tus recursos! Acudir a tus frases de ánimo justo en los momentos de estrés demuestra una gran capacidad para autorregularte y cuidar tu bienestar. Recuerda que tu frasco es precisamente una herramienta de apoyo disponible siempre que necesites un respiro."
        "Me costó recordar leerlas, pero quiero volver a intentarlo.":
            $ guardar("s2_revision", 'Me costó recordar leerlas, pero quiero volver a intentarlo.')
            geo "¡Tu disposición a volver a intentarlo vale muchísimo! Construir un hábito nuevo toma tiempo y es completamente normal que al principio se nos olvide. Lo verdaderamente importante es que te tratas con paciencia y te das una nueva oportunidad. ¡Vamos paso a paso!"

    scene bg salon with fade
    show geo at pos_cen
    geo "¡Muy bien! Recuerda que entrenar el pensamiento positivo es un hábito que se fortalece poco a poco."
    $ punto_guardado()
    geo "Nuestra mente a veces recuerda primero los momentos difíciles. Hoy utilizaremos la Línea de Tiempo Positiva para enfocar nuestra atención únicamente en tus vivencias agradables, logros y momentos alegres."

    scene bg pizarron with fade
    show geo at pos_cen
    call screen campo('Infancia: (Escribe un recuerdo alegre o logro escolar)', 'Guardar en mi Guía Digital', False)
    $ guardar("s2_linea_infancia", _return)
    call screen campo('Etapa Escolar / Secundaria: (Escribe un momento divertido o una amistad especial)', 'Guardar en mi Guía Digital', False)
    $ guardar("s2_linea_escolar", _return)
    call screen campo('Etapa Reciente / Actualidad: (Escribe un evento positivo de los últimos meses)', 'Guardar en mi Guía Digital', False)
    $ guardar("s2_linea_actual", _return)
    geo "¡Excelente! Cada estrella en tu línea representa tu capacidad para experimentar alegría y superar retos."
    $ punto_guardado()
    geo "El optimismo también se practica en el presente. Con el Detector de Optimismo , identificaremos un hecho positivo que te haya ocurrido el día de hoy."

    scene bg pizarron with fade
    show geo at pos_cen
    call screen campo('¿Qué situación positiva ocurrió hoy? (Ejemplo: Una conversación agradable, un buen desayuno, entender un tema complejo).', 'Guardar', False)
    $ guardar("s2_hecho", _return)
    call screen campo('¿Cómo te hizo sentir ese momento?', 'Registrar en mi Detector de Optimismo', False)
    $ guardar("s2_sentir", _return)
    geo "Aprender a valorar estos detalles cotidianos construye un 'escudo' de bienestar frente al estrés."
    $ punto_guardado()

    scene bg pizarron with fade
    show geo at pos_cen
    geo "Socializar nuestras reflexiones nos ayuda a notar que todos compartimos momentos valiosos."

    scene bg pizarron with fade
    hide geo
    centered "No estás solo(a): Lo que compartieron tus compañeros"
    camila "Pensé que no tenía recuerdos felices, pero al armar la línea me di cuenta de que sí he vivido momentos muy bonitos."
    mateo "Poner cosas sencillas como reírme con un amigo me hizo sentir que mi día valió la pena."
    sofia "Poner cosas sencillas como reírme con un amigo me hizo sentir que mi día valió la pena."
    call screen campo('¿Qué aprendizaje o perspectiva positiva te llevas al leer a tus compañeros?', 'Guardar', False)
    $ guardar("s2_comunidad", _return)
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "Para mantener activos estos aprendizajes durante la semana, realizaremos tres actividades en tu Guía Digital :"
    call screen lista('Lista de comprobación semanal', ['Relajación Progresiva: Realizar el ejercicio de respiración y tensión muscular diariamente.', 'Frases Visibles: Colocar tus frases positivas en lugares donde las veas todos los días.', 'Registro Diario: Anotar al menos un hecho positivo cada día en tu Guía Digital.'], 'Continuar')
    geo "¡Felicitaciones por completar la Sesión 2! Antes de terminar, responde brevemente a estas preguntas en tu pantalla:"
    call evaluacion_final("s2")
    geo "¡Grandioso trabajo! Tus registros han quedado guardados. Nos vemos en la Sesión 3 para trabajar en la autoaceptación y el reflejo en el espejo."

    $ terminar_sesion("s2")
    call cierre_aura
    jump Menu
