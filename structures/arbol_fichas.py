class NodoFicha:
    def __init__(self, ficha):
        self.ficha = ficha
        self.izq = None
        self.der = None


class ArbolFichas:
    def __init__(self):
        self.raiz = None

    # === INSERTAR ===
    def insertar(self, ficha):
        def _insertar(nodo, ficha):
            if nodo is None:
                return NodoFicha(ficha)
            if ficha.paciente.dni < nodo.ficha.paciente.dni:
                nodo.izq = _insertar(nodo.izq, ficha)
            elif ficha.paciente.dni > nodo.ficha.paciente.dni:
                nodo.der = _insertar(nodo.der, ficha)
            return nodo

        self.raiz = _insertar(self.raiz, ficha)
        print(f"Ficha del paciente {ficha.paciente.nombre} guardada en el árbol.\n")

    # === MOSTRAR EN ORDEN ===
    def mostrar_en_orden(self):
        def _inorden(nodo):
            if nodo:
                _inorden(nodo.izq)
                nodo.ficha.mostrar_ficha()
                _inorden(nodo.der)

        print("=== Listado de Fichas Médicas ===")
        _inorden(self.raiz)
        print("=================================\n")

    # === BUSCAR POR DNI ===
    def buscar_por_dni(self, dni):
        def _buscar(nodo, dni):
            if nodo is None:
                return None
            if dni == nodo.ficha.paciente.dni:
                return nodo.ficha
            elif dni < nodo.ficha.paciente.dni:
                return _buscar(nodo.izq, dni)
            else:
                return _buscar(nodo.der, dni)
        return _buscar(self.raiz, dni)

    # === ELIMINAR FICHA POR DNI ===
    def eliminar(self, dni):
        def _min_value_node(nodo):
            actual = nodo
            while actual.izq is not None:
                actual = actual.izq
            return actual

        def _eliminar(nodo, dni):
            if nodo is None:
                return nodo

            if dni < nodo.ficha.paciente.dni:
                nodo.izq = _eliminar(nodo.izq, dni)
            elif dni > nodo.ficha.paciente.dni:
                nodo.der = _eliminar(nodo.der, dni)
            else:
                # Caso 1: sin hijos
                if nodo.izq is None and nodo.der is None:
                    return None
                # Caso 2: un solo hijo
                elif nodo.izq is None:
                    return nodo.der
                elif nodo.der is None:
                    return nodo.izq
                # Caso 3: dos hijos
                else:
                    sucesor = _min_value_node(nodo.der)
                    nodo.ficha = sucesor.ficha
                    nodo.der = _eliminar(nodo.der, sucesor.ficha.paciente.dni)
            return nodo

        self.raiz = _eliminar(self.raiz, dni)
        print(f"Ficha con DNI {dni} eliminada (si existía).\n")
