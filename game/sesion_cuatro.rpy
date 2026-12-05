define METAS_S4 = ['Organizar mi tiempo diario de estudio para evitar estresarme antes de las evaluaciones.', 'Crear el hábito de repasar materias difíciles 20 minutos al día.', 'Mantener mi espacio de estudio limpio y libre de distracciones.', 'Integrar 30 minutos de actividad física (caminar, deporte o baile) 3 veces por semana.', 'Mejorar mi rutina de sueño (dormir 7 a 8 horas fijas descansando el teléfono antes de acostarme).', 'Practicar los ejercicios de respiración o relajación muscular del programa al menos una vez al día.', 'Dedicar tiempo de calidad para conversar o realizar una actividad con mi familia sin pantallas.', 'Expresar gratitud o un comentario positivo a un amigo o familiar cercano.', 'Retomar el contacto con un amigo con quien no he hablado últimamente.', 'Retomar o practicar un pasatiempo que me genera felicidad (dibujar, tocar un instrumento, leer o cocinar).', 'Dedicar 10 minutos al día a escribir mis reflexiones o frases de ánimo.', 'Decir "no" o poner límites respetuosos cuando necesite mi propio espacio.']
define PASOS_S4 = [['Paso 1: Definir un horario fijo de 25 a 30 minutos diarios para revisar pendientes.', 'Paso 2: Apagar las notificaciones del celular mientras realizo mis tareas.', 'Paso 3: Preparar mi mochila y materiales la noche anterior.'], ['Paso 1: Programar una alarma recordatoria en mi teléfono para hacer ejercicio o pausar.', 'Paso 2: Dejar mi teléfono fuera de la cama 30 minutos antes de dormir.', 'Paso 3: Realizar mi pausa de relajación progresiva antes de acostarme.'], ['Paso 1: Elegir un momento del día (como la cena) para preguntar a mi familia cómo estuvo su día.', 'Paso 2: Planear una salida o actividad sencilla el fin de semana.', 'Paso 3: Enviar un mensaje de aprecio a una persona significativa para mí.'], ['Paso 1: Reservar 20 a 30 minutos del día 2 veces por semana para realizar mi pasatiempo favorito', 'Paso 2: Tener los materiales necesarios listos y a la mano para realizar mi pasatiempo favorito.', 'Paso 3: Registrar en mi Guía Digital cómo me sentí al terminar la actividad']]
define OBSTACULOS_S4 = [('Se me olvida realizar la actividad o lo postergo para después.', 'Configurar un recordatorio diario en el celular o colocar una nota adhesiva en un lugar visible de mi habitación.'), ('Siento cansancio, pereza o falta de energía al terminar el día.', 'Empezar por una meta muy pequeña de solo 5 a 10 minutos diarios e ir aumentando progresivamente.'), ('Me distraigo fácilmente con el celular, redes sociales o juegos.', 'Guardar el celular en otra habitación o usar una aplicación de bloqueo de notificaciones durante mi tiempo de enfoque.'), ('Me da pena o desconcierto iniciar la conversación con mi familia/amigos.', 'Empezar con una pregunta sencilla o compartir un detalle sobre cómo estuvo mi día.'), ('Tengo pensamientos de que no podré lograrlo o me sale mal al primer intento.', 'Practicar una autoafirmación positiva o leer una frase de mi frasco de Pensamientos Positivos para cambiar de perspectiva.')]

# S4: Mi prioridad hoy (metas)
# Archivo: sesion_cuatro.rpy

label s4:
    $ iniciar_sesion("s4")
    call intro_aura
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "¡Hola de nuevo! Te damos la bienvenida a la Sesión 4 de AURA plus (+). Hoy aprenderemos a canalizar nuestras motivaciones estableciendo metas a corto plazo y creando un plan claro para alcanzarlas paso a paso."
    geo "Antes de proyectar tus metas, liberaremos las tensiones del cuerpo con nuestra pausa de relajación."
    call escala_inicial("s4")
    call relajacion_s45
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "En la sesión anterior guardaste tus fortalezas en el cofre de los cumplidos. ¿Qué tan frecuente leíste tus frases en voz alta durante la semana?"
    # El guion no incluye retroalimentación para estas opciones.
    menu:
        "Leí mis cumplidos en voz alta diariamente y me sentí más seguro(a).":
            $ guardar("s4_revision", 'Leí mis cumplidos en voz alta diariamente y me sentí más seguro(a).')
        "Los leí un par de días cuando necesité un impulso de confianza.":
            $ guardar("s4_revision", 'Los leí un par de días cuando necesité un impulso de confianza.')
        "Me costó recordar leerlos, pero me comprometo a continuar esta semana.":
            $ guardar("s4_revision", 'Me costó recordar leerlos, pero me comprometo a continuar esta semana.')
    geo "¡Excelente trabajo! Recordar tus virtudes te da la energía necesaria para asumir nuevos retos."
    $ punto_guardado()
    geo "Tener metas claras nos da dirección y propósito. En la actividad Mi prioridad hoy definirás una meta personal a corto plazo y los pasos para lograrla."

    scene bg pizarron with fade
    show geo at pos_cen
    call screen seleccion('Elige una sola meta', ['Organizar mi tiempo diario de estudio para evitar estresarme antes de las evaluaciones.', 'Crear el hábito de repasar materias difíciles 20 minutos al día.', 'Mantener mi espacio de estudio limpio y libre de distracciones.', 'Integrar 30 minutos de actividad física (caminar, deporte o baile) 3 veces por semana.', 'Mejorar mi rutina de sueño (dormir 7 a 8 horas fijas descansando el teléfono antes de acostarme).', 'Practicar los ejercicios de respiración o relajación muscular del programa al menos una vez al día.', 'Dedicar tiempo de calidad para conversar o realizar una actividad con mi familia sin pantallas.', 'Expresar gratitud o un comentario positivo a un amigo o familiar cercano.', 'Retomar el contacto con un amigo con quien no he hablado últimamente.', 'Retomar o practicar un pasatiempo que me genera felicidad (dibujar, tocar un instrumento, leer o cocinar).', 'Dedicar 10 minutos al día a escribir mis reflexiones o frases de ánimo.', 'Decir "no" o poner límites respetuosos cuando necesite mi propio espacio.'], 1, 1, 'Guardar')
    $ guardar("s4_meta", _return)
    $ indice = METAS_S4.index(_return[0]) // 3
    call screen seleccion("Selecciona 2 o 3 pasos que seguirás esta semana", PASOS_S4[indice], 2, 3, "Continuar")
    $ guardar("s4_pasos", _return)
    $ punto_guardado()
    call screen tarjetas(OBSTACULOS_S4, "Guardar en mi Plan de Metas")
    geo "¡Grandioso! Al dividir tus objetivos en pequeños pasos, alcanzarlos se vuelve mucho más sencillo."
    $ punto_guardado()
    geo "Conocer las metas de otros jóvenes nos inspira a perseverar en nuestros propios planes."

    scene bg pizarron with fade
    hide geo
    centered "No estás solo(a): Lo que compartieron tus compañeros"
    camila "Mi objetivo fue dedicar 15 minutos diarios a tocar la guitarra antes de empezar la tarea; me ayudó a liberar la tensión del día y a concentrarme más rápido después."
    mateo "Mi meta fue cenar en la mesa con mi familia sin revisar el celular durante 3 días seguidos; hablar con ellos de cosas divertidas me hizo sentir más acompañado y de buen humor."
    sofia "Mi meta fue salir a caminar 20 minutos tres tardes a la semana sin llevar el teléfono; al principio me daba flojera, pero desconectarme un rato me ayudó a despejar la mente y dormir mucho mejor."
    call screen campo('¿Qué estrategia de tus compañeros te sirve de inspiración para cumplir tu meta?', 'Guardar', False)
    $ guardar("s4_comunidad", _return)
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "Tu compromiso esta semana será poner en marcha las acciones de tu plan de metas y registrar tu experiencia en la Guía Digital:"
    call screen lista('Lista de comprobación', ['Ejecución del Plan: Realizar diariamente los pasos definidos para tu meta a corto plazo.', 'Registro de Vivencia: Escribir en tu Guía Digital cómo te has sentido con esta experiencia.', 'Pausa de Relajación: Practicar el ejercicio de relajación muscular o respiración profunda.'], 'Continuar')
    geo "¡Felicitaciones por completar la Sesión 4! Antes de terminar, responde brevemente a estas preguntas en tu pantalla:"
    call evaluacion_final("s4")
    geo "¡Grandioso trabajo! Tus registros han quedado guardados. Nos vemos en la Sesión 5 para trabajar tu crecimiento personal."

    $ terminar_sesion("s4")
    call cierre_aura
    jump Menu
