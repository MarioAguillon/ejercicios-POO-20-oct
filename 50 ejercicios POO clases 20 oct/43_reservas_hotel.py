class Habitacion:  # Habitación con número y ocupada
    def __init__(self, numero):  # Constructor
        self.numero = numero  # Número habitación
        self.ocupada = False  # Estado ocupada

    def reservar(self):  # Reservar habitación
        if not self.ocupada:  # Si no está ocupada
            self.ocupada = True  # Marca ocupada
            return True  # Ok
        return False  # Si ya estaba ocupada

    def liberar(self):  # Liberar habitación
        if self.ocupada:  # Si estaba ocupada
            self.ocupada = False  # Marca libre
            return True  # Ok
        return False  # Si ya estaba libre

if __name__ == "__main__":  # Demo
    h = Habitacion(101)  # Crea habitación 101
    print(h.reservar())  # Reserva habitación
    print(h.liberar())  # Libera habitación