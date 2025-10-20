class Libro:  # Representa un libro
    def __init__(self, titulo, autor):  # Constructor
        self.titulo = titulo  # Atributo titulo
        self.autor = autor  # Atributo autor
        self.prestado = False  # Estado prestado

    def prestar(self):  # Prestar libro
        if not self.prestado:  # Si no está prestado
            self.prestado = True  # Marca como prestado
            return True  # Ok
        return False  # Ya prestado

    def devolver(self):  # Devolver libro
        if self.prestado:  # Si está prestado
            self.prestado = False  # Marca disponible
            return True  # Ok
        return False  # Ya estaba disponible

if __name__ == "__main__":  # Demo
    l = Libro('Cien años de soledad', 'G. G. Márquez')  # Crea libro
    print(l.prestar())  # Presta libro
    print(l.devolver())  # Devuelve libro