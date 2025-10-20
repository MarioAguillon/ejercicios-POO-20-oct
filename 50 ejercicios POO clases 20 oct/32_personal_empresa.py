class Empleado:  # Clase Empleado
    def __init__(self, nombre, salario):  # Constructor
        self.nombre = nombre  # Nombre
        self.salario = salario  # Salario mensual

    def salario_anual(self):  # Calcula salario anual
        return self.salario * 12  # 12 meses

class Gerente(Empleado):  # Gerente hereda de Empleado
    def __init__(self, nombre, salario, departamento):  # Constructor
        super().__init__(nombre, salario)  # Llama padre
        self.departamento = departamento  # Departamento

    def bonus(self):  # Calcula bonus fijo
        return self.salario * 0.1  # 10% del salario mensual

if __name__ == "__main__":  # Demo
    g = Gerente('Sofía', 3000, 'Ventas')  # Crea gerente
    print(g.salario_anual())  # Muestra salario anual
    print(g.bonus())  # Muestra bonus mensual