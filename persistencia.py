import json
from datetime import datetime

from biblioteca import Biblioteca
from libros import Fisico
from usuarios import Estudiante, Profesor


class persistencia:
    def __init__(self, archivo="biblioteca.json") -> None:
        self.archivo = archivo

    def guardar(self, biblioteca):
        datos = {
            "nombre": biblioteca.nombre,
            "usuarios": [usuario.__dict__ for usuario in biblioteca.usuarios],
            "libros": [libro.__dict__ for libro in biblioteca.libros],
            "fecha_guardado": datetime.now().isoformat(),
        }
        with open(self.archivo, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)

    def cargar(self):
        with open(self.archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
        biblioteca = Biblioteca(datos["nombre"])
        for dato_libro in datos["libros"]:
            libro = Fisico(
                titulo=dato_libro["titulo"],
                autor=dato_libro["autor"],
                ISBN=dato_libro["ISBN"],
                disponibilidad=dato_libro["disponibilidad"],
                prestamos=dato_libro["_Libro__prestamos"],
            )
            biblioteca.libros.append(libro)

        for dato_usuario in datos["usuarios"]:
            if "carrera" in dato_usuario:
                usuario = Estudiante(
                    nombre=dato_usuario["nombre"],
                    cedula=dato_usuario["cedula"],
                    carrera=dato_usuario["carrera"],
                )
            else:
                usuario = Profesor(
                    nombre=dato_usuario["nombre"],
                    cedula=dato_usuario["cedula"],
                    departamento=dato_usuario["departamento"],
                )
            biblioteca.usuarios.append(usuario)
        return biblioteca
