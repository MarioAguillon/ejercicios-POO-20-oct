class Animal:  # Clase base Animal
    def hablar(self):  # Método que será sobrescrito
        raise NotImplementedError("Este método debe implementarse")  # Fuerza implementación

class Perro(Animal):  # Perro hereda de Animal
    def hablar(self):  # Implementa hablar
        return "Guau"  # Sonido perro

class Gato(Animal):  # Gato hereda de Animal
    def hablar(self):  # Implementa hablar
        return "Miau"  # Sonido gato

def haz_hablar(animal):  # Función polimórfica
    return animal.hablar()  # Llama al método hablar de la instancia

if __name__ == "__main__":  # Pruebas
    p = Perro()  # Crea perro
    g = Gato()  # Crea gato
    print(haz_hablar(p))  # Imprime Guau
    print(haz_hablar(g))  # Imprime Miau