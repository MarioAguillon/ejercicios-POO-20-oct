from abc import ABC, abstractmethod  # Import para clases abstractas (módulo estándar)
class Notificador(ABC):  # Clase abstracta Notificador
    @abstractmethod
    def enviar(self, destinatario, mensaje):  # Método abstracto enviar
        pass  # Se implementa en subclases

class NotificadorEmail(Notificador):  # Implementación concreta
    def enviar(self, destinatario, mensaje):  # Envía por 'email' (simulado)
        return f"Email a {destinatario}: {mensaje}"  # Retorna texto simulando envío

if __name__ == "__main__":  # Demo
    n = NotificadorEmail()  # Crea notificador email
    print(n.enviar('usuario@ejemplo.com', 'Hola'))  # Envía mensaje simulado