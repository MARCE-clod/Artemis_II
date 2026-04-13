class Trayectoria:
    def __init__(self, origen, destino, distancia):
        self.origen = origen
        self.destino = destino
        self.distancia = distancia

    def calcular_ruta(self):
        print(f"Calculando ruta de {self.origen} a {self.destino}")

    def calcular_tiempo(self, velocidad):
        tiempo = self.distancia / velocidad
        print(f"Tiempo estimado: {tiempo} horas")
        return tiempo