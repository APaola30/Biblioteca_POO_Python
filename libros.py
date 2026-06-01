from abc import ABC, abstractmethod
from typing import Protocol

from exceptions import ErrorDisponibilidad


class LibroProtocol(Protocol):
    def prestar(self) -> None:
        """Marca el libro como prestado."""
        ...

    def calcular_duracion(self) -> None:
        """Calcula la duración del préstamo."""
        ...


class LibroBase(ABC):
    @abstractmethod
    def prestar(self):
        """Marca el libro como prestado."""
        pass

    @abstractmethod
    def devolver(self):
        """Marca el libro como devuelto."""
        pass


class Libro(LibroBase):
    def __init__(self, titulo, autor, ISBN, disponibilidad=True, prestamos=0):
        self.titulo = titulo
        self.autor = autor
        self.ISBN = ISBN
        self.disponibilidad = disponibilidad
        self.__prestamos = prestamos

    @classmethod
    def crear_no_displonible(cls, titulo, autor, ISBN):
        return cls(titulo, autor, ISBN, disponibilidad=False)

    def __str__(self):
        return f"Libro: {self.titulo} por {self.autor}, ISBN: {self.ISBN}, Disponible: {self.disponibilidad}"

    def prestar(self):
        if not self.disponibilidad:
            raise ErrorDisponibilidad(
                f"El libro '{self.titulo}' no está disponible para préstamo."
            )
        elif self.disponibilidad:
            self.disponibilidad = False
            self.__prestamos += 1
            print(
                f"El libro '{self.titulo}' ha sido prestado. Cantidad de préstamos: {self.__prestamos}"
            )

    def devolver(self):
        self.disponibilidad = True

    @property
    def es_popular(self):
        return self.__prestamos > 5

    @property
    def veces_prestado(self):
        return self.__prestamos

    @veces_prestado.setter
    def veces_prestado(self, prestamos):
        if prestamos < 0:
            raise ValueError("La cantidad de préstamos no puede ser negativa.")
        self.__prestamos = prestamos

    @property
    def descripcion(self):
        return f"'{self.titulo}' por {self.autor} (ISBN: {self.ISBN})"


class Electronico(Libro):
    def __init__(self, titulo, autor, ISBN, disponibilidad=True, prestamos=0):
        super().__init__(titulo, autor, ISBN, disponibilidad, prestamos)

    def calcular_duracion(self):
        return "La duración del préstamo para libros electrónicos es de 14 días."


class Fisico(Libro):
    def __init__(self, titulo, autor, ISBN, disponibilidad=True, prestamos=0):
        super().__init__(titulo, autor, ISBN, disponibilidad, prestamos)

    def calcular_duracion(self):
        return "La duración del préstamo para libros físicos es de 30 días."
