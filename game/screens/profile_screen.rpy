## ============================================================================
## PARE | PANTALLA DE PERFIL DEL JUGADOR
## ============================================================================
## Usa Perfil_pantalla.jpg como fondo con 4 espacios para los datos.
## Visible para el joven y el psicólogo durante la sesión.
## ============================================================================

screen profile_screen():
    tag submenu
    modal True
    zorder 110

    ## Fondo de la pantalla de perfil
    add "bg perfil"

    ## --- Slot superior izquierdo: Datos del jugador ---
    vbox:
        pos (200, 400)
        xsize 420
        spacing 10
        text "Jugador: [perfil_nombre]":
            size 26
            bold True
            color "#0b2536"
        text "Género: [perfil_genero]":
            size 20
            color "#0b2536"
        text "Fase: [perfil_fase_actual]":
            size 20
            color "#0b2536"

    ## --- Slot superior derecho: Rasgos positivos ---
    vbox:
        pos (1300, 400)
        xsize 420
        spacing 10
        text "Rasgos trabajados:":
            size 22
            bold True
            color "#0b2536"
        text "Asertividad: [perfil_puntuacion_asertividad]":
            size 20
            color "#0b2536"
        text "Amabilidad: [perfil_puntuacion_amabilidad]":
            size 20
            color "#0b2536"

    ## --- Slot inferior izquierdo: Rasgos de riesgo ---
    vbox:
        pos (200, 730)
        xsize 420
        spacing 10
        text "Áreas a trabajar:":
            size 22
            bold True
            color "#0b2536"
        text "Evitación: [perfil_evitacion]":
            size 20
            color "#0b2536"
        text "Agresividad: [perfil_agresividad]":
            size 20
            color "#0b2536"

    ## --- Slot inferior derecho: Urna de pensamientos (Sesión 1) ---
    vbox:
        pos (1300, 720)
        xsize 440
        spacing 6
        text "Mis frases positivas:":
            size 20
            bold True
            color "#0b2536"
        if perfil_frase1:
            text "[perfil_frase1]":
                size 16
                color "#0b2536"
        if perfil_frase2:
            text "[perfil_frase2]":
                size 16
                color "#0b2536"
        if perfil_frase3:
            text "[perfil_frase3]":
                size 16
                color "#0b2536"
        if not perfil_frase1 and not perfil_frase2 and not perfil_frase3:
            text "Aún no has escrito frases.":
                size 15
                italic True
                color "#4a6a8a"

    ## --- Botones abajo ---
    hbox:
        align (0.5, 0.94)
        spacing 40
        textbutton "Cerrar":
            action Hide("profile_screen")
            text_size 16
            text_color "#0b2536"
            text_hover_color "#1e5a8a"
        textbutton "Exportar progreso (CSV)":
            action Function(exportar_progreso_csv)
            text_size 16
            text_color "#0b2536"
            text_hover_color "#1e5a8a"
