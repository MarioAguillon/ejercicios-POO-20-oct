class Paciente:  # Paciente con nombre y edad
    def __init__(self, nombre, edad):  # Constructor
        self.nombre = nombre  # Nombre paciente
        self.edad = edad  # Edad paciente

class AgendaMedica:  # Agenda para citas
    def __init__(self):  # Constructor
        self.citas = []  # Lista de tuplas (paciente, fecha)

    def agendar(self, paciente, fecha):  # Agendar cita
        self.citas.append((paciente, fecha))  # Añade cita

    def listar(self):  # Lista citas
        return self.citas  # Retorna lista de citas

if __name__ == "__main__":  # Demo
    a = AgendaMedica()  # Crea agenda
    p = Paciente('Laura', 30)  # Crea paciente
    a.agendar(p, '2025-10-21')  # Agenda cita
    print(a.listar())  # Muestra citas