from motor_rangos import MotorRangos
import os

# def main():

#     motor = MotorRangos()

#     motor.cargar_desde_archivo("entrada.txt")

#     motor.procesar_operaciones(
#         "entrada.txt",
#         "salida.txt"
#     )

#     print("Proceso completado.")
#     print("Resultados guardados en salida.txt")


# if __name__ == "__main__":
#     main()

def main():

    print("Directorio actual:")
    print(os.getcwd())
    print()

    motor = MotorRangos()

    ruta_entrada = os.path.join(
        os.path.dirname(__file__),
        "entrada.txt"
    )

    ruta_salida = os.path.join(
        os.path.dirname(__file__),
        "salida.txt"
    )

    motor.cargar_desde_archivo(ruta_entrada)

    motor.procesar_operaciones(
        ruta_entrada,
        ruta_salida
    )

    print("Proceso completado.")
    print("Resultados guardados en salida.txt")


if __name__ == "__main__":
    main()