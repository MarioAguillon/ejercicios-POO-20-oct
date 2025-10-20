class Empleado:# clase Empleado que representa a un empleado en una empresa
    def __init__(self, nombre, puesto, salario_mensual): # inicializa el empleado con un nombre, un puesto y un salario mensual
        self.nombre = nombre  # inicializa el nombre del empleado
        self.puesto = puesto  # inicializa el puesto del empleado
        self.salario_mensual = salario_mensual  #    inicializa el salario mensual del empleado

    def obtener_salario_anual(self):  # devuelve el salario anual del empleado
        return self.salario_mensual * 12  # calcula el salario anual multiplicando el salario mensual por 12

    def aplicar_aumento(self, porcentaje):  #  aplica un aumento al salario del empleado
        # porcentaje en número, p. ej. 10 para 10%
        if porcentaje <= 0:  # si el porcentaje es menor o igual a 0, no se aplica aumento
            return "Porcentaje inválido" # si el porcentaje es menor o igual a 0, no se aplica aumento
        aumento = self.salario_mensual * (porcentaje / 100)  # calcula el aumento del salario
        self.salario_mensual += aumento  #  aplica el aumento al salario del empleado
        return f"Aumento aplicado: {porcentaje}%. Nuevo salario: {self.salario_mensual:.2f}"  #    devuelve el mensaje con el aumento aplicado y el nuevo salario

    def mostrar_info(self):
        return f"{self.nombre} - {self.puesto} - Mensual: ${self.salario_mensual:.2f} - Anual: ${self.obtener_salario_anual():.2f}"

# Ejemplo
if __name__ == "__main__":
    emp = Empleado("Laura", "Analista", 2000)
    print(emp.mostrar_info())
    print(emp.aplicar_aumento(10))
    print(emp.mostrar_info())
