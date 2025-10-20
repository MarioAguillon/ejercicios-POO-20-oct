class HistoriaClinica:  # Historia clínica simple
    def __init__(self, paciente):  # Constructor
        self.paciente = paciente  # Nombre paciente
        self.registros = []  # Lista registros

    def agregar_registro(self, texto):  # Agrega entrada textual
        self.registros.append(texto)  # Añade registro

if __name__ == "__main__":  # Demo
    hc = HistoriaClinica('Pedro')  # Crea historia clínica
    hc.agregar_registro('Presión: 120/80')  # Agrega registro
    print(hc.registros)  # Muestra registros