class Mision:
    def __init__(self, nombre, fecha_lanzamiento, duracion, objetivo, nave, trayectoria):
        self.nombre = nombre
        self.fecha_lanzamiento = fecha_lanzamiento
        self.duracion = duracion
        self.objetivo = objetivo
        self.nave = nave
        self.trayectoria = trayectoria
        self.astronautas = []

    def agregar_astronauta(self, astronauta):
        self.astronautas.append(astronauta)

    def iniciar_mision(self):
        print(f"Iniciando misión: {self.nombre}")
        self.nave.despegar()
        self.trayectoria.calcular_ruta()

    def finalizar_mision(self):
        print(f"Finalizando misión: {self.nombre}")
        self.nave.aterrizar()
        