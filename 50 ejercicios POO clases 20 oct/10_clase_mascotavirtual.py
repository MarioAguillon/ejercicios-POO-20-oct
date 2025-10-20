class MascotaVirtual:# clase MascotaVirtual que representa a una mascota virtual en un sistema de chatbots
    def __init__(self, nombre, especie):  # inicializa la mascota virtual con un nombre y una especie

        self.nombre = nombre# inicializa el nombre de la mascota virtual
        self.especie = especie  # inicializa la especie de la mascota virtual
        self.estado_animo = "Feliz"  # estado inicial

    def alimentar(self):  #  alimenta a la mascota virtual
        self.estado_animo = "Satisfecho"  # actualiza el estado de ánimo a satisfecho
        return f"{self.nombre} está {self.estado_animo}"  #  devuelve un mensaje indicando que la mascota está satisfecho

    def jugar(self):  # juega a la mascota virtual
        self.estado_animo = "Animado"  # actualiza el estado de ánimo a animado
        return f"{self.nombre} está {self.estado_animo}"  #    devuelve un mensaje indicando que la mascota está animado

    def dormir(self): #  dorme a la mascota virtual
        self.estado_animo = "Durmiendo" # actualiza el estado de ánimo a durmiendo
        return f"{self.nombre} está {self.estado_animo}"  #    devuelve un mensaje indicando que la mascota está durmiendo

    def mostrar_estado(self):  # muestra el estado de la mascota virtual (nombre, especie y estado de ánimo)
        return f"{self.nombre} ({self.especie}) - {self.estado_animo}"  #    devuelve un mensaje con el nombre, la especie y el estado de ánimo de la mascota virtual

# Ejemplo
if __name__ == "__main__":  # Ejemplo de uso de la clase MascotaVirtual
    v = MascotaVirtual("Luna", "Gato")  # crea un nuevo objeto MascotaVirtual con nombre "Luna" y especie "Gato"
    print(v.mostrar_estado())
    print(v.alimentar())
    print(v.jugar())
