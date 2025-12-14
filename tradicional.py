# Programa para calcular el promedio semanal del clima
# Enfoque: Programación Tradicional

def ingresar_temperaturas():
    """
    Función que solicita al usuario ingresar
    las temperaturas de los 7 días de la semana.
    """
    temperaturas = []
    for dia in range(1, 8):
        temp = float(input(f"Ingrese la temperatura del día {dia}: "))
        temperaturas.append(temp)
    return temperaturas


def calcular_promedio(temperaturas):
    """
    Función que calcula el promedio de una lista de temperaturas.
    """
    suma = sum(temperaturas)
    promedio = suma / len(temperaturas)
    return promedio


def main():
    """
    Función principal que organiza la ejecución del programa.
    """
    print("Cálculo del promedio semanal del clima 🌡️")
    temps = ingresar_temperaturas()
    promedio_semanal = calcular_promedio(temps)
    print(f"El promedio semanal de temperatura es: {promedio_semanal:.2f} °C")


# Ejecución del programa
main()
