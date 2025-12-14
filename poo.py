# Programa para calcular el promedio semanal del clima
# Enfoque: Programación Orientada a Objetos (POO)

class Clima:
    """
    Clase base que representa el clima semanal.
    Aplica encapsulamiento.
    """
    def __init__(self):
        self._temperaturas = []  # atributo protegido

    def ingresar_temperaturas(self):
        """
        Método para ingresar las temperaturas diarias.
        """
        for dia in range(1, 8):
            temp = float(input(f"Ingrese la temperatura del día {dia}: "))
            self._temperaturas.append(temp)

    def calcular_promedio(self):
        """
        Método para calcular el promedio semanal.
        """
        return sum(self._temperaturas) / len(self._temperaturas)


class ClimaSemanal(Clima):
    """
    Clase hija que hereda de Clima.
    Aplica herencia.
    """
    def mostrar_promedio(self):
        promedio = self.calcular_promedio()
        print(f"El promedio semanal de temperatura es: {promedio:.2f} °C")


# Ejecución del programa
print("Cálculo del promedio semanal del clima 🌤️")
clima = ClimaSemanal()
clima.ingresar_temperaturas()
clima.mostrar_promedio()
