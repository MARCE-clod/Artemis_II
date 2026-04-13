class NaveEspacial:
    def __init__(self, nombre, tipo, capacidad_tripulacion):
        self.nombre = nombre
        self.tipo = tipo
        self.capacidad_tripulacion = capacidad_tripulacion
        self.sistemas = []

    def agregar_sistema(self, sistema):
        self.sistemas.append(sistema)

    def despegar(self):
        print(f"La nave {self.nombre} está despegando")

    def aterrizar(self):
        print(f"La nave {self.nombre} ha aterrizado")