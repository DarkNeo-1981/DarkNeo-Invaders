
import pygame
import os

class Enemigo(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        ruta_img = os.path.join("Sprite", "Imagenes", "enemigo.png")
        self.image = pygame.image.load(ruta_img).convert_alpha()
        self.image = pygame.transform.scale(self.image, (50, 40))  # Escalar si es necesario
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        self.velocidad_x = 2
        self.direccion = 1  # 1 = derecha, -1 = izquierda

    def update(self):
        self.rect.x += self.velocidad_x * self.direccion

        # Cambiar de dirección si choca con los bordes
        if self.rect.right >= 800:  # ANCHO
            self.direccion = -1
            self.rect.y += 20  # Baja una fila
        elif self.rect.left <= 0:
            self.direccion = 1
            self.rect.y += 20

    def __del__(self):
        print("Enemigo eliminado")
