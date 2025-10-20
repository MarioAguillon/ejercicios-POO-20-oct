class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.velocidad = 0 # velocidad inicial en km/h
        
        def acelerar(self, incremento):
            if incremento <= 0:
                return "el incremento debe ser positivo"
            self.velocidad += incremento
            return f"{self.marca} {self.modelo} aceleró a {self.velocidad} km/h"
        
    def frenar(self, decremento):
        if decremento <= 0:
            return "el decremento debe ser positivo"
        self.velocidad = max(0, self.velocidad-decremento)
        return f"{self.marca} {self.modelo} frenó a {self.velocidad} km/h"
    def obtener_velocidad(self):
        return f"Velocidad actual: {self.velocidad} km/h"
    
    
     #ejemplo
     
    if __name__ == "__name__":
        Vehiculo = Vehiculo("Toyota", "Corolla")
        print(Vehiculo.acelerar(30))
        print(Vehiculo.frenar(10))
        print(Vehiculo.obtener_velocidad())