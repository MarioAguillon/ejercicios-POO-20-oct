class Carrito:  # Carrito de compras simple
    def __init__(self):  # Constructor
        self.items = {}  # Diccionario producto: cantidad

    def añadir(self, producto, cantidad=1):  # Añadir producto
        self.items[producto] = self.items.get(producto, 0) + cantidad  # Suma cantidad

    def total_items(self):  # Cuenta total de ítems
        return sum(self.items.values())  # Suma cantidades

if __name__ == "__main__":  # Demo
    c = Carrito()  # Crea carrito
    c.añadir('Manzana', 3)  # Añade 3 manzanas
    c.añadir('Pan', 2)  # Añade 2 panes
    print(c.total_items())  # Muestra total de ítems