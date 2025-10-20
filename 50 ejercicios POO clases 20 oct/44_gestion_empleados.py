class RegistroEmpleados:  # Registro simple de empleados
    def __init__(self):  # Constructor
        self.empleados = {}  # Diccionario id: nombre

    def agregar(self, id_emp, nombre):  # Añade empleado
        self.empleados[id_emp] = nombre  # Guarda en diccionario

    def eliminar(self, id_emp):  # Elimina por id
        if id_emp in self.empleados:  # Si existe
            del self.empleados[id_emp]  # Borra entrada
            return True  # Retorna True
        return False  # No encontrado

if __name__ == "__main__":  # Demo
    reg = RegistroEmpleados()  # Crea registro
    reg.agregar(1, 'Luis')  # Agrega empleado
    print(reg.eliminar(1))  # Elimina empleado y muestra True