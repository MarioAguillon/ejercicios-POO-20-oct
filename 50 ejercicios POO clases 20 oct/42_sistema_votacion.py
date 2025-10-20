class Candidato:  # Candidato con nombre y votos
    def __init__(self, nombre):  # Constructor
        self.nombre = nombre  # Nombre candidato
        self.votos = 0  # Votos iniciales

    def recibir_voto(self):  # Incrementa votos
        self.votos += 1  # Suma 1 al contador

class Votacion:  # Sistema de votación simple
    def __init__(self):  # Constructor
        self.candidatos = {}  # Diccionario nombre: Candidato

    def agregar(self, nombre):  # Agrega candidato
        self.candidatos[nombre] = Candidato(nombre)  # Crea candidato

    def votar(self, nombre):  # Registrar voto
        if nombre in self.candidatos:  # Si existe candidato
            self.candidatos[nombre].recibir_voto()  # Suma voto
            return True  # Ok
        return False  # No existe candidato

if __name__ == "__main__":  # Demo
    v = Votacion()  # Crea votación
    v.agregar('Ana')  # Agrega candidata
    v.votar('Ana')  # Vota por Ana
    print(v.candidatos['Ana'].votos)  # Imprime votos