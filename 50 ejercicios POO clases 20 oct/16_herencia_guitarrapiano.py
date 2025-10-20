# Ejercicio 16 - Instrumento -> Guitarra / Piano

class Instrumento:
    # Clase padre
    def __init__(self, nombre):
        self.nombre = nombre  # nombre del instrumento

    def tocar(self):
        # Método general (se sobrescribe en cada instrumento)
        return "Este instrumento está siendo tocado."

class Guitarra(Instrumento):
    # Clase hija
    def tocar(self):
        return "🎵 La guitarra suena: triiinnng 🎵"  

class Piano(Instrumento):
    # Clase hija
    def tocar(self):
        return "🎹 El piano suena: plin plin 🎹"

# Ejemplo de uso
if __name__ == "__main__":
    g = Guitarra("Guitarra acústica")
    p = Piano("Piano clásico")

    print(g.nombre, "-", g.tocar())
    print(p.nombre, "-", p.tocar())
