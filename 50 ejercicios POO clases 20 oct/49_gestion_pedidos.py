class Pedido:  # Pedido con id y lista de productos
    def __init__(self, id_pedido, productos):  # Constructor
        self.id = id_pedido  # ID pedido
        self.productos = productos  # Lista de productos

class GestionPedidos:  # Gestor de pedidos
    def __init__(self):  # Constructor
        self.pedidos = {}  # Diccionario id: Pedido

    def agregar(self, pedido):  # Agrega pedido
        self.pedidos[pedido.id] = pedido  # Guarda en diccionario

if __name__ == "__main__":  # Demo
    g = GestionPedidos()  # Crea gestor
    g.agregar(Pedido(1, ['A', 'B']))  # Agrega pedido
    print(list(g.pedidos.keys()))  # Imprime ids de pedidos