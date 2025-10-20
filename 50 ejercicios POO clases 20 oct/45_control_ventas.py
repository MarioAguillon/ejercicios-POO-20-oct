class Venta:  # Venta con producto y cantidad
    def __init__(self, producto, cantidad):  # Constructor
        self.producto = producto  # Producto vendido
        self.cantidad = cantidad  # Cantidad vendida

class RegistroVentas:  # Registro de ventas
    def __init__(self):  # Constructor
        self.ventas = []  # Lista de ventas

    def registrar(self, venta):  # Agrega venta
        self.ventas.append(venta)  # Añade a la lista

    def total_unidades(self):  # Suma unidades vendidas
        return sum(v.cantidad for v in self.ventas)  # Retorna suma

if __name__ == "__main__":  # Demo
    r = RegistroVentas()  # Crea registro
    r.registrar(Venta('Camisa', 2))  # Registra venta
    print(r.total_unidades())  # Imprime total unidades