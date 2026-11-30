
"""Programa principal del proyecto de automatización.

Curso: Lenguajes Interpretados - UNAD.
Grupo: 202037696_1.
Tarea 5: Evaluación final.
"""

from control_autoclave import control_autoclave
from registro_mpu import consultar_mpu


def mostrar_menu():
    """Presenta las opciones disponibles del sistema."""
    print("\n" + "=" * 50)
    print(" SISTEMA INTEGRADO DE AUTOMATIZACION")
    print(" UNAD - LENGUAJES INTERPRETADOS - GRUPO 1")
    print("=" * 50)
    print("1. Control de temperatura de autoclave")
    print("2. Consulta de registros MPU6050")
    print("3. Salir del sistema")
    print("=" * 50)


def main():
    """Gestiona la ejecución de los módulos del sistema."""
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            print("\nIniciando control de temperatura...\n")
            control_autoclave()

        elif opcion == "2":
            print("\nIniciando consulta del sensor MPU6050...\n")
            consultar_mpu()

        elif opcion == "3":
            print("\nSistema finalizado correctamente.")
            break

        else:
            print("\nError: seleccione una opcion valida.")


if __name__ == "__main__":
    main()
