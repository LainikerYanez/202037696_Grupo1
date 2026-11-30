
"""Simulación del control de temperatura de una autoclave.

Sensor de referencia: MAX31855.
Curso: Lenguajes Interpretados - UNAD.
Autor: Lainiker Yanez.
Grupo: 202037696_1.
"""

TEMPERATURA_INICIAL = 100
TEMPERATURA_MINIMA = 115
TEMPERATURA_MAXIMA = 121
TEMPERATURA_CRITICA = 130
INCREMENTO_CALENTAMIENTO = 2
INCREMENTO_ESTABLE = 1
DECREMENTO_ENFRIAMIENTO = 3
LIMITE_CICLOS = 50


def control_autoclave():
    """Ejecuta la simulación del control térmico de la autoclave."""
    sistema_activo = True
    temperatura = TEMPERATURA_INICIAL
    ciclo = 0

    while sistema_activo and ciclo < LIMITE_CICLOS:
        if temperatura > TEMPERATURA_CRITICA:
            print("ALERTA CRÍTICA: Parada de emergencia")
            sistema_activo = False

        elif temperatura < TEMPERATURA_MINIMA:
            print("Estado: Calentando autoclave")
            temperatura += INCREMENTO_CALENTAMIENTO

        elif TEMPERATURA_MINIMA <= temperatura <= TEMPERATURA_MAXIMA:
            print("Estado: Fase estable de esterilización")
            temperatura += INCREMENTO_ESTABLE

        else:
            print("Estado: Enfriamiento activo")
            temperatura -= DECREMENTO_ENFRIAMIENTO

        ciclo += 1


if __name__ == "__main__":
    control_autoclave()
