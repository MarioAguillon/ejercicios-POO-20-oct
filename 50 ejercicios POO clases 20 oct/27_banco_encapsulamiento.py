class Cuenta:  # Clase Cuenta bancaria
    def __init__(self, titular, saldo=0):  # Constructor con titular y saldo inicial
        self.titular = titular  # Atributo público titular
        self.__saldo = saldo  # Atributo privado saldo

    def depositar(self, cantidad):  # Método para depositar
        if cantidad > 0:  # Valida cantidad positiva
            self.__saldo += cantidad  # Suma al saldo privado
            return True  # Retorna True si ok
        return False  # Retorna False si inválido

    def retirar(self, cantidad):  # Método para retirar
        if 0 < cantidad <= self.__saldo:  # Valida fondos suficientes
            self.__saldo -= cantidad  # Resta del saldo privado
            return True  # Retorna True si ok
        return False  # Retorna False si insuficiente

    def consultar_saldo(self):  # Accesor público para saldo
        return self.__saldo  # Devuelve saldo privado

if __name__ == "__main__":  # Demo
    c = Cuenta('Ana', 1000)  # Crea cuenta con 1000
    c.depositar(500)  # Deposita 500
    c.retirar(200)  # Retira 200
    print(c.consultar_saldo())  # Muestra saldo actual