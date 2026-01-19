
import pygame,os

class Bala(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        ruta_img = os.path.join("Sprite", "Imagenes", "bala.png")
        self.image = pygame.image.load(ruta_img).convert_alpha()
        self.image = pygame.transform.scale(self.image, (5, 15))
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.velocidad = -10  # Va hacia arriba

    def update(self):
        self.rect.y += self.velocidad
        if self.rect.bottom < 0:
            self.kill()

    def __del__(self):
        print("Bala eliminada")