class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        # Inicializa la cuenta con titular y saldo
        self.titular = titular
        self.__saldo = saldo_inicial  # privado por convención

    def depositar(self, cantidad):
        # Depositar sólo si la cantidad es positiva
        if cantidad <= 0:
            return "La cantidad debe ser positiva"
        self.__saldo += cantidad
        return f"Depósito: {cantidad}. Nuevo saldo: {self.__saldo}"

    def retirar(self, cantidad):
        # Retirar sólo si hay suficiente saldo y cantidad positiva
        if cantidad <= 0:
            return "La cantidad debe ser positiva"
        if cantidad > self.__saldo:
            return "Fondos insuficientes"
        self.__saldo -= cantidad
        return f"Retiro: {cantidad}. Nuevo saldo: {self.__saldo}"

    def consultar_saldo(self):
        # Devuelve el saldo actual (método público)
        return f"Saldo de {self.titular}: {self.__saldo}"

# Ejemplo
if __name__ == "__main__":
    c = CuentaBancaria("Ana", 100)
    print(c.depositar(50))
    print(c.retirar(30))
    print(c.consultar_saldo())
