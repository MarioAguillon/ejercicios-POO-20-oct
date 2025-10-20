class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def mostrar_info(self):
        return f"{self.nombre} - Precio: ${self.precio:.2f} - Stock: {self.stock}"

    def vender(self, unidades=1):
        # Vender unidades si hay stock suficiente
        if unidades <= 0:
            return "Cantidad inválida"
        if unidades > self.stock:
            return "Stock insuficiente"
        self.stock -= unidades
        total = unidades * self.precio
        return f"Vendidas {unidades}. Total: ${total:.2f}. Stock restante: {self.stock}"

    def reponer(self, unidades):
        if unidades <= 0:
            return "Cantidad inválida"
        self.stock += unidades
        return f"Stock repuesto. Nuevo stock: {self.stock}"

# Ejemplo
if __name__ == "__main__":
    p = Producto("LapTop", 1200.0, 5)
    print(p.mostrar_info())
    print(p.vender(2))
    print(p.reponer(3))
