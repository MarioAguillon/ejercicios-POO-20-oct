# Ejercicio 13 - Persona -> Estudiante/Profesor

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre    # nombre común
        self.edad = edad        # edad común

    def presentarse(self): # llama presentarse de Persona
        return f"Hola, soy {self.nombre} y tengo {self.edad} años." #    devuelve un mensaje indicando que la persona está presentando

class Estudiante(Persona): # hereda de Persona
    def __init__(self, nombre, edad, carrera):# llama constructor de Persona
        super().__init__(nombre, edad)  # llama constructor de Persona
        self.carrera = carrera

    def presentarse(self):# llama presentarse de Persona    
        return f"Soy {self.nombre}, estudiante de {self.carrera}."# devuelve un mensaje indicando que la persona es estudiante de la carrera especificada

class Profesor(Persona):
    def __init__(self, nombre, edad, materia):  # llama constructor de Persona
        super().__init__(nombre, edad)  # llama constructor de Persona
        self.materia = materia

    def presentarse(self): # llama presentarse de Persona
        return f"Soy el profesor {self.nombre} de {self.materia}."  # devuelve un mensaje indicando que la persona es profesor de la materia especificada

if __name__ == "__main__":
    est = Estudiante("Carlos", 20, "Sistemas")  #   crea un nuevo estudiante con nombre "Carlos", edad 20 y carrera "Sistemas"
    prof = Profesor("María", 45, "Matemáticas")  #   crea un nuevo profesor con nombre "María", edad 45 y materia "Matemáticas"

    print(est.presentarse())
    print(prof.presentarse())
