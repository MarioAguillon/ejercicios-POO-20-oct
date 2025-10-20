# Ejercicio 21 - Herencia Animal -> Ave -> Aguila

class Animal:  # clase padre general
    def __init__(self, nombre):  # constructor para asignar nombre
        self.nombre = nombre  # guarda el nombre del animal

    def mover(self):  # método genérico
        return "El animal se mueve"  # comportamiento base

class Ave(Animal):  # clase hija que hereda de Animal
    def mover(self):  # sobrescritura del método
        return "El ave vuela"  # comportamiento específico de un ave

class Aguila(Ave):  # clase nieta (hereda de Ave)
    def cazar(self):  # método propio del águila
        return "El águila está cazando desde el cielo"  # acción especial

# Ejemplo de uso
if __name__ == "__main__":  # punto de entrada
    aguila = Aguila("Águila Real")  # se crea objeto Águila
    print(aguila.nombre)  # imprime su nombre
    print(aguila.mover())  # usa método heredado y sobrescrito
    print(aguila.cazar())  # usa método propio
