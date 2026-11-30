
# ESCENARIO 1: Control de temperatura en autoclave de alimentos (MAX31855)
# Lainiker Yanez
# Lenguajes interpretativos Grupo1

sistema_activo = True
temperatura = 100         # valor inicial de prueba
ciclo = 0
LIMITE_CICLOS = 50         # evita bucle infinito durante la simulación

while sistema_activo and ciclo < LIMITE_CICLOS:
    if temperatura > 130:
        print("ALERTA CRÍTICA: Parada de emergencia")
        sistema_activo = False
    elif temperatura < 115:
        print("Estado: Calentando autoclave")
        temperatura += 2
    elif temperatura >= 115 and temperatura <= 121:
        print("Estado: Fase estable de esterilización")
        temperatura += 1
    else:
        print("Estado: Enfriamiento activo")
        temperatura -= 3
    ciclo += 1
