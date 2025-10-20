# Ejercicio 17 - Empleado -> Gerente / Operario

class Empleado:
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self.salario = salario

    def info(self):
        return f"{self.nombre} gana ${self.salario}"

class Gerente(Empleado):
    def info(self):
        return f"Gerente {self.nombre} - Salario: ${self.salario}"

class Operario(Empleado):
    def info(self):
        return f"Operario {self.nombre} - Salario: ${self.salario}"

if __name__ == "__main__":
    g = Gerente("Laura", 5000)
    o = Operario("Pedro", 2000)

    print(g.info())
    print(o.info())
