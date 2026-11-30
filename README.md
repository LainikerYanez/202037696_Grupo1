
# Sistema Integrado de Automatización Industrial

## Información académica

- Universidad: Universidad Nacional Abierta y a Distancia (UNAD).
- Programa: Ingeniería Electrónica.
- Curso: Lenguajes Interpretados.
- Grupo: 202037696_1.
- Actividad: Tarea 5 - Evaluación Final.
- Lenguaje de programación: Python.

## 1. Descripción del proyecto

El proyecto consiste en la integración modular de programas
desarrollados durante las tareas 2 y 3 del curso de Lenguajes
Interpretados, aplicando buenas prácticas de programación,
normalización PEP 8 y control de versiones mediante Git y GitHub.

El sistema dispone de un menú interactivo que permite acceder
a diferentes funcionalidades relacionadas con la automatización
industrial.

## 2. Objetivos

- Integrar los módulos desarrollados en las actividades anteriores.
- Aplicar buenas prácticas de programación en Python.
- Mejorar la legibilidad y mantenibilidad del código.
- Implementar una arquitectura modular y escalable.
- Utilizar GitHub como herramienta de desarrollo colaborativo.
- Verificar la calidad y funcionalidad del software.

## 3. Módulos del sistema

### Control de temperatura de autoclave

Módulo basado en el escenario del sensor MAX31855.

Permite simular las siguientes condiciones:

- Calentamiento de la autoclave.
- Fase estable de esterilización.
- Enfriamiento activo.
- Lógica de parada de emergencia.
- Control del límite de ciclos.

### Consulta de registros MPU6050

Módulo basado en diccionarios anidados para representar
registros del sensor MPU6050.

Sus funcionalidades incluyen:

- Consulta por dirección hexadecimal.
- Consulta por nombre del registro.
- Visualización de máscaras de bits.
- Visualización de frecuencias registradas.
- Manejo de consultas incorrectas.
- Validación de entradas en mayúsculas y minúsculas.

### Programa principal

El archivo main.py integra los módulos mediante un menú
interactivo, permitiendo seleccionar las funcionalidades
y finalizar el sistema de manera controlada.

## 4. Estructura del repositorio

    202037696_Grupo1/
    ├── control_autoclave.py
    ├── registro_mpu.py
    ├── main.py
    ├── README.md
    └── .gitignore

## 5. Herramientas utilizadas

- Python 3.15.1
- Visual Studio Code
- Git
- GitHub
- Flake8 7.5.0
- PowerShell

## 6. Instalación y ejecución

Clonar el repositorio:

    git clone https://github.com/LainikerYanez/202037696_Grupo1.git

Ingresar a la carpeta del proyecto:

    cd 202037696_Grupo1

Ejecutar el programa principal:

    python main.py

No se requieren bibliotecas externas para ejecutar el sistema.

## 7. Verificación de calidad

Se utilizó Flake8 para realizar el análisis estático del código
y verificar el cumplimiento de las reglas de estilo evaluadas.

Instalación de la herramienta:

    python -m pip install flake8

Comando de verificación:

    python -m flake8 --count --statistics control_autoclave.py registro_mpu.py main.py

Resultados obtenidos:

| Indicador | Resultado |
|---|---|
| Archivos Python analizados | 3 |
| Incumplimientos detectados | 0 |
| Pruebas funcionales de integración | 4 |
| Pruebas exitosas | 4 |
| Tasa de éxito de las pruebas realizadas | 100 % |

## 8. Distribución de roles

| Integrante | Rol |
|---|---|
| Lainiker Yanez | Líder de integración |
| Juan Pablo Bueno González | Revisor de calidad |

## 9. Alcance y limitaciones

El proyecto corresponde a una implementación académica
de software orientada a la automatización industrial.

Los módulos permiten simular procesos y consultar estructuras
de datos asociadas a sensores. No se ha implementado una
conexión física con los dispositivos electrónicos.

La lógica de emergencia de la autoclave no ha sido validada
mediante una prueba específica de sobretemperatura.

## 10. Conclusión

La integración modular permite consolidar los conocimientos
adquiridos durante el curso, aplicando estructuras de control,
diccionarios, funciones, validación de entradas, buenas
prácticas de programación y herramientas de control de
versiones.

El proyecto constituye una base para futuras ampliaciones
orientadas a aplicaciones de automatización industrial.
