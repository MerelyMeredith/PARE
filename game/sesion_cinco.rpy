define GIROS_S5 = {'Dejar mis tareas o el estudio para el último momento de la noche o la madrugada.': ('Planificar mis actividades y comenzar mis deberes con tiempo para evitar el estrés.', 'Avanzar 20 minutos en mis tareas al llegar a casa antes de revisar mis redes sociales.'), 'Reaccionar con enojo, gritar o responder de mala gana cuando me critican o algo me sale mal.': ('Escuchar con serenidad, hacer una pausa para calmarme y responder de forma respetuosa.', 'Respirar tres veces profundamente o pedir 2 minutos a solas antes de contestar cuando sienta molestia.'), 'Pensar frecuentemente "no puedo", "me va a salir mal" o compararme negativamente con otros.': ('Confiar en mis capacidades, valorar mi propio esfuerzo y ver los errores como aprendizajes.', 'Cambiar en mi mente la frase "no puedo" por "voy a intentarlo paso a paso" cada vez que enfrente un reto.'), 'Aislarme en mi cuarto y responder con desinterés cuando mi familia quiere conversar conmigo.': ('Mantener una actitud abierta, colaborativa y dispuesta a convivir con mis seres queridos.', 'Salir de mi habitación para cenar en la mesa y compartir una anécdota de mi día con mi familia.'), 'Quedarme desvelándome con el celular en la cama hasta muy tarde.': ('Priorizar mi descanso y cuidar mi energía diaria con mejores hábitos de sueño.', 'Dejar el teléfono fuera de mi alcance 30 minutos antes de acostarme y colocar una alarma fija para dormir')}

# S5: Giro de 180 grados
# Archivo: sesion_cinco.rpy

label s5:
    $ iniciar_sesion("s5")
    call intro_aura
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "¡Te damos la bienvenida a la Sesión 5 de AURA+! Hoy exploraremos el crecimiento personal mediante la dinámica Giro de 180 grados, aprendiendo a transformar hábitos o pensamientos que no te ayudan en actitudes positivas."
    geo "Para iniciar con mente abierta, realizaremos nuestra pausa de Relajación Progresiva y registraremos tu estado de ánimo inicial."
    call escala_inicial("s5")
    call relajacion_s45
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "En la sesión anterior diseñaste un plan para tu meta a corto plazo. ¿Cómo te sentiste al realizar los primeros pasos durante la semana?"

    scene bg pizarron with fade
    show geo at pos_cen
    menu:
        "Avancé en mis pasos y me sentí satisfecho(a) con mis logros.":
            $ guardar("s5_revision", 'Avancé en mis pasos y me sentí satisfecho(a) con mis logros.')
            geo "¡Excelente trabajo! Sentir satisfacción por tus avances demuestra que cada pequeño paso cuenta. Reconocer y celebrar tus propios logros fortalece tu confianza para seguir alcanzando todo lo que te propones. ¡Mantén esa energía!"
        "Encontré algunos obstáculos, pero ajusté mi plan para continuar.":
            $ guardar("s5_revision", 'Encontré algunos obstáculos, pero ajusté mi plan para continuar.')
            geo "¡Eso es resiliencia en acción! Ajustar tu estrategia frente a un problema es una habilidad valiosísima. Los obstáculos no significan que hayas fallado, sino que tuviste la capacidad de recalcular el camino para seguir adelante con más sabiduría."
        "Me costó trabajo empezar, pero volveré a intentarlo esta semana.":
            $ guardar("s5_revision", 'Me costó trabajo empezar, pero volveré a intentarlo esta semana.')
            geo "¡Tu disposición a volver a intentarlo es lo más importante! Es completamente normal tener días de poco ánimo o sentir que cuesta arrancar. Lo valioso es que te das una nueva oportunidad sin juzgarte. Recuerda que el crecimiento personal es un proceso gradual a tu propio ritmo."

    scene bg salon with fade
    show geo at pos_cen
    geo "Sin importar en qué punto del camino te encuentres hoy, lo fundamental es que continúas aquí cuidando de ti y aprendiendo de cada experiencia."
    $ punto_guardado()
    geo "Transformar lo que no nos gusta requiere determinación. En la actividad Giro de 180 grados, identificarás un aspecto que deseas cambiar y la actitud positiva opuesta para dar ese giro."

    scene bg pizarron with fade
    show geo at pos_cen
    call screen seleccion('Selecciona solo un hábito a cambiar', ['Dejar mis tareas o el estudio para el último momento de la noche o la madrugada.', 'Reaccionar con enojo, gritar o responder de mala gana cuando me critican o algo me sale mal.', 'Pensar frecuentemente "no puedo", "me va a salir mal" o compararme negativamente con otros.', 'Aislarme en mi cuarto y responder con desinterés cuando mi familia quiere conversar conmigo.', 'Quedarme desvelándome con el celular en la cama hasta muy tarde.'], 1, 1, 'Continuar')
    $ guardar("s5_habito", _return)
    $ giro, accion = GIROS_S5[_return[0]]
    centered "El giro 180°:\n[giro]"
    centered "Acción de cambio:\n[accion]"
    call screen campo('¿Qué hábito deseas transformar esta semana?', 'Guardar', False)
    $ guardar("s5_habito_propio", _return)
    call screen campo('Tu Giro de 180° (La actitud positiva opuesta)', 'Guardar', False)
    $ guardar("s5_giro", _return)
    call screen campo('¿Qué acción concreta harás diferente desde hoy?', 'Registrar mi Giro de 180°', False)
    $ guardar("s5_accion", _return)
    geo "¡Excelente decisión! Reconocer lo que podemos mejorar es el primer paso para crecer como persona."
    $ punto_guardado()

    scene bg pizarron with fade
    hide geo
    centered "No estás solo(a): Lo que compartieron tus compañeros"
    camila "Decidí cambiar mi hábito de responder de mala gana a mis papás; dar el giro de 180° me ayudó a tener una semana más tranquila en casa."
    mateo "Transformé mi pensamiento de 'no puedo' por 'voy a intentarlo paso a paso' y me sentí con menos miedo."
    sofia "Dejé de desvelarme con el celular en la cama y empecé a dejarlo lejos antes de dormir; descansar bien me ayudó a andar de mejor humor y con mucha más energía en la escuela."
    call screen campo('¿Cómo te sientes al tomar la iniciativa de cambiar un aspecto personal?', 'Guardar', False)
    $ guardar("s5_comunidad", _return)
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "Tu tarea esta semana será registrar en tu Guía Digital las acciones que has empezado a cambiar para lograr tu transformación:"
    call screen lista('Lista de comprobación', ['Acciones de cambio: Anotar las conductas diferentes que realizaste en la semana.', 'Registro emocional: Describir cómo te has sentido con esta experiencia de transformación.', 'Pausa de relajación: Practicar tu rutina de relajación o respiración.'], 'Continuar')
    geo "¡Felicitaciones por completar la Sesión 5! Antes de terminar, responde brevemente a estas preguntas en tu pantalla:"
    call evaluacion_final("s5")
    geo "¡Felicitaciones por completar la Sesión 5! Nos vemos en el próximo módulo para explorar el control emocional y la capacidad de disfrute."

    $ terminar_sesion("s5")
    call cierre_aura
    jump Menu
