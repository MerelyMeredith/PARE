# S0: Entrenamiento (guía de uso)
# Archivo: sesion_cero.rpy
# ADAPTADO A MÓVIL: las interacciones se realizan con toques.

label s0:
    $ iniciar_sesion("s0")

    scene bg escuela with fade
    voz "La escuela tiene salones de clases, una cooperativa, dirección, baños, y un patio de descanso. Ya has estudiado aquí algunos años y se ha asignado un salón para el trabajo del taller Aura+"
    voz "Hay muchos otros lugares a los que puedes ir. No te preocupes si no los viste todos, luego tendrás oportunidad de visitarlos"
    voz "Para hacer esta experiencia más enriquecedora, a lo largo de las sesiones estarás interactuando con algunos compañeros de tu escuela"
    show david at pos_der
    voz "Él es tu amigo David."
    hide david
    show director at pos_der
    voz "Este es el Director de la escuela"
    hide director
    show profe_mate at pos_der
    voz "Él es tu profesor de Matemáticas"
    hide profe_mate
    show profe_historia at pos_der
    voz "Y ella es tu profesora de Historia"
    hide profe_historia
    voz "Podrás moverte libremente, mirar alrededor, e interactuar con objetos y algunas de las diferentes personas que encuentres"
    voz "Ahora empecemos con la sesión"
    call screen punto("Observa y toca el objeto que se está iluminando.")
    voz "¡Muy bien!"
    $ punto_guardado()
    call screen punto("Dirígete a la puerta")
    voz "En algunas ocasiones aparecerán notificaciones que te darán indicaciones y objetivos a seguir durante las sesiones"
    voz "¿Puedes ver la notificación que acaba de aparecer?"
    voz "Esta notificación te indica el objetivo a seguir"
    call screen punto("Toca la entrada principal")
    voz "¡Excelente!"
    voz "Ahora que estás listo acércate a la entrada"

    scene bg patio with fade
    voz "Este es el interior de tu escuela"
    voz "La clase está por empezar por lo que tienes que dirigirte a tu salón"
    call screen punto("Dirígete hacia tu salón")
    $ punto_guardado()

    scene bg salon_tutorial with fade
    voz "En algunas ocasiones podrás utilizar o desplazar objetos que encuentres"
    voz "Probemos ahora. Llega a tu pupitre y prueba colocar tu mochila en el asiento"
    call screen punto("Dirígete a tu lugar")
    call screen punto("Deja tu mochila en el asiento")
    voz "¡Excelente!"
    $ punto_guardado()
    voz "En algunas ocasiones se te presentarán opciones de respuestas o acciones de las que puedes escoger alguna"
    voz "Escoge la opción que tú tomarías si se te presentara esa situación."
    show david at pos_der
    david "¡Qué onda! ¿Qué tal te fue con la tarea de matemáticas? Sí la hiciste, ¿no?"
    menu:
        "Sí, estaba muy fácil":
            $ guardar("s0_david", 'Sí, estaba muy fácil')
        "No le entendí… Le voy a pedir ayuda al profesor":
            $ guardar("s0_david", 'No le entendí… Le voy a pedir ayuda al profesor')
        "¡¿Había tarea?! No recuerdo que haya dejado":
            $ guardar("s0_david", '¡¿Había tarea?! No recuerdo que haya dejado')
    david "Uff, espero que los temas siguientes no estén tan difíciles como este último."
    david "Ya viene el profe. Lo platicamos en el recreo, ¿ok?"

    # Los valores coinciden con las opciones y códigos usados por genderHandler.rpy.
    menu:
        "Mujer":
            $ persistent.genero = "fem"
        "Hombre":
            $ persistent.genero = "masc"
        "No binario":
            $ persistent.genero = "neu"
    $ renpy.save_persistent()

    scene black with fade
    $ terminar_sesion("s0")
    jump Menu
