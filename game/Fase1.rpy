## ============================================================================
## PARE | FASE 1 = S0: ENTRENAMIENTO PARA LA INTERACCIÓN EN EL SOFTWARE
## ============================================================================
## Basado en Script Aura+ Entrega a Ing.txt (Sección S0)
## Personajes: Geo (guía), David (amigo), Director, Profesores (menciones)
## ============================================================================

label Fase1:
    # Pregunta de género (se guarda en el perfil del jugador)
    scene bg patio_escuela with fade
    show geo at pos_cen_pop
    geo "Antes de comenzar, cuéntame: ¿cómo te gustaría que me refiriera a ti?"

    menu:
        "Mujer":
            $ perfil_genero = "fem"
            geo "Perfecto. Bienvenida al programa Aura+."
        "Hombre":
            $ perfil_genero = "masc"
            geo "Perfecto. Bienvenido al programa Aura+."
        "No binario":
            $ perfil_genero = "neu"
            geo "Perfecto. Bienvenide al programa Aura+."

    # Introducción al entorno escolar
    narrator "La escuela tiene salones de clases, una cooperativa, dirección, baños y un patio de descanso."
    narrator "Ya has estudiado aquí algunos años y se ha asignado un salón para el trabajo del taller Aura+."

    geo "Yo soy Geo y seré tu guía a lo largo de este programa."

    # Presentación de personajes clave
    geo "Mira por ahí. Ese es David, está en el patio platicando con otros niños. Él es tu amigo David."
    geo "Ahí viene el Director caminando a su oficina."
    geo "En el salón está el profesor de Matemáticas revisando unas hojas."
    geo "Y en otra toma aparece la profesora de Historia dando clase."

    # Tutorial de movimiento
    narrator "Podrás moverte libremente, mirar alrededor e interactuar con objetos y algunas de las diferentes personas que encuentres."
    geo "Ahora empecemos con la sesión."
    geo "Te puedes desplazar presionando W. Si quieres correr presiona Shift."
    hide geo with dissolve

    ## Interacción Point-and-Click: Entrada de la escuela
    scene black with fade
    narrator "Te encuentras afuera de la entrada principal de la escuela."
    narrator "Busca la puerta brillante para entrar."
    call screen entrada_escuela_exploration

label transicion_entrada_aula:
    scene bg salon_clases with fade
    narrator "Cruzas la puerta y entras al salón de clases. Varios alumnos conversan en sus lugares."

    ## Interacción Point-and-Click: Pupitre
    narrator "Dirígete a tu pupitre brillante para colocar tu mochila."
    call screen aula_exploration

label encuentro_david:
    scene bg salon_clases
    narrator "Dejas tu mochila en el asiento y te sientas en tu lugar."
    narrator "En ese instante, David se acerca, se da la vuelta y se sienta en el pupitre que está al frente tuyo."

    show david at pos_der_hop
    david "¡Qué onda! ¿Qué tal te fue con la tarea de matemáticas? Sí la hiciste, ¿no?"

    menu:
        "Sí, estaba muy fácil":
            $ registrar_telemetry("S0_DAVID_TAREA", "Sí, estaba muy fácil", "asertividad", +2, 5.0)
            show david at pos_der_hop
            david "¡Qué crack! Ojalá a mí se me diera tan fácil. Me costó un montón entender las fórmulas."

        "No le entendí… Le voy a pedir ayuda al profesor":
            $ registrar_telemetry("S0_DAVID_TAREA", "No le entendí, pediré ayuda al profesor", "asertividad", +3, 5.0)
            show david at pos_der_hop
            david "Buena idea. A mí también me dio pena preguntar ayer, pero si tú vas, me acerco contigo."

        "¡¿Había tarea?! No recuerdo que haya dejado":
            $ registrar_telemetry("S0_DAVID_TAREA", "¿Había tarea? No recuerdo que haya dejado", "evitacion", +3, 5.0)
            show david at pos_der
            david "¡¿Cómo que no te acordabas?! Oye, no te descuides... sabes que me preocupas, ¿va?"

    # Diálogo de cierre de David
    show david at pos_der
    david "Uff, espero que los temas siguientes no estén tan difíciles como este último."

    narrator "En ese momento entra el profesor de matemáticas al salón. Todos los alumnos guardan silencio y abren sus cuadernos."
    show david at pos_der_hop
    david "Ya viene el profe. Lo platicamos en el recreo, ¿ok?"

    hide david with dissolve

    # Conclusión del prólogo S0
    scene black with fade
    narrator "Has completado satisfactoriamente el PRÓLOGO: S0 Entrenamiento en el software."

    show geo at pos_cen_hop
    geo "¡Excelente trabajo! Has dominado el manejo del software y la toma de decisiones."
    geo "¿Deseas continuar directamente al BLOQUE 1 (S1 Introducción a AURA+) o regresar al menú principal?"

    menu:
        "Continuar al Bloque 1: S1 Introducción a AURA+":
            jump Fase2
        "Volver al Menú Principal":
            jump Menu
