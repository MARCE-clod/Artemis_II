from astronauta import Astronauta
from sistema_nave import SistemaNave
from nave import NaveEspacial
from trayectoria import Trayectoria
from mision import Mision


# Crear sistemas
motor = SistemaNave("Motor")
navegacion = SistemaNave("Navegación")

# Crear nave
nave = NaveEspacial("Apollo", "Exploración", 3)
nave.agregar_sistema(motor)
nave.agregar_sistema(navegacion)

# Crear trayectoria
trayectoria = Trayectoria("Tierra", "Luna", 384400)

# Crear astronautas
astro1 = Astronauta("Juan", 35, "Comandante", 10)
astro2 = Astronauta("Ana", 30, "Ingeniera", 5)

# Crear misión
mision = Mision("Artemis II", "2026-05-01", 10, "Exploración lunar", nave, trayectoria)

# Agregar astronautas
mision.agregar_astronauta(astro1)
mision.agregar_astronauta(astro2)

# Ejecutar
mision.iniciar_mision()
astro1.ejecutar_tarea("Control de vuelo")
mision.finalizar_mision()