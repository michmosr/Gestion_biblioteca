class Usuario:
    def __init__(self, cedula, nombre, apellidos):
        self.cedula = cedula
        self.nombre = nombre
        self.apellidos = apellidos

    def __str__(self):
        return f"{self.cedula} - {self.nombre} {self.apellidos}"
