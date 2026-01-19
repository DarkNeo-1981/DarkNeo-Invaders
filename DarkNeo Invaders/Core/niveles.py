import pygame
import os
from Core.enemigo import Enemigo

class Nivel:
    def __init__(self, numero, fondo_path, filas, columnas, velocidad_enemigos):
        self.numero = numero
        self.fondo = pygame.image.load(fondo_path).convert_alpha()
        self.fondo = pygame.transform.scale(self.fondo, (800, 600))
        self.enemigos = pygame.sprite.Group()
        self.crear_enemigos(filas, columnas, velocidad_enemigos)

    def crear_enemigos(self, filas, columnas, velocidad):
        espacio_x = 80
        espacio_y = 60
        margen_x = 20
        margen_y = 50

        for fila in range(filas):
            for col in range(columnas):
                x = margen_x + col * espacio_x
                y = margen_y + fila * espacio_y
                enemigo = Enemigo(x, y)
                enemigo.velocidad_x = velocidad
                self.enemigos.add(enemigo)

# === SUBCLASES DE NIVELES ===

class Nivel1(Nivel):
    def __init__(self):
        fondo = os.path.join("Sprite", "Imagenes", "pantalla 0.png")
        super().__init__(numero=1, fondo_path=fondo, filas=3, columnas=8, velocidad_enemigos=2)

class Nivel2(Nivel):
    def __init__(self):
        fondo = os.path.join("Sprite", "Imagenes", "pantalla 1.png")
        super().__init__(numero=2, fondo_path=fondo, filas=4, columnas=10, velocidad_enemigos=3)

class Nivel3(Nivel):
    def __init__(self):
        fondo = os.path.join("Sprite", "Imagenes", "pantalla 2.png")
        super().__init__(numero=3, fondo_path=fondo, filas=4, columnas=10, velocidad_enemigos=4)

class Nivel4(Nivel):
    def __init__(self):
        fondo = os.path.join("Sprite", "Imagenes", "pantalla 3.png")
        super().__init__(numero=4, fondo_path=fondo, filas=5, columnas=10, velocidad_enemigos=4)

class Nivel5(Nivel):
    def __init__(self):
        fondo = os.path.join("Sprite", "Imagenes", "pantalla 4.png")
        super().__init__(numero=5, fondo_path=fondo, filas=5, columnas=10, velocidad_enemigos=5)
