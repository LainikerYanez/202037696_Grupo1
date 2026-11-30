
# Nombre: Lainiker Yanez
# Curso: Lenguajes Interpretados
# Tarea 3: Mapeo de Datasheets a Diccionarios
# Escenario 2: Sensor MPU6050

registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100
    }
}

print("=" * 45)
print(" CONSULTA DE REGISTROS DEL SENSOR MPU6050")
print("=" * 45)

# Limite numerico para controlar las consultas
limite_consultas = 5
contador = 0

while contador < limite_consultas:
    consulta = input(
        "\nEscriba una direccion o nombre de registro "
        "(o SALIR para terminar): "
    ).strip()

    if consulta.upper() == "SALIR":
        print("Consulta finalizada por el usuario.")
        break

    contador += 1

    # Buscar primero por direccion hexadecimal
    datos = registro_mpu.get(consulta)

    # Si no se encuentra, buscar por nombre del registro
    if datos is None:
        for direccion, informacion in registro_mpu.items():
            if informacion.get("register_name") == consulta:
                datos = informacion
                consulta = direccion
                break

    # Mostrar resultado
    if datos is not None:
        print("\nRegistro encontrado")
        print("Direccion:", consulta)
        print("Nombre:", datos.get("register_name"))
        print("Mascara:", hex(datos.get("bit_mask")))
        print("Frecuencia:", datos.get("sampling_rate"), "Hz")
    else:
        print("Error: no se encontro el registro solicitado.")

else:
    print("\nSe alcanzo el limite de consultas.")

print("\nPrograma terminado.")

