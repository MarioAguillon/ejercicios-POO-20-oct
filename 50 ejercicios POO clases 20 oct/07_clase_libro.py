class Libro:## clase Libro que representa un libro en una biblioteca
    def __init__(self, titulo, autor): # inicializa el libro con un título y un autor
        self.titulo = titulo# inicializa el título del libro
        self.autor = autor  # inicializa el autor del libro
        self.disponible = True  # inicialmente disponible

    def prestar_libro(self):# presta el libro si está disponible
        if not self.disponible:# si el libro está disponible, se presta
            return f"'{self.titulo}' no está disponible"# si el libro está disponible, se presta
        self.disponible = False
        return f"'{self.titulo}' prestado correctamente"

    def devolver_libro(self): # devuelve el libro a la biblioteca si está prestado
        if self.disponible: # si está disponible, se devuelve
            return f"'{self.titulo}' ya está en la biblioteca"# si no está disponible, se devuelve un mensaje indicando que el libro ya está en la biblioteca
        self.disponible = True  # 
        return f"'{self.titulo}' devuelto. Gracias"#    si está prestado, se devuelve un mensaje indicando que el libro ya está en la biblioteca

    def mostrar_estado(self):# muestra el estado del libro (disponible o prestado)
        estado = "Disponible" if self.disponible else "Prestado"# si está disponible, se muestra como disponible, si no, se muestra como prestado
        return f"'{self.titulo}' por {self.autor} - {estado}" # muestra el título, el autor y el estado del libro

# Ejemplo
if __name__ == "__main__": # Ejemplo de uso de la clase Libro
    libro = Libro("Cien años de soledad", "GGM")# crea un nuevo libro con título "Cien años de soledad" y autor "GGM"
    print(libro.mostrar_estado())# muestra el estado inicial del libro
    print(libro.prestar_libro())
    print(libro.mostrar_estado())
