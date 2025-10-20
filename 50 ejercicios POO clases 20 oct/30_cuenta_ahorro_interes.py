class CuentaAhorro:  # Cuenta de ahorro simple
    def __init__(self, titular, tasa=0.01):  # Constructor recibe tasa anual
        self.titular = titular  # Titular cuenta
        self.saldo = 0  # Saldo inicial
        self.tasa = tasa  # Tasa anual

    def depositar(self, cantidad):  # Depositar dinero
        if cantidad > 0:  # Valida cantidad positiva
            self.saldo += cantidad  # Suma al saldo
            return True  # Ok
        return False  # Invalid

    def aplicar_interes(self):  # Aplica interés simple anual (ejemplo)
        interes = self.saldo * self.tasa  # Calcula interés
        self.saldo += interes  # Suma interés al saldo
        return interes  # Retorna el interés aplicado

if __name__ == "__main__":  # Demo
    ca = CuentaAhorro('María', 0.02)  # Crea cuenta con 2% anual
    ca.depositar(1000)  # Deposita 1000
    print(ca.aplicar_interes())  # Muestra interés ganado
    print(ca.saldo)  # Muestra saldo final