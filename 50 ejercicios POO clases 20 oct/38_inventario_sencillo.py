class Item:  # Item de inventario
    def __init__(self, nombre, cantidad):  # Constructor
        self.nombre = nombre  # Nombre item
        self.cantidad = cantidad  # Cantidad en stock

class Inventario:  # Inventario que guarda items
    def __init__(self):  # Constructor
        self.items = {}  # Diccionario nombre: Item

    def agregar(self, item):  # Agrega item al inventario
        if item.nombre in self.items:  # Si existe
            self.items[item.nombre].cantidad += item.cantidad  # Suma cantidad
        else:
            self.items[item.nombre] = item  # Añade nuevo item

if __name__ == "__main__":  # Demo
    inv = Inventario()  # Crea inventario
    inv.agregar(Item('Tornillo', 50))  # Agrega tornillos
    inv.agregar(Item('Tuerca', 30))  # Agrega tuercas
    print(inv.items.keys())  # Imprime nombres de items