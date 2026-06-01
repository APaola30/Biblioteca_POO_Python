from biblioteca import Biblioteca
from exceptions import ErrorAlGuardar, LibroNoEncontradoError, UsuarioNoEncontradoError
from persistencia import persistencia

persistencia = persistencia()

try:
    biblioteca = persistencia.cargar()
except FileNotFoundError:
    print("Archivo de biblioteca no encontrado. Creando una nueva biblioteca.")
    from data import data_libros, data_usuarios

    biblioteca = Biblioteca("Biblioteca Central")
    biblioteca.libros.extend(data_libros)
    biblioteca.usuarios.extend(data_usuarios)


print("Libros disponibles en la biblioteca:")
for libro in biblioteca.libros_disponibles:
    print(f"- {libro.descripcion}")

while True:
    try:
        cedula = input("Ingrese la cédula del usuario: ")
        usuario = biblioteca.buscar_usuario(cedula)
        print(f"Bienvenido, {usuario.nombre}!")
        break
    except UsuarioNoEncontradoError:
        print("Error: Usuario no encontrado")


accion = input(
    "Que desea realizar? \n "
    "S - Solicitar un libro \n "
    "D - Devolver un libro \n "
    "Ingrese la letra correspondiente a la acción: "
)
if accion.lower() == "s":
    titulo_libro = input("Ingrese el título del libro que desea solicitar: ")
    try:
        libro = biblioteca.buscar_libro(titulo_libro)
        print(f"El libro '{libro.titulo}' está disponible para préstamo.")
    except LibroNoEncontradoError:
        print(f"Error: El libro '{titulo_libro}' no está disponible para préstamo.")

    libro.prestar()
    resultado = usuario.solicitar_libro(titulo_libro)
    print(resultado)


elif accion.lower() == "d":
    titulo_libro = input("Ingrese el título del libro que desea devolver: ")
    try:
        libro = biblioteca.buscar_libro_devolucion(titulo_libro)
    except LibroNoEncontradoError:
        print(
            f"Error: El libro '{titulo_libro}' no se encuentra en los libros prestados."
        )

    resultado = usuario.devolver_libro(titulo_libro)
    resultado_devolucion = libro.devolver()
    print(f"El libro '{libro.titulo}' ha sido devuelto.")

try:
    persistencia.guardar(biblioteca)
except ErrorAlGuardar:
    print("Error al guardar la biblioteca")

exit()
