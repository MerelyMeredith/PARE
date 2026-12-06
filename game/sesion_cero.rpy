# S0: Entrenamiento (guía de uso)
# Ruta: game/sesion_cero.rpy
# Descripción: Presenta la escuela, los personajes y los controles iniciales.
# ADAPTADO A MÓVIL: las interacciones se realizan con toques.

label s0:
    $ iniciar_sesion("s0")

    scene bg escuela
    geo "La escuela tiene salones de clases, una cooperativa, dirección, baños, y un patio de descanso. Ya has estudiado aquí algunos años y se ha asignado un salón para el trabajo del taller Aura+"
    geo "Hay muchos otros lugares a los que puedes ir. No te preocupes si no los viste todos, luego tendrás oportunidad de visitarlos"
    geo "Para hacer esta experiencia más enriquecedora, a lo largo de las sesiones estarás interactuando con algunos compañeros de tu escuela"
    geo "Él es tu amigo David."
    geo "Este es el Director de la escuela"
    geo "Él es tu profesor de Matemáticas"
    geo "Y ella es tu profesora de Historia"
    geo "Podrás moverte libremente, mirar alrededor, e interactuar con objetos y algunas de las diferentes personas que encuentres"
    geo "Ahora empecemos con la sesión"
    call screen punto("Observa y toca el objeto que se está iluminando.")
    geo "¡Muy bien!"
    $ punto_guardado()
    call screen punto("Dirígete a la puerta")
    geo "En algunas ocasiones aparecerán notificaciones que te darán indicaciones y objetivos a seguir durante las sesiones"
    geo "¿Puedes ver la notificación que acaba de aparecer?"
    geo "Esta notificación te indica el objetivo a seguir"
    call screen punto("Toca la entrada principal")
    geo "¡Excelente!"
    geo "Ahora que estás listo acércate a la entrada"

    scene bg patio
    geo "Este es el interior de tu escuela"
    geo "La clase está por empezar por lo que tienes que dirigirte a tu salón"
    call screen punto("Dirígete hacia tu salón")
    $ punto_guardado()

    scene bg salon_tutorial
    geo "En algunas ocasiones podrás utilizar o desplazar objetos que encuentres"
    geo "Probemos ahora. Llega a tu pupitre y prueba colocar tu mochila en el asiento"
    call screen punto("Dirígete a tu lugar")
    call screen punto("Deja tu mochila en el asiento")
    geo "¡Excelente!"
    $ punto_guardado()
    geo "En algunas ocasiones se te presentarán opciones de respuestas o acciones de las que puedes escoger alguna"
    geo "Escoge la opción que tú tomarías si se te presentara esa situación."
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

    # Los valores coinciden con las opciones y códigos usados por sistemas/pronombres.rpy.
    menu:
        "Mujer":
            $ persistent.genero = "fem"
        "Hombre":
            $ persistent.genero = "masc"
        "No binario":
            $ persistent.genero = "neu"
    $ renpy.save_persistent()

    scene black
    $ terminar_sesion("s0")
    jump Menu
