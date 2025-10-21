from collections import deque

class ColaAtencion:
    def __init__(self):
        self.cola = deque()

    def agregar_paciente(self, paciente):
        self.cola.append(paciente)
        print(f"Paciente {paciente.nombre} agregado a la cola.\n")

    def atender_paciente(self):
        if not self.cola:
            print("No hay pacientes en espera.\n")
            return None
        paciente = self.cola.popleft()
        print(f"Atendiendo a {paciente.nombre}...\n")
        return paciente

    def mostrar_pacientes(self):
        if not self.cola:
            print("No hay pacientes en la cola.\n")
        else:
            print("=== Pacientes en espera ===")
            for i, p in enumerate(self.cola, start=1):
                print(f"{i}. {p}")
            print("===========================\n")
