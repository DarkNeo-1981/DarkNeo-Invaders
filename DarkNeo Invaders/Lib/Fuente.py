import pygame

fuente_titulo = None
fuente_opciones = None

def cargar_fuentes():
    global fuente_titulo, fuente_opciones
    if not pygame.font.get_init():
        pygame.font.init()
    fuente_titulo = pygame.font.SysFont("Arial", 60)
    fuente_opciones = pygame.font.SysFont("Arial", 36)