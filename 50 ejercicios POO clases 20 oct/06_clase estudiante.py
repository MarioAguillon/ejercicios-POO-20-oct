class Estudiante:
    def __init__(self, nombre, id_estudiante):
        self.nombre = nombre
        self.id_estudiante = id_estudiante
        self.calificaciones = []  # lista vacía al inicio

    def agregar_calificacion(self, cal):
        # Valida la calificación antes de agregar
        if not (0 <= cal <= 100):
            return "Calificación inválida (0-100)"
        self.calificaciones.append(cal)
        return f"Calificación {cal} agregada."

    def obtener_promedio(self):
        # Evita división por cero
        if not self.calificaciones:
            return 0
        return sum(self.calificaciones) / len(self.calificaciones)

    def mostrar_info(self):
        prom = self.obtener_promedio()
        return f"{self.nombre} (ID:{self.id_estudiante}) - Promedio: {prom:.2f}"

# Ejemplo
if __name__ == "__main__":
    e = Estudiante("Carlos", "E101")
    print(e.agregar_calificacion(85))
    print(e.agregar_calificacion(90))
    print(e.mostrar_info())
