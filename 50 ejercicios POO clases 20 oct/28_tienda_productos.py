class Producto:  # Clase Producto
    def __init__(self, nombre, precio, stock):  # Constructor
        self.nombre = nombre  # Nombre del producto
        self.precio = precio  # Precio unitario
        self.stock = stock  # Stock disponible

    def vender(self, cantidad):  # Vender cierta cantidad
        if 0 < cantidad <= self.stock:  # Verifica stock suficiente
            self.stock -= cantidad  # Reduce stock
            return True  # Venta exitosa
        return False  # Venta falla

    def valor_inventario(self):  # Calcula valor total en inventario
        return self.precio * self.stock  # Retorna producto precio*stock

if __name__ == "__main__":  # Prueba
    p = Producto('Cuaderno', 5, 20)  # Crea producto
    print(p.vender(3))  # Vende 3 unidades
    print(p.stock)  # Muestra stock restante
    print(p.valor_inventario())  # Muestra valor inventario