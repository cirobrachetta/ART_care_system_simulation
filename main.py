from controllers.atencion_controller import AtencionController

def main():
    control = AtencionController()

    while True:
        print("=== Sistema de Atención Médica ===")
        print("1. Registrar nuevo paciente")
        print("2. Atender siguiente paciente")
        print("3. Mostrar todas las fichas")
        print("4. Buscar ficha por DNI")
        print("5. Eliminar ficha por DNI")
        print("6. Mostrar pacientes en espera")
        print("7. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            dni = input("DNI del paciente: ")
            nombre = input("Nombre: ")
            empresa = input("Empresa: ")
            control.registrar_paciente(dni, nombre, empresa)

        elif opcion == "2":
            control.atender_siguiente()

        elif opcion == "3":
            control.mostrar_fichas()

        elif opcion == "4":
            dni = input("Ingrese el DNI a buscar: ")
            control.buscar_ficha(dni)

        elif opcion == "5":
            dni = input("Ingrese el DNI de la ficha a eliminar: ")
            control.eliminar_ficha(dni)

        elif opcion == "6":
            control.mostrar_pacientes_en_espera()

        elif opcion == "7":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida. Intente nuevamente.\n")


if __name__ == "__main__":
    main()
