from exceptions import LibroNoEncontradoError, UsuarioNoEncontradoError


class Biblioteca:
    def __init__(self, nombre) -> None:
        self.nombre = nombre
        self.libros = []
        self.usuarios = []

    @property
    def libros_disponibles(self):
        return [libro for libro in self.libros if libro.disponibilidad]

    def buscar_usuario(self, cedula):
        for usuario in self.usuarios:
            if usuario.cedula == cedula:
                return usuario
        raise UsuarioNoEncontradoError(f"Usuario con cédula {cedula} no encontrado.")

    def buscar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo == titulo and libro.disponibilidad:
                return libro
        raise LibroNoEncontradoError(f"Libro '{titulo}' no encontrado o no disponible.")

    def buscar_libro_devolucion(self, titulo):
        for libro in self.libros:
            if libro.titulo == titulo and not libro.disponibilidad:
                return libro
        raise LibroNoEncontradoError(f"Libro '{titulo}' no encontrado o no disponible.")

    @staticmethod
    def validar_isbn(isbn):
        return len(isbn) >= 10
