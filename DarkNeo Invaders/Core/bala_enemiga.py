
import pygame,os

class BalaEnemiga(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        ruta_img = os.path.join("Sprite", "Imagenes", "bala_enemiga.png")
        self.image = pygame.image.load(ruta_img).convert_alpha()
        self.image = pygame.transform.scale(self.image, (5, 15))
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.top = y  # Dispara hacia abajo
        self.velocidad = 7

    def update(self):
        self.rect.y += self.velocidad
        if self.rect.top > 600:  # se ajusta según la altura de la pantalla
            self.kill()
