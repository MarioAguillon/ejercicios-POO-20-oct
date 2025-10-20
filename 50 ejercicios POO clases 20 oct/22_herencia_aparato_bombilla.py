# Ejercicio 22 - Herencia Aparato -> Lampara / Bombillo

class Aparato:  # clase padre
    def __init__(self, marca):  # constructor con marca
        self.marca = marca  # guarda la marca del aparato

    def encender(self):  # método común
        return f"{self.marca} encendido"  # mensaje general al encender

class Lampara(Aparato):  # clase hija Lampara hereda de Aparato
    def encender(self):  # sobrescribe método del padre
        return f"Lámpara {self.marca} encendida con luz cálida"  # comportamiento específico

class Bombillo(Aparato):  # clase hija Bombillo hereda de Aparato
    def encender(self):  # sobrescritura también aquí
        return f"Bombillo {self.marca} emitiendo luz"  # comportamiento particular

# Ejemplo de uso
if __name__ == "__main__":  # punto de inicio
    lampara = Lampara("Philips")  # se crea objeto Lampara
    bombillo = Bombillo("LedMaster")  # se crea objeto Bombillo 

    print(lampara.encender())  # llama método sobrescrito en Lampara
    print(bombillo.encender())  # llama método sobrescrito en Bombillo
