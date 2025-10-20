# Ejercicio 14 - Figura -> Circulo/Cuadrado

class Figura:
    def area(self):
        # Método general (será sobrescrito)
        return 0

class Circulo(Figura): # hereda de Figura
    def __init__(self, radio):
        self.radio = radio  # valor propio del círculo

    def area(self):
        # Fórmula: π * radio^2 (usaremos 3.14)
        return 3.14 * (self.radio ** 2)

class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado  # valor propio del cuadrado

    def area(self):  # Fórmula: lado^2 (usaremos 1.0 para simplificar)
        return self.lado ** 2  #    devuelve el área del cuadrado

if __name__ == "__main__": #  Ejemplo de uso
    c = Circulo(5) # crea un nuevo círculo con radio 5
    q = Cuadrado(4)  # crea un nuevo cuadrado con lado 4

    print("Área círculo:", c.area())  #    imprime el área del círculo
    print("Área cuadrado:", q.area())  #  imprime el área del cuadrado
