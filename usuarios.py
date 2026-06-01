from abc import ABC, abstractmethod
from typing import Protocol

from exceptions import TituloInvalidoError


class SolicitanteProtocol(Protocol):
    def solicitar_libro(self, titulo: str) -> str:
        """Solicita un libro por su título."""
        ...


class UsuarioBase(ABC):
    @abstractmethod
    def solicitar_libro(self):
        """Solicita un libro por su título."""
        pass


class Usuario(UsuarioBase):
    def __init__(self, nombre, cedula):
        self.nombre = nombre
        self.cedula = cedula

    def solicitar_libro(self, titulo):
        return f"Solicitud del libro '{titulo}' realizada"

    def devolver_libro(self, titulo):
        return f"Devolución del libro '{titulo}' realizada"

    @property
    def nombre_completo(self):
        return f"{self.nombre} ({self.cedula})"


class Estudiante(Usuario):
    def __init__(self, nombre, cedula, carrera):
        super().__init__(nombre, cedula)
        self.carrera = carrera
        self.limite_libros = 3
        self.libros_prestados = []

    def solicitar_libro(self, titulo):
        if not titulo:
            raise TituloInvalidoError("El título del libro no es válido.")
        if len(self.libros_prestados) < self.limite_libros:
            self.libros_prestados.append(titulo)
            return f"Solicitud del libro '{titulo}' realizada"
        else:
            return "Límite de libros alcanzado. No se puede solicitar más libros."

    def devolver_libro(self, titulo):
        if titulo in self.libros_prestados:
            self.libros_prestados.remove(titulo)
            return f"Devolución del libro '{titulo}' realizada"
        else:
            return f"No se encuentra el libro '{titulo}' en los libros prestados."

    @classmethod
    def crear_estudiante_sistemas(cls, nombre, cedula):
        return cls(nombre, cedula, carrera="Sistemas")


class Profesor(Usuario):
    def __init__(self, nombre, cedula, departamento):
        super().__init__(nombre, cedula)
        self.departamento = departamento
        self.limite_libros = None
        self.libros_prestados = []

    def solicitar_libro(self, titulo):
        self.libros_prestados.append(titulo)
        return f"Solicitud del libro '{titulo}' realizada"

    def devolver_libro(self, titulo):
        if titulo in self.libros_prestados:
            self.libros_prestados.remove(titulo)
            return f"Devolución del libro '{titulo}' realizada"
        else:
            return f"No se encuentra el libro '{titulo}' en los libros prestados."
