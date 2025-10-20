# Ejercicio 18 - AnimalMarino -> Pez / Delfin

class AnimalMarino:
    def __init__(self, nombre):
        self.nombre = nombre

    def nadar(self):
        return f"{self.nombre} está nadando."

class Pez(AnimalMarino):
    def nadar(self):
        return f"El pez {self.nombre} nada moviendo su cola."

class Delfin(AnimalMarino):
    def nadar(self):
        return f"El delfín {self.nombre} salta y nada alegremente."

if __name__ == "__main__":
    pez = Pez("Nemo")
    delfin = Delfin("Flipper")

    print(pez.nadar())
    print(delfin.nadar())
