class SistemaNave:
    def __init__(self, nombre, estado=False):
        self.nombre = nombre
        self.estado = estado

    def activar(self):
        self.estado = True
        print(f"Sistema {self.nombre} activado")

    def desactivar(self):
        self.estado = False
        print(f"Sistema {self.nombre} desactivado")