class BibiliotecaError(Exception):
    """Clase base para errores relacionados con la biblioteca."""

    pass


class TituloInvalidoError(BibiliotecaError):
    """Error que se lanza cuando el título de un libro es inválido."""

    pass


class ErrorDisponibilidad(BibiliotecaError):
    """Error que se lanza cuando un libro no está disponible para préstamo."""

    pass


class UsuarioNoEncontradoError(BibiliotecaError):
    """Error que se lanza cuando un usuario no es encontrado en la biblioteca."""

    pass


class LibroNoEncontradoError(BibiliotecaError):
    """Error que se lanza cuando un libro no es encontrado en la biblioteca."""

    pass


class ErrorAlGuardar(BibiliotecaError):
    """Error que se lanza cuando ocurre un problema al guardar la biblioteca."""

    pass
