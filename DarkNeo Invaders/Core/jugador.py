import pygame
import os
from Core.bala import Bala

class Jugador(pygame.sprite.Sprite):
    def __init__(self, x, y, grupo_balas):
        super().__init__()
        ruta_imagen = os.path.join("Sprite", "Imagenes", "jugador.png")
        self.image = pygame.image.load(ruta_imagen).convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 50))
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y

        # Atributos de movimiento y salud
        self.velocidad = 5
        self.vida_max = 100
        self.vida_actual = 100
        self.danio_recibido = 10  # Se puede ajustar desde el main según dificultad

        # Referencia al grupo de balas
        self.grupo_balas = grupo_balas

    def mover(self, teclas, ancho_pantalla):
        # Mueve al jugador para la izquierda o la derecha dentro de los límites de pantalla.
        if teclas[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.velocidad
        if teclas[pygame.K_RIGHT] and self.rect.right < ancho_pantalla:
            self.rect.x += self.velocidad

    def disparar(self):
        #Crea una nueva bala y la agrega al grupo correspondiente.
        nueva_bala = Bala(self.rect.centerx, self.rect.top)
        self.grupo_balas.add(nueva_bala)

    def actualizar(self, teclas, ancho_pantalla):
        #Actualiza el estado del jugador en cada frame.
        self.mover(teclas, ancho_pantalla)

    def recibir_danio(self, cantidad):
        #Reduce la vida del jugador al recibir daño.
        self.vida_actual -= cantidad
        if self.vida_actual < 0:
            self.vida_actual = 0

    def __del__(self):
        print("Jugador eliminado de memoria.")
