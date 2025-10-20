class Mascota:
    def __init__(self, nombre, edad, especie):
        # Constructor: crea la mascota con nombre, edad y especie
        self.nombre = nombre      # almacena el nombre
        self.edad = edad          # almacena la edad
        self.especie = especie    # almacena la especie
        self.hambre = 50          # nivel de hambre (0-100), valor inicial
        self.energia = 100        # energía (0-100), valor inicial

    def comer(self, cantidad=10):
        # Alimenta la mascota: reduce hambre y aumenta energía
        self.hambre = max(0, self.hambre - cantidad)           # no bajar de 0
        self.energia = min(100, self.energia + cantidad // 2)  # no pasar de 100
        return f"{self.nombre} comió. Hambre: {self.hambre}, Energía: {self.energia}"

    def dormir(self, horas=8):
        # La mascota duerme: recupera energía y aumenta un poco el hambre
        recuperacion = horas * 10
        self.energia = min(100, self.energia + recuperacion)
        self.hambre = min(100, self.hambre + horas * 2)
        return f"{self.nombre} durmió {horas}h. Energía: {self.energia}, Hambre: {self.hambre}"

    def mostrar_estado(self):
        # Devuelve una cadena con el estado actual
        return f"{self.nombre} ({self.especie}) - Edad: {self.edad}, Hambre: {self.hambre}, Energía: {self.energia}"

# Ejemplo de uso
if __name__ == "__main__":
    mascota = Mascota("Max", 3, "Perro")
    print(mascota.mostrar_estado())
    print(mascota.comer(20))
    print(mascota.dormir(4))

            

