## Estado global del juego y personajes compartidos.
## Los defaults locales de cada pantalla permanecen en su screen.

default persistent.nombre = ""
default persistent.genero = ""
default persistent.estado = {}
default persistent.respuestas = {}
default persistent.guia_digital = {}
default persistent.ultima_sesion = ""
default sesion_actual = ""
default sesion_a_cargar = ""

default perfil_fase_actual = 1
default perfil_puntuacion_asertividad = 0
default perfil_puntuacion_amabilidad = 0
default perfil_evitacion = 0
default perfil_agresividad = 0
default perfil_frase1 = ""
default perfil_frase2 = ""
default perfil_frase3 = ""

default persistent.psicologo_pin = None
default persistent.psicologo_pin_salt = None
default persistent.psicologo_pin_hash = None
default persistent.psicologo_pin_cambiado = False
default persistent.psicologo_intentos_fallidos = 0
default persistent.psicologo_bloqueo_hasta = 0.0
default psicologo_pin_ingresado = ""
default psicologo_pin_mensaje = ""
default psicologo_pin_modo = "ingresar"
default psicologo_pin_nuevo = ""
default psicologo_logo_taps = 0
default psicologo_logo_last_tap = 0.0

default persistent.psicologo_nombre = ""
default persistent.psicologo_institucion = ""
default persistent.notas_psicologo = []
default persistent.notas_paciente = []

define geo = Character("Geo", color="#2ec4b6", image="geo")
define david = Character("David", color="#3a86ff", image="david")
define director_escolar = Character("Director", color="#64748b")
define profesor_mate = Character("Profesor de Matemáticas", color="#475569")
define profesora_historia = Character("Profesora de Historia", color="#475569")
define protagonista = Character("Protagonista", color="#f97316", image="protagonista")
define camila = Character("Camila")
define mateo = Character("Mateo")
define sofia = Character("Sofía")
