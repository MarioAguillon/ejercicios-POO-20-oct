class Vehiculo:  # Clase base Vehiculo
    def __init__(self, marca, modelo):  # Constructor recibe marca y modelo
        self.marca = marca  # Guarda la marca
        self.modelo = modelo  # Guarda el modelo
        self.velocidad = 0  # Velocidad inicial en 0

    def acelerar(self, incremento):  # Método para acelerar
        if incremento > 0:  # Valida incremento positivo
            self.velocidad += incremento  # Suma incremento a la velocidad
        return self.velocidad  # Retorna la velocidad actual

    def frenar(self):  # Método para frenar completamente
        self.velocidad = 0  # Pone la velocidad a 0
        return self.velocidad  # Retorna la velocidad (0)

class Auto(Vehiculo):  # Subclase Auto que hereda de Vehiculo
    def __init__(self, marca, modelo, puertas):  # Constructor con puertas
        super().__init__(marca, modelo)  # Llama al constructor padre
        self.puertas = puertas  # Guarda número de puertas

    def abrir_puertas(self):  # Método específico de Auto
        return f"{self.marca} {self.modelo} tiene {self.puertas} puertas"  # Mensaje

# Uso de ejemplo
if __name__ == "__main__":  # Bloque principal
    mi_auto = Auto('Toyota', 'Corolla', 4)  # Crea instancia Auto
    print(mi_auto.abrir_puertas())  # Muestra info de puertas
    print(mi_auto.acelerar(30))  # Acelera 30 km/h
    print(mi_auto.frenar())  # Frena y muestra velocidad