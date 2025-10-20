class Tarea:  # Representa una tarea
    def __init__(self, titulo, completada=False):  # Constructor
        self.titulo = titulo  # Título tarea
        self.completada = completada  # Estado completada

class ListaTareas:  # Lista que guarda tareas
    def __init__(self):  # Constructor
        self.tareas = []  # Lista vacía

    def agregar(self, tarea):  # Agrega tarea
        self.tareas.append(tarea)  # Añade a la lista

    def completar(self, titulo):  # Marca tarea como completada
        for t in self.tareas:  # Itera tareas
            if t.titulo == titulo:  # Busca por título
                t.completada = True  # Marca completada
                return True  # Retorna True si encontrada
        return False  # Retorna False si no encontrada

if __name__ == "__main__":  # Demo
    lt = ListaTareas()  # Crea lista de tareas
    lt.agregar(Tarea('Estudiar'))  # Agrega tarea
    lt.completar('Estudiar')  # Completa tarea
    print(lt.tareas[0].completada)  # Imprime True