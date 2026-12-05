# S3: Autoaceptación y el reflejo en el espejo
# Archivo: sesion_tres.rpy

label s3:
    $ iniciar_sesion("s3")
    call intro_aura
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "¡Hola de nuevo! Te damos la bienvenida a la Sesión 3 del programa digital de acompañamiento AURA plus (+). Hoy daremos un paso muy especial enfocado en la autoaceptación, reconociendo tus virtudes, talentos y aprendiendo a valorar lo grandioso(a) que eres."
    geo "Antes de explorar tus fortalezas, conectaremos con nuestro cuerpo y liberaremos tensiones a través de nuestra pausa de Relajación Progresiva."
    call escala_inicial("s3")
    call relajacion_s3
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "Durante esta semana practicaste la Línea de Tiempo Positiva y tu Detector de Optimismo diario. ¿Cómo te fue al realizar tus tareas en casa?"

    scene bg pizarron with fade
    show geo at pos_cen
    menu:
        "Pude registrar mis momentos positivos diariamente con facilidad.":
            $ guardar("s3_revision", 'Pude registrar mis momentos positivos diariamente con facilidad.')
            geo "¡Qué excelente constancia estás logrando! Entrenar a tu mente para identificar lo bueno de cada día de forma natural es una de las mejores herramientas para construir bienestar. Reconocer esos pequeños detalles te demuestra que siempre hay motivos para sonreír. ¡Sigue así!"
        "Me costó trabajo recordar escribir mis momentos positivos, pero lo intenté.":
            $ guardar("s3_revision", 'Me costó trabajo recordar escribir mis momentos positivos, pero lo intenté.')
            geo "¡Tu esfuerzo vale muchísimo! Crear un hábito nuevo requiere tiempo y práctica, por lo que es completamente normal que a veces se nos pase. Lo verdaderamente importante es que mantuviste la intención y lo intentaste con paciencia. ¡Cada día es una nueva oportunidad!"
        "Me sirvió mucho para cambiar mi estado de ánimo durante el día.":
            $ guardar("s3_revision", 'Me sirvió mucho para cambiar mi estado de ánimo durante el día.')
            geo "¡Ese es el poder del enfoque positivo! Comprobar que puedes transformar tu estado de ánimo al recordar o anotar un momento agradable te demuestra el gran control que tienes sobre tus emociones. ¡Tienes una herramienta maravillosa en tus manos!"
    call screen campo('Comenta tus dificultades o logros', 'Guardar', True)
    $ guardar("s3_comentario", _return)
    geo "¡Excelente esfuerzo! Recuerda que entrenar la mente para reconocer lo bueno es un hábito que se fortalece día a día."
    $ punto_guardado()
    geo "La autoaceptación es la capacidad de valorar tus características con satisfacción y tranquilidad. Imagina por un momento que estás frente a un espejo especial que solo refleja los aspectos positivos de ti como persona."

    scene bg pizarron with fade
    show geo at pos_cen
    geo "¿Qué crees que diría ese espejo sobre ti? (Si tuvieras un espejo que solo muestra tus virtudes, cualidades y capacidades positivas)"
    call screen campo('Escribe aquí lo que el espejo positivo diría sobre ti', 'Guardar en mi Guía Digital', False)
    $ guardar("s3_espejo", _return)
    geo "¡Hermosas palabras! Todo lo que escribiste refleja tu valor real como persona."
    $ punto_guardado()
    geo "Nadie conoce tan bien como tú tus habilidades, valores y talentos. En esta actividad vamos a guardar tus fortalezas en tu cofre de cosas chidas sobre ti."

    scene bg pizarron with fade
    show geo at pos_cen
    call screen seleccion('Mis virtudes y características positivas', ['Amabilidad', 'Autocontrol', 'Buen Corazón', 'Buen oyente', 'Confiabilidad', 'Constancia', 'Creatividad', 'Curiosidad', 'Empatía', 'Generosidad', 'Gratitud', 'Honestidad', 'Humildad', 'Optimismo', 'Respeto', 'Sentido del humor', 'Superación', 'Trabajo en Equipo', 'Valentía'], 1, 19, 'Guardar')
    $ guardar("s3_virtudes", _return)
    geo "Elaboración de mis halagos personales con base en tus cualidades, escribe 3 frases para halagarte a ti mismo(a) como si te las dijera alguien que te aprecia mucho: Por ejemplo: “Eres una persona perseverante que no se rinde ante los problemas y siempre encuentra la manera de salir adelante.”"
    call screen campo('Halago 1', 'Guardar en mi cofre de cosas chidas sobre mí', False)
    $ guardar("s3_cofre_1", _return)
    call screen campo('Halago 2', 'Guardar en mi cofre de cosas chidas sobre mí', False)
    $ guardar("s3_cofre_2", _return)
    call screen campo('Halago 3', 'Guardar en mi cofre de cosas chidas sobre mí', False)
    $ guardar("s3_cofre_3", _return)
    geo "¡Tus halagos han quedado protegidos en tu cofre! Podrás acudir a ellos siempre que necesites recordar tus fortalezas."
    $ punto_guardado()
    geo "Socializar y leer las vivencias de la comunidad nos ayuda a comprender que todos tenemos virtudes únicas y compartimos inquietudes similares."

    scene bg pizarron with fade
    hide geo
    centered "No estás solo(a): Lo que compartieron tus compañeros"
    camila "Al principio me daba un poco de pena halagarme a mí misma, pero al escribirlo sentí paz y me di cuenta de que valgo mucho."
    mateo "Descubrí que a veces soy muy duro conmigo mismo. Ver mi reflejo positivo me ayudó a recordar mis virtudes."
    sofia "Guardar mis halagos en el cofre me hace sentir más segura para enfrentar días difíciles."
    call screen campo('¿Qué aprendizaje o perspectiva positiva te llevas al conocer las vivencias de tus compañeros?', 'Guardar', False)
    $ guardar("s3_comunidad", _return)
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "Para mantener activos estos aprendizajes durante la semana, realizaremos tres actividades en tu Guía Digital:"
    call screen lista('Lista de comprobación semanal', ['Lectura de cosas chidas sobre tí: Leer para ti en voz alta al menos uno de tus halagos guardados en el cofre cada día.', 'Pausa de Relajación: Practicar la relajación progresiva para liberar tensiones fisiológicas.', 'Registro de Ánimo: Anotar tu estado de ánimo diario en la Guía Digital.'], 'Continuar')
    geo "¡Felicitaciones por completar la Sesión 3! Antes de despedirnos, responde brevemente a estas preguntas en tu pantalla:"
    call evaluacion_final("s3")
    geo "¡Grandioso trabajo! Tus registros han quedado guardados. Nos vemos en la Sesión 4 para seguir cuidando tu mente."

    $ terminar_sesion("s3")
    call cierre_aura
    jump Menu
