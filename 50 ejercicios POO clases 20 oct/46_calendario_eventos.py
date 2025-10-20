class Evento:  # Evento con nombre y fecha
    def __init__(self, nombre, fecha):  # Constructor
        self.nombre = nombre  # Nombre evento
        self.fecha = fecha  # Fecha evento (cadena)

class Calendario:  # Calendario que guarda eventos
    def __init__(self):  # Constructor
        self.eventos = []  # Lista de eventos

    def agregar(self, evento):  # Agrega evento
        self.eventos.append(evento)  # Añade a la lista

    def proximos(self):  # Retorna lista de próximas fechas (simple)
        return [e.nombre + ' - ' + e.fecha for e in self.eventos]  # Lista simplificada

if __name__ == "__main__":  # Demo
    cal = Calendario()  # Crea calendario
    cal.agregar(Evento('Exposición', '2025-11-01'))  # Agrega evento
    print(cal.proximos())  # Muestra próximos eventos