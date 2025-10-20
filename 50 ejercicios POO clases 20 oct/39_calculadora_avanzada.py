class Calculadora:  # Calculadora con operaciones
    def sumar(self, a, b):  # Suma
        return a + b  # Retorna suma

    def restar(self, a, b):  # Resta
        return a - b  # Retorna resta

    def multiplicar(self, a, b):  # Multiplicación
        return a * b  # Retorna producto

    def dividir(self, a, b):  # División con manejo de cero
        if b == 0:  # Evita división por cero
            return None  # Retorna None si b es 0
        return a / b  # Retorna resultado

if __name__ == "__main__":  # Demo
    calc = Calculadora()  # Crea calculadora
    print(calc.sumar(5, 3))  # 8
    print(calc.dividir(10, 2))  # 5.0