class Cancion:  # Canción con título y artista
    def __init__(self, titulo, artista):  # Constructor
        self.titulo = titulo  # Título canción
        self.artista = artista  # Artista canción

class Playlist:  # Lista de canciones
    def __init__(self):  # Constructor
        self.canciones = []  # Lista vacía

    def añadir(self, cancion):  # Añade canción a la playlist
        self.canciones.append(cancion)  # Añade a la lista

    def siguiente(self):  # Retorna y elimina la primera canción
        if self.canciones:  # Si hay canciones
            return self.canciones.pop(0)  # Quita y retorna primera
        return None  # Si está vacía

if __name__ == "__main__":  # Demo
    pl = Playlist()  # Crea playlist
    pl.añadir(Cancion('Song1', 'Artista1'))  # Añade canción
    s = pl.siguiente()  # Obtiene siguiente canción
    print(s.titulo if s else 'Vacía')  # Imprime título