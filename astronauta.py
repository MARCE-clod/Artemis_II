class Astronauta:
    def __init__(self, nombre, edad, rol, experiencia):
        self.nombre = nombre
        self.edad = edad
        self.rol = rol
        self.experiencia = experiencia

    def ejecutar_tarea(self, tarea):
        print(f"{self.nombre} está realizando la tarea: {tarea}")