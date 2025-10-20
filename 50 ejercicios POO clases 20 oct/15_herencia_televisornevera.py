# Ejercicio 15 - Electrodomestico -> Televisor/Nevera
 
class Electrodomestico:  # Clase padre
    def __init__(self, marca):# Constructor de la clase Electrodomestico
        self.marca = marca#    atributo común

    def encender(self):# llama encender de Electrodomestico
        return f"{self.marca} encendido." # devuelve un mensaje indicando que el electrodomestico está encendido

class Televisor(Electrodomestico): # hereda de Electrodomestico
    def cambiar_canal(self, canal): # cambia el canal del televisor
        return f"Canal cambiado a {canal}" #    devuelve un mensaje indicando que el canal del televisor ha cambiado

class Nevera(Electrodomestico):# hereda de Electrodomestico
    def enfriar(self): # enfriar la nevera
        return "La nevera está enfriando..." #    devuelve un mensaje indicando que la nevera está enfriando

if __name__ == "__main__": # Ejemplo de uso
    tv = Televisor("Samsung") # crea un nuevo televisor con marca "Samsung"
    nv = Nevera("LG") # crea un nuevo nevera con marca "LG"

    print(tv.encender()) #    imprime el mensaje de encendido del televisor
    print(tv.cambiar_canal(5))#    imprime el mensaje de cambio de canal del televisor
    print(nv.encender())#    imprime el mensaje de encendido de la nevera
    print(nv.enfriar())#    imprime el mensaje de enfriamiento de la nevera