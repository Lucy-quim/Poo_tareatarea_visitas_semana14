class VisitaServicio:
    def __init__(self):
        self.__visitantes = []  # Lista privada

    def registrar_visitante(self, visitante):
        # Evitar duplicados por cédula
        for v in self.__visitantes:
            if v.cedula == visitante.cedula:
                return False
        self.__visitantes.append(visitante)
        return True

    def obtener_visitantes(self):
        return self.__visitantes

    def eliminar_visitante(self, cedula):
        self.__visitantes = [v for v in self.__visitantes if v.cedula != cedula]