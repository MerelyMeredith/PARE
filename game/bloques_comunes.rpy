# Bloques compartidos por todas las sesiones
# Archivo: bloques_comunes.rpy

define voz = Character("Voz en off")
define camila = Character("Camila")
define mateo = Character("Mateo")
define sofia = Character("Sofía")

# Fondos disponibles en el proyecto.
image bg calle = "gui/backgrounds/entrada_escuela.jpg"
image bg escuela = "gui/backgrounds/vista_aerea.jpg"
image bg patio = Transform("images/Patio_PAC.png", xysize=(1920, 1080))
image bg salon = "gui/backgrounds/salon_clases.jpg"
image bg salon_tutorial = Transform("images/salon_clases_pointandclick.png", xysize=(1920, 1080))
image bg pizarron = "gui/backgrounds/pizarron.jpg"
image bg jardin = "gui/backgrounds/jardin.jpg"

# Pendiente S0: fondos con objeto, puerta y pupitre resaltados; los botones táctiles son temporales.
# Pendiente S2-S6: sprites de Camila, Mateo y Sofía; sus diálogos se conservan sin imagen.

label intro_aura:
    scene black with fade
    centered "{size=+20}AURA+ sube de nivel, cuida tu mente.{/size}"
    return

label cierre_aura:
    scene black with fade
    centered "{size=+20}+1000 de AURA.\nAURA+ sube de nivel, cuida tu mente.{/size}"
    return

label escala_inicial(sesion):
    scene bg pizarron with fade
    call screen escala("¿Cómo te sientes antes de iniciar la sesión? (1 - Mal, 10 - Bien)")
    $ guardar(sesion + "_animo_inicial", _return)
    return

label evaluacion_final(sesion):
    scene bg pizarron with fade
    call screen escala('¿Cómo te sientes después de la sesión? (1 - Mal, 10 - Bien)')
    $ guardar(sesion + "_final_1", _return)
    call screen escala('¿Han sido claros los contenidos de hoy?')
    $ guardar(sesion + "_final_2", _return)
    call screen escala('¿Se entendieron bien las actividades?')
    $ guardar(sesion + "_final_3", _return)
    call screen escala('¿Crees que podrás aplicar lo aprendido en tu día a día?')
    $ guardar(sesion + "_final_4", _return)
    return

label respiracion_natural:
    scene bg jardin with fade
    show geo at pos_cen
    geo "Para comenzar, iniciaremos concentrándonos en nuestro cuerpo y en la manera como respiramos. Lleva tus manos suavemente hacia el abdomen y cierra los ojos."
    pause 3.0
    geo "Siente el contacto de tus manos y concéntrate únicamente en el aire que entra y sale de ti."
    geo "Respira aire por la nariz... siente cómo se llenan lentamente tus pulmones, empezando por la parte más baja, presionando tu abdomen hacia afuera..."
    pause 3.0
    geo "Seguidamente, llene de aire la parte media de sus pulmones, mientras su tórax y sus costillas se expanden lentamente..."
    pause 3.0
    geo "Por último, llene la parte alta de sus pulmones, mientras se eleva el pecho y el abdomen se va suavemente hacia adentro..."
    pause 3.0
    geo "Exhala despacio, liberando todo el aire..."
    pause 3.0
    geo "Realice este ejercicio varias veces, de manera continua y con inhalaciones suaves..."
    pause 8.0
    geo "Al terminar, abre lentamente los ojos y tómate un segundo para notar la sensación de calma en tu cuerpo."
    return

label relajacion_s2:
    scene bg jardin with fade
    show geo at pos_cen
    geo "Ubícate en una posición cómoda. Cierra suavemente los ojos o mantén la mirada en un punto fijo. Respira profundamente..."
    geo "Manos: Empuña fuertemente tus dedos y aprieta tus manos con fuerza... tensiona, tensiona... ahora relaja ."
    pause 5.0
    geo "Brazos: Lleva los codos hacia atrás o contra el asiento haciendo fuerza... tensiona, tensiona... ahora relaja ."
    pause 5.0
    geo "Cabeza y Cuello: Lleva la cabeza hacia atrás mientras levantas tus cejas lo que más puedas... tensiona, tensiona... ahora relaja ."
    pause 5.0
    geo "Ojos y Nariz: Aprieta tus párpados y arruga la nariz haciendo una mueca... tensiona, tensiona... ahora relaja ."
    pause 5.0
    geo "Boca: Aprieta los dientes, labios y la lengua contra el paladar... tensiona, tensiona... ahora relaja ."
    pause 5.0
    geo "Hombros y Espalda: Echa los hombros hacia atrás intentando juntar los hombros... tensiona, tensiona... ahora relaja ."
    pause 5.0
    geo "Estómago: Encoge el estómago como si fueras a recibir un impacto... tensiona, tensiona... ahora relaja ."
    pause 5.0
    geo "Piernas y Pies: Lleva los dedos de los pies hacia arriba... tensiona... y ahora dóblalos hacia abajo... tensiona... ahora relaja ."
    pause 5.0
    geo "Disfruta de esta sensación de tranquilidad. Respira hondo y, cuando estés listo, abre los ojos."
    return

label relajacion_s3:
    scene bg jardin with fade
    show geo at pos_cen
    geo "Ubícate en una posición cómoda. Cierra suavemente los ojos y concéntrate en tu respiración..."
    geo "Manos: Empuña fuertemente tus dedos y aprieta tus manos con fuerza... tensiona, tensiona... ahora relaja."
    pause 5.0
    geo "Brazos: Lleva los codos hacia atrás haciendo fuerza... tensiona, tensiona... ahora relaja."
    pause 5.0
    geo "Cabeza y Cuello: Lleva la cabeza hacia atrás mientras levantas las cejas... tensiona, tensiona... ahora relaja."
    pause 5.0
    geo "Ojos y Nariz: Aprieta tus párpados y arruga la nariz haciendo una mueca... tensiona, tensiona... ahora relaja."
    pause 5.0
    geo "Boca y Mandíbula: Aprieta los dientes, labios y la lengua contra el paladar... tensiona, tensiona... ahora relaja."
    pause 5.0
    geo "Hombros y Pecho: Echa los hombros hacia atrás intentando juntar los hombros... tensiona, tensiona... ahora relaja."
    pause 5.0
    geo "Estómago y Piernas: Encoge el estómago y aprieta tus muslos... tensiona, tensiona... ahora relaja."
    pause 5.0
    geo "Disfruta de esta sensación de tranquilidad. Respira hondo y abre lentamente los ojos."
    return

label relajacion_s45:
    scene bg jardin with fade
    show geo at pos_cen
    geo "Ubícate en una posición cómoda. Cierra suavemente los ojos o mantén la mirada en un punto fijo. Respira profundamente..."
    geo "Manos: Empuña fuertemente tus dedos y aprieta tus manos con fuerza... tensiona, tensiona... ahora relaja ."
    pause 5.0
    geo "Brazos: Lleva los codos hacia atrás o contra el asiento haciendo fuerza... tensiona, tensiona... ahora relaja ."
    pause 5.0
    geo "Cabeza y Cuello: Lleva la cabeza hacia atrás mientras levantas tus cejas lo que más puedas... tensiona, tensiona... ahora relaja ."
    pause 5.0
    geo "Ojos y Nariz: Aprieta tus párpados y arruga la nariz haciendo una mueca... tensiona, tensiona... ahora relaja ."
    pause 5.0
    geo "Boca: Aprieta los dientes, labios y la lengua contra el paladar... tensiona, tensiona... ahora relaja ."
    pause 5.0
    geo "Hombros y Espalda: Echa los hombros hacia atrás intentando juntar los omóplatos... tensiona, tensiona... ahora relaja ."
    pause 5.0
    geo "Estómago: Encoge el estómago como si fueras a recibir un impacto... tensiona, tensiona... ahora relaja ."
    pause 5.0
    geo "Piernas y Pies: Lleva los dedos de los pies hacia arriba... tensiona... y ahora dóblalos hacia abajo... tensiona... ahora relaja ."
    pause 5.0
    return

label entrenamiento_autogeno:
    scene bg jardin with fade
    show geo at pos_cen
    geo "Bienvenido(a) a esta pausa de relajación. Hoy realizaremos el Entrenamiento Autógeno, una técnica especial para liberar la tensión de tu cuerpo a través de la concentración y el calor reparador."
    geo "Busca una postura completamente cómoda, ya sea acostado(a) o reclinado(a) en tu asiento. Cierra suavemente los ojos o mantén la mirada fija en la pantalla."
    geo "Comienza realizando tres respiraciones profundas por la nariz... Inhala despacio... y exhala liberando todo el aire..."
    pause 4.0
    geo "Ahora, en tu mente, repite en silencio junto conmigo la siguiente frase:"
    geo "'Estoy completamente tranquilo(a)... Estoy completamente tranquilo(a)...'"
    pause 8.0
    geo "En la medida en que respiras lenta y profundamente, empezarás a sentir que la temperatura de tus pies aumenta... Se trata de una sensación agradable que se traslada poco a poco a tus piernas... y a tu tronco."
    pause 3.0
    geo "Empieza a sentir que tus manos se calientan, al igual que tus brazos... tu cuello... y lentamente cubre tu rostro y tu cabeza."
    pause 4.0
    geo "Ahora que tu cuerpo se siente aliviado y relajado, imagínate como un ser en calma, tranquilo(a) y satisfecho(a) con tu vida."
    pause 3.0
    geo "Vendrán a tu recuerdo imágenes tuyas realizando actividades que te agradan... compartiendo con personas que son importantes para ti... sintiéndote apoyado(a) y reconocido(a)..."
    pause 4.0
    geo "Visualízate cumpliendo las metas que te has trazado, reconociendo fácilmente tus virtudes y disfrutando de tu vida... Sintiéndote feliz y pleno(a)."
    pause 5.0
    geo "Experimenta esta sensación de bienestar que se queda contigo, de tal forma que, al salir de este estado, continuarás experimentando tranquilidad."
    geo "Ahora vas a empezar a hacerte consciente nuevamente de tu cuerpo. Siente cómo la temperatura de cada parte de tu cuerpo vuelve a su estado natural... Siente que tus pies están tibios... tus piernas... tu tronco."
    pause 3.0
    geo "Siente la tibieza en tus manos, tus brazos, tu cuello... y finalmente en tu rostro y tu cabeza. Tu cuerpo se siente completamente liviano y relajado."
    pause 3.0
    geo "Empieza a concentrarte nuevamente en tu respiración... y a la cuenta de tres, abrirás lentamente tus ojos, recordando la sensación de bienestar que se ha quedado contigo:"
    geo "Uno... (respiración profunda)"
    geo "Dos... (movimiento suave de dedos y manos)"
    geo "Tres... (abrir los ojos lentamente)."
    return
