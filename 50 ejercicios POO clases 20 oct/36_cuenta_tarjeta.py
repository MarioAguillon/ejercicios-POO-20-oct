class Tarjeta:  # Representa una tarjeta de crédito/débito
    def __init__(self, titular, limite):  # Constructor
        self.titular = titular  # Titular tarjeta
        self.limite = limite  # Límite de crédito
        self.deuda = 0  # Deuda inicial

    def comprar(self, monto):  # Realiza una compra
        if monto > 0 and (self.deuda + monto) <= self.limite:  # Valida límite
            self.deuda += monto  # Incrementa deuda
            return True  # Compra permitida
        return False  # Compra rechazada

    def pagar(self, monto):  # Pagar deuda
        if 0 < monto <= self.deuda:  # Valida monto a pagar
            self.deuda -= monto  # Reduce deuda
            return True  # Pago exitoso
        return False  # Pago inválido

if __name__ == "__main__":  # Demo
    t = Tarjeta('Pedro', 1000)  # Crea tarjeta con límite 1000
    print(t.comprar(200))  # Compra 200
    print(t.pagar(50))  # Paga 50
    print(t.deuda)  # Muestra deuda