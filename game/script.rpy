# Ruta: game/script.rpy
# Descripción: Define los labels de entrada y navegación principal.

#define NombreGuia = "GUIA"
#define c = Character(NombreGuia)
#
#define NombreEjemplar1 = "EJEMPLAR1"
#define e = Character(NombreEjemplar1)

#define NombreEjemplar2 = "EJEMPLAR2"
#define ee = Character(NombreEjemplar2)

#define NombreEjemplar3 = "EJEMPLAR3"
#define eee = Character(NombreEjemplar3)

#define NpcFem = "Compañera"
#define npcF = Character(NpcFem)

#define Profesor = "Profesor"
#define prof = Character(Profesor)

label start:
    jump Menu

label Menu:
    call screen menu_principal_screen
    jump Menu

#label Finale1:
#    jump Menu
#
#label Finale2:
#    jump Menu
#
#label Finale3:
#    jump Menu
#    
#label Finale4:
#    jump Menu
#    
#label Finale5:
#    jump Menu
#
#label FinalFase6:
#    "Has completado la Fase 6."
#    jump Menu

# Acciones de Guia:
# saluda
# piensa
# gracia
# apuntaDerecha
# sonreir
# callar
# gritar
# decepcion
# calma
# explicar
# estirar
# celebrar
# enojar
# triste
# decidirse
# leer
# feliz
# dormir
# incomodo
# alienado
# alagado