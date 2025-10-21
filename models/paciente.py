class Paciente:
    def __init__(self, dni, nombre, empresa):
        self.dni = dni
        self.nombre = nombre
        self.empresa = empresa

    def __str__(self):
        return f"{self.nombre} ({self.dni}) - Empresa: {self.empresa}"
