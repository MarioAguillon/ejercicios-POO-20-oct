class Rectangulo:# clase Rectangulo que representa un rectángulo en un sistema de coordenadas
    def __init__(self, largo, ancho):# inicializa el rectángulo con un largo y un ancho
        # Validación simple para evitar valores no válidos
        if largo <= 0 or ancho <= 0:
            raise ValueError("Largo y ancho deben ser positivos") # si los valores son no válidos, se lanza una excepción ValueError
        self.largo = largo
        self.ancho = ancho

    def calcular_area(self):# calcula el área del rectángulo
        return self.largo * self.ancho

    def calcular_perimetro(self):# calcula el perímetro del rectángulo
        return 2 * (self.largo + self.ancho) #    formula del perímetro de un rectángulo

    def mostrar_dimensiones(self):# muestra las dimensiones del rectángulo (largo y ancho)
        return f"Largo: {self.largo}, Ancho: {self.ancho}"  #    muestra el largo y el ancho del rectángulo

# Ejemplo
if __name__ == "__main__":  # Ejemplo de uso de la clase Rectangulo
    r = Rectangulo(10, 5)  # crea un nuevo rectángulo con largo 10 y ancho 5
    print(r.mostrar_dimensiones())
    print("Área:", r.calcular_area())
    print("Perímetro:", r.calcular_perimetro())  # print("Área:", r.calcular_area())
