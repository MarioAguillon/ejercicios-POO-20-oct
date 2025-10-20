class Calculadora:
    def __init__(self):
        # No necesita atributos iniciales complejos
        self.resultado = 0        # guarda el último resultado
        self.historial = []       # lista para guardar operaciones

    def _registrar(self, texto):
        # Método privado para añadir al historial
        self.historial.append(texto)

    def sumar(self, a, b):
        self.resultado = a + b
        self._registrar(f"{a} + {b} = {self.resultado}")
        return self.resultado

    def restar(self, a, b):
        self.resultado = a - b
        self._registrar(f"{a} - {b} = {self.resultado}")
        return self.resultado

    def multiplicar(self, a, b):
        self.resultado = a * b
        self._registrar(f"{a} * {b} = {self.resultado}")
        return self.resultado

    def dividir(self, a, b):
        if b == 0:
            # Validación: no dividir por cero
            return "Error: división por cero"
        self.resultado = a / b
        self._registrar(f"{a} / {b} = {self.resultado}")
        return self.resultado

# Ejemplo
if __name__ == "__main__":
    calc = Calculadora()
    print(calc.sumar(5,3))
    print(calc.dividir(10,0))
    print("Historial:", calc.historial)
