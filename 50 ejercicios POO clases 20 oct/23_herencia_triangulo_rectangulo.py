# Ejercicio 24 - Figura -> Triangulo / Rectangulo

class Figura:  # clase padre
    def area(self):  # método genérico
        return 0  # valor por defecto si no se implementa

class Triangulo(Figura):  # clase hija Triangulo
    def __init__(self, base, altura):  # constructor con base y altura
        self.base = base  # guarda la base del triángulo
        self.altura = altura  # guarda la altura del triángulo

    def area(self):  # sobrescritura del método area
        return (self.base * self.altura) / 2  # fórmula área triángulo

class Rectangulo(Figura):  # clase hija Rectangulo
    def __init__(self, base, altura):  # constructor
        self.base = base  # guarda la base del rectángulo
        self.altura = altura  # guarda la altura del rectángulo

    def area(self):  # sobrescritura del método
        return self.base * self.altura  # fórmula área rectángulo

# Ejemplo de uso
if __name__ == "__main__":  # punto de inicio
    t = Triangulo(10, 5)  # se crea triángulo base=10 altura=5
    r = Rectangulo(8, 4)  # se crea rectángulo base=8 altura=4
    print("Área triángulo:", t.area())  # imprime área triángulo
    print("Área rectángulo:", r.area())  # imprime área rectángulo
