class Estudiante:  # Clase Estudiante
    def __init__(self, nombre):  # Constructor con nombre
        self.nombre = nombre  # Atributo nombre
        self.calificaciones = []  # Lista para calificaciones

    def agregar(self, nota):  # Agrega una calificación
        if 0 <= nota <= 5:  # Valida nota rango 0-5
            self.calificaciones.append(nota)  # Añade nota a la lista
            return True  # Ok
        return False  # Nota inválida

    def promedio(self):  # Calcula promedio
        if not self.calificaciones:  # Si no hay calificaciones
            return 0  # Retorna 0
        return sum(self.calificaciones) / len(self.calificaciones)  # Promedio

if __name__ == "__main__":  # Demo
    e = Estudiante('Luis')  # Crea estudiante
    e.agregar(4.5)  # Agrega nota
    e.agregar(3.7)  # Agrega otra nota
    print(e.promedio())  # Imprime promedio