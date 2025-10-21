class FichaAtencion:
    def __init__(self, paciente, presion, frecuencia, observaciones):
        self.paciente = paciente
        self.presion = presion
        self.frecuencia = frecuencia
        self.observaciones = observaciones

    def mostrar_ficha(self):
        print("=== Ficha de Atención ===")
        print(f"Paciente: {self.paciente}")
        print(f"Presión arterial: {self.presion}")
        print(f"Frecuencia cardíaca: {self.frecuencia}")
        print(f"Observaciones: {self.observaciones}")
        print("=========================\n")
