
"""Consulta de registros del sensor MPU6050.

Curso: Lenguajes Interpretados - UNAD.
Autor: Lainiker Yanez.
Grupo: 202037696_1.
"""

LIMITE_CONSULTAS = 5

REGISTRO_MPU = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}


def buscar_registro(consulta):
    """Busca un registro por dirección hexadecimal o nombre."""
    consulta = consulta.strip().upper()

    for direccion, datos in REGISTRO_MPU.items():
        if direccion.upper() == consulta:
            return direccion, datos

        if datos.get("register_name") == consulta:
            return direccion, datos

    return None, None


def consultar_mpu():
    """Ejecuta la interfaz de consulta de registros del MPU6050."""
    print("=" * 45)
    print(" CONSULTA DE REGISTROS DEL SENSOR MPU6050")
    print("=" * 45)

    contador = 0

    while contador < LIMITE_CONSULTAS:
        consulta = input(
            "\nEscriba una dirección o nombre de registro "
            "(o SALIR para terminar): "
        ).strip()

        if consulta.upper() == "SALIR":
            print("Consulta finalizada por el usuario.")
            break

        contador += 1
        direccion, datos = buscar_registro(consulta)

        if datos is not None:
            print("\nRegistro encontrado")
            print("Dirección:", direccion)
            print("Nombre:", datos.get("register_name"))
            print("Máscara:", hex(datos.get("bit_mask")))
            print("Frecuencia:", datos.get("sampling_rate"), "Hz")
        else:
            print("Error: no se encontró el registro solicitado.")

    else:
        print("\nSe alcanzó el límite de consultas.")

    print("\nPrograma terminado.")


if __name__ == "__main__":
    consultar_mpu()
