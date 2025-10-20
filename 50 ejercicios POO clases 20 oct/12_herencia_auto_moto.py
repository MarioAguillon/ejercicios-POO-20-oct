# Ejercicio 12 - Vehiculo -> Auto/Moto

class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca    # todos los vehículos tienen marca
        self.modelo = modelo  # y modelo

    def descripcion(self):# muestra la marca y el modelo del vehículo
        return f"{self.marca} {self.modelo}"#    muestra la marca y el modelo del vehículo

class Auto(Vehiculo):# clase Auto que hereda de Vehiculo
    # Extiende Vehiculo
    def descripcion(self):
        return f"Auto: {self.marca} {self.modelo}"#    muestra la marca y el modelo del vehículo

class Moto(Vehiculo):# clase Moto que hereda de Vehiculo
    def descripcion(self):
        return f"Moto: {self.marca} {self.modelo}"  #    muestra la marca y el modelo del vehículo

if __name__ == "__main__": # Ejemplo de uso
    a = Auto("Mazda", "CX90")# crea un nuevo auto con marca "Mazda" y modelo "CX90"
    m = Moto("Yamaha", "MT")# crea un nuevo moto con marca "Yamaha" y modelo "MT"

    print(a.descripcion())
    print(m.descripcion())
