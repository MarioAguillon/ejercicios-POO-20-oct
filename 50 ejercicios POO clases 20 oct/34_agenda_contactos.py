class Contacto:  # Representa un contacto
    def __init__(self, nombre, telefono):  # Constructor
        self.nombre = nombre  # Nombre contacto
        self.telefono = telefono  # Teléfono contacto

class Agenda:  # Agenda para contactos
    def __init__(self):  # Constructor inicia lista vacía
        self.contactos = []  # Lista de contactos

    def agregar(self, contacto):  # Agrega contacto
        self.contactos.append(contacto)  # Añade a la lista

    def buscar(self, nombre):  # Busca por nombre
        for c in self.contactos:  # Itera contactos
            if c.nombre == nombre:  # Compara nombre
                return c  # Retorna contacto encontrado
        return None  # No encontrado

if __name__ == "__main__":  # Demo
    ag = Agenda()  # Crea agenda
    ag.agregar(Contacto('Ana', '300111222'))  # Agrega contacto
    encontrado = ag.buscar('Ana')  # Busca por nombre
    print(encontrado.telefono if encontrado else 'No encontrado')  # Muestra teléfono