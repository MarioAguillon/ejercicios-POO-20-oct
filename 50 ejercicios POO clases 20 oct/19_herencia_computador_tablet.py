# Ejercicio 19 - Dispositivo -> Computador / Tablet

class Dispositivo:
    def __init__(self, marca): 
        self.marca = marca

    def encender(self):
        return f"{self.marca} encendiendo..."

class Computador(Dispositivo):
    def encender(self):
        return f"💻 Computador {self.marca} iniciando sistema operativo."

class Tablet(Dispositivo):
    def encender(self):
        return f"📱 Tablet {self.marca} encendiendo pantalla táctil."

if __name__ == "__main__":
    pc = Computador("Lenovo")
    tab = Tablet("Samsung")

    print(pc.encender())
    print(tab.encender())
