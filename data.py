from libros import Electronico, Fisico
from usuarios import Estudiante

libro1 = Electronico(
    "Cien Años de Soledad", "Gabriel García Márquez", "978-0-679-40174-1"
)
libro2 = Fisico("Mujercitas", "Louisa May Alcott", "978-0-14-240876-6")
libro3 = Fisico("El Gran Gatsby", "F. Scott Fitzgerald", "978-0-7432-7356-5")
libro4 = Fisico("Orgullo y Prejuicio", "Jane Austen", "978-0-14-143951-8")
libro5 = Fisico("Frankenstein", "Mary Shelley", "978-0-14-143947-1")
libro6 = Fisico("Don Quijote de la Mancha", "Miguel de Cervantes", "978-0-14-243723-0")
libro7 = Fisico("La Metamorfosis", "Franz Kafka", "978-0-14-243733-9")
libro8 = Fisico("El Principito", "Antoine de Saint-Exupéry", "978-0-14-310502-9")
libro9 = Fisico("Moby Dick", "Herman Melville", "978-0-14-143955-5")
libro10 = Fisico("Hamlet", "William Shakespeare", "978-0-14-101586-6")

estudiante1 = Estudiante("Juan Pérez", "12345678", "Ingeniería")
estudiante2 = Estudiante("María López", "87654321", "Medicina")
estudiante3 = Estudiante("Carlos Gómez", "11223344", "Derecho")
estudiante4 = Estudiante("Ana Torres", "44332211", "Arquitectura")
estudiante5 = Estudiante("Luis Fernández", "55667788", "Psicología")
estudiante6 = Estudiante("Sofía Martínez", "99887766", "Biología")
estudiante7 = Estudiante("Diego Ramírez", "66778899", "Economía")
estudiante8 = Estudiante("Laura Sánchez", "33445566", "Filosofía")
estudiante9 = Estudiante("Miguel Díaz", "77889900", "Sociología")
estudiante10 = Estudiante("Valentina Ruiz", "22334455", "Comunicación")

data_libros = [
    libro1,
    libro2,
    libro3,
    libro4,
    libro5,
    libro6,
    libro7,
    libro8,
    libro9,
    libro10,
]
data_usuarios = [
    estudiante1,
    estudiante2,
    estudiante3,
    estudiante4,
    estudiante5,
    estudiante6,
    estudiante7,
    estudiante8,
    estudiante9,
    estudiante10,
]
