# S6: Control emocional
# Archivo: sesion_seis.rpy

label s6:
    $ iniciar_sesion("s6")
    call intro_aura
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "¡Hola de nuevo! Te damos la bienvenida a la Sesión 6 de AURA plus (+). Hoy iniciaremos el eje de Control Emocional, aprendiendo a conectar con la capacidad de disfrutar y valoración de momentos felices."
    geo "Para iniciar con mente abierta, realizaremos una técnica especial para liberar la tensión del cuerpo y registraremos tu estado de ánimo inicial."
    call escala_inicial("s6")
    call entrenamiento_autogeno
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "En la sesión anterior iniciaste tu Giro de 180 grados. ¿Cómo te fue poniendo en práctica tus acciones de cambio durante la semana?"

    scene bg pizarron with fade
    show geo at pos_cen
    menu:
        "Logré realizar mis acciones de cambio y me sentí con mayor bienestar.":
            $ guardar("s6_revision", 'Logré realizar mis acciones de cambio y me sentí con mayor bienestar.')
            geo "¡Qué gran alegría! Experimentar este bienestar es la prueba de que tienes el poder de transformar tus hábitos. Reconocer que tus propias decisiones generan un cambio positivo en cómo te sientes refuerza tu fortaleza interior. ¡Sigue adelante con esa misma determinación!"
        "Intenté cambiar mis respuestas impulsivas y noté mejoras en mis relaciones.":
            $ guardar("s6_revision", 'Intenté cambiar mis respuestas impulsivas y noté mejoras en mis relaciones.')
            geo "¡Un avance enorme! Pausar e intentar responder con serenidad en lugar de reaccionar demuestra una gran madurez emocional. Notar cómo mejora la convivencia con las personas que te rodean te confirma que el esfuerzo vale totalmente la pena."
        "Me costó trabajo mantener el hábito, pero continuaré practicándolo.":
            $ guardar("s6_revision", 'Me costó trabajo mantener el hábito, pero continuaré practicándolo.')
            geo "¡Esa actitud de perseverancia es valiosísima! Cambiar un hábito lleva tiempo y es completamente normal tener días difíciles. Lo importante es que no te rindes y sigues intentándolo con paciencia y autocompasión. Cada nuevo intento suma a tu crecimiento."

    scene bg salon with fade
    show geo at pos_cen
    geo "Recuerda que la transformación personal no ocurre de la noche a la mañana: se construye paso a paso con cada pequeña decisión que tomas a tu favor."
    $ punto_guardado()
    geo "El autocuidado implica dedicar tiempo a las actividades que nos apasionan. En la actividad Mis gustos al rescate, elaborarás un listado de las cosas que más disfrutas hacer independientemente del tiempo o recursos."

    scene bg pizarron with fade
    show geo at pos_cen
    geo "Elige 3 actividades de la lista que más disfrutes realizar para armar tu Kit de Recarga Emocional."
    call screen seleccion('Marca 3 casillas', ['Dibujar, pintar, bocetear o hacer lettering.', 'Escuchar mi música favorita o armar una playlist.', 'Tocar un instrumento musical o cantar a todo volumen.', 'Escribir cuentos, poemas, canciones o journaling.', 'Tomar fotografías o editar imágenes creativas.', 'Jugar fútbol, básquetbol o practicar mi deporte favorito.', 'Salir a dar un paseo en bicicleta, patineta o caminar al parque.', 'Bailar mis canciones favoritas en mi habitación.', 'Hacer estiramientos o rutinas sencillas de ejercicio.', 'Estar en contacto con la naturaleza o cuidar plantas.', 'Jugar mi videojuego favorito (en consola, PC o celular).', 'Ver una película, serie o videos entretenidos.', 'Leer un libro, cómic, manga o novela gráfica.', 'Escuchar un podcast sobre temas de mi interés.', 'Armar rompecabezas, juegos de mesa o sopas de letras.', 'Pasear, jugar o acariciar a mi mascota.', 'Cocinar o preparar un postre o snack especial.', 'Platicar o salir con mis amigos a conversar y reírnos.', 'Tomar un baño relajante o tener un momento de descanso a solas.', 'Compartir una comida rica con mi familia sin prisas.'], 3, 3, 'Guardar en mi Kit de recarga emocional')
    $ guardar("s6_kit", _return)
    $ punto_guardado()
    geo "Recordar momentos de alegría revive emociones positivas. En la actividad ¿Por qué estaba feliz la última vez? (conectarás con un recuerdo grato reciente)"

    scene bg pizarron with fade
    show geo at pos_cen
    call screen campo('¿Cuándo fue la última vez que te sentiste muy feliz?', 'Guardar', False)
    $ guardar("s6_cuando", _return)
    call screen campo('¿Qué evento o situación ocurrió en ese momento?', 'Guardar', False)
    $ guardar("s6_evento", _return)
    call screen campo('¿Qué emociones y sensaciones sentiste en tu cuerpo?', 'Registrar mi recuerdo feliz', False)
    $ guardar("s6_emociones", _return)
    geo "¡Hermoso recuerdo! Revivir la felicidad te demuestra que tienes la capacidad de generar y disfrutar momentos agradables."
    $ punto_guardado()

    scene bg pizarron with fade
    hide geo
    centered "No estás solo(a): Lo que compartieron tus compañeros"
    camila "Recuerdo la tarde que fui al parque con mis primos me hizo sonreír y darme cuenta de que tengo momentos muy bonitos."
    mateo "Escribir mis gustos me recordó que llevaba semanas sin tocar la guitarra; voy a retomar este fin de semana."
    sofia "Recordar la noche de películas que pasé con mi hermana me hizo ver que los momentos más sencillos son los que me dan más tranquilidad."
    call screen campo('¿Qué actividad de goce te gustaría retomar durante esta semana?', 'Guardar', False)
    $ guardar("s6_comunidad", _return)
    $ punto_guardado()

    scene bg salon with fade
    show geo at pos_cen
    geo "Tu tarea esta semana en la Guía Digital será seleccionar una actividad de tu lista de gustos, realizarla y describir tu experiencia:"
    call screen lista('Lista de comprobación', ['Actividad de disfrute: Seleccionar y llevar a cabo al menos una actividad que disfrutes.', 'Registro de Experiencia: Escribir en tu Guía Digital cómo te sentiste al realizarla.', 'Pausa de relajación: Practicar tu rutina de relajación o entrenamiento autógeno.'], 'Continuar')
    geo "¡Felicitaciones por completar la Sesión 6! Antes de terminar, responde brevemente a estas preguntas en tu pantalla:"
    call evaluacion_final("s6")
    geo "¡Felicitaciones por completar la Sesión 6! Tus registros han quedado guardados. Nos vemos en la Sesión 7 para aprender estrategias de afrontamiento de problemas."

    $ terminar_sesion("s6")
    call cierre_aura
    jump Menu
