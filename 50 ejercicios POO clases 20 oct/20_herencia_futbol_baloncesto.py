# Ejercicio 20 - EquipoDeporte -> Futbol / Baloncesto

class EquipoDeporte:
    def __init__(self, nombre):
        self.nombre = nombre

    def jugar(self):
        return "El equipo está jugando."

class Futbol(EquipoDeporte):
    def jugar(self):
        return f"⚽ El equipo {self.nombre} está jugando fútbol."

class Baloncesto(EquipoDeporte):
    def jugar(self):
        return f"🏀 El equipo {self.nombre} está jugando baloncesto."

if __name__ == "__main__":
    f = Futbol("Los Tigres")
    b = Baloncesto("Los Águilas")

    print(f.jugar())
    print(b.jugar())
