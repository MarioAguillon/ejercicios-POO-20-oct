class Alumno:  # Representa un alumno
    def __init__(self, nombre, id_alumno):  # Constructor
        self.nombre = nombre  # Nombre
        self.id = id_alumno  # ID alumno

class Curso:  # Curso que contiene alumnos
    def __init__(self, nombre):  # Constructor
        self.nombre = nombre  # Nombre curso
        self.alumnos = []  # Lista alumnos

    def inscribir(self, alumno):  # Inscribe alumno
        self.alumnos.append(alumno)  # Añade a la lista

if __name__ == "__main__":  # Demo
    c = Curso('POO')  # Crea curso
    a = Alumno('Cielo', 101)  # Crea alumno
    c.inscribir(a)  # Inscribe alumno
    print(len(c.alumnos))  # Imprime número de inscritos