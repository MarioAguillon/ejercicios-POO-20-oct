# Ejercicio 11 - Herencia básica Animal -> Perro/Gato

class Animal: # Clase padre
    # Clase padre
    def __init__(self, nombre): # Constructor de la clase Animal
        self.nombre = nombre  # atributo común

    def sonido(self):
        # Se define pero no se especifica el sonido exacto
        return "Este animal hace un sonido"

class Perro(Animal):
    # Clase hija que hereda de Animal
    def sonido(self):
        return "Guau guau!"  # sonido específico del perro

class Gato(Animal):
    # Clase hija que hereda de Animal
    def sonido(self):
        return "Miau miau!"  # sonido específico del gato

# Ejemplo de uso
if __name__ == "__main__":
    perro = Perro("Firulais")
    gato = Gato("Michi")

    print(perro.nombre, "-", perro.sonido())
    print(gato.nombre, "-", gato.sonido())
