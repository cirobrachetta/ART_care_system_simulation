from models.paciente import Paciente
from models.ficha_atencion import FichaAtencion
from structures.cola_atencion import ColaAtencion
from structures.arbol_fichas import ArbolFichas


class AtencionController:
    def __init__(self):
        self.cola = ColaAtencion()
        self.arbol = ArbolFichas()

    def registrar_paciente(self, dni, nombre, empresa):
        paciente = Paciente(dni, nombre, empresa)
        self.cola.agregar_paciente(paciente)

    def atender_siguiente(self):
        paciente = self.cola.atender_paciente()
        if paciente:
            presion = input("Presión arterial: ")
            frecuencia = input("Frecuencia cardíaca: ")
            obs = input("Observaciones: ")
            ficha = FichaAtencion(paciente, presion, frecuencia, obs)
            self.arbol.insertar(ficha)

    def mostrar_fichas(self):
        self.arbol.mostrar_en_orden()

    def buscar_ficha(self, dni):
        ficha = self.arbol.buscar_por_dni(dni)
        if ficha:
            ficha.mostrar_ficha()
        else:
            print("No se encontró una ficha con ese DNI.\n")

    def eliminar_ficha(self, dni):
        self.arbol.eliminar(dni)

    def mostrar_pacientes_en_espera(self):
        self.cola.mostrar_pacientes()
