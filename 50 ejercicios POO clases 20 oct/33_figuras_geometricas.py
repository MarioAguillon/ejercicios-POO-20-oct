class Figura:  # Clase base figura
    def area(self):  # Método placeholder
        raise NotImplementedError  # Obliga implementación

class Rectangulo(Figura):  # Rectángulo hereda Figura
    def __init__(self, base, altura):  # Constructor
        self.base = base  # Base del rectángulo
        self.altura = altura  # Altura del rectángulo

    def area(self):  # Calcula área
        return self.base * self.altura  # Base * altura

class Circulo(Figura):  # Círculo hereda Figura
    def __init__(self, radio):  # Constructor
        self.radio = radio  # Guarda radio

    def area(self):  # Calcula área aproximada
        return 3.1416 * self.radio * self.radio  # πr²

if __name__ == "__main__":  # Demo
    r = Rectangulo(4, 5)  # Crea rectángulo
    c = Circulo(3)  # Crea círculo
    print(r.area())  # Imprime área rectángulo
    print(c.area())  # Imprime área círculo