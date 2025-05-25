class Libro:
    def __init__(self, id_libro, nombre, autor):
        self.id_libro = id_libro
        self.nombre = nombre
        self.autor = autor
        self.disponible = True
        self.prestado_a = None

    def __str__(self):
        estado = "Disponible" if self.disponible else f"Prestado a {self.prestado_a}"
        return f"{self.id_libro} - {self.nombre} ({self.autor}) [{estado}]"
