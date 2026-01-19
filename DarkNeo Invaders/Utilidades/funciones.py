import pygame
import sys
import Lib.Fuente
import Lib.Color
from config import TITULO, ANCHO, ALTO

# Inicializa fuentes
pygame.font.init()


def mostrar_menu_inicio():
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption(TITULO)

    seleccionando = True
    dificultad = "Normal"

    while seleccionando:
        pantalla.fill(Lib.Color.NEGRO)

        # Título
        titulo = Lib.Fuente.fuente_titulo.render("DarkNeo Invaders", True, Lib.Color.AMARILLO)
        pantalla.blit(titulo, (ANCHO // 2 - titulo.get_width() // 2, 100))

        # Opciones de menú
        opciones = [
            "1. Iniciar Juego",
            f"2. Dificultad: {dificultad}",
            "3. Salir"
        ]

        for i, texto in enumerate(opciones):
            render = Lib.Fuente.fuente_opciones.render(texto, True, Lib.Color.BLANCO)
            pantalla.blit(render, (ANCHO // 2 - render.get_width() // 2, 220 + i * 60))

        pygame.display.flip()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_1:
                    seleccionando = False
                elif evento.key == pygame.K_2:
                    dificultad = (
                        "Normal" if dificultad == "Fácil" else
                        "Difícil" if dificultad == "Normal" else
                        "Fácil"
                    )
                elif evento.key in (pygame.K_3, pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()

    return dificultad


def mostrar_mensaje_nivel_completo(pantalla, puntos, porcentaje, numero_nivel):
    fuente = pygame.font.SysFont("Arial", 36)
    mensaje1 = fuente.render(f"¡Nivel {numero_nivel} completado!", True, Lib.Color.AMARILLO)
    mensaje2 = fuente.render(f"Puntaje: {puntos}", True, Lib.Color.BLANCO)
    mensaje3 = fuente.render(f"Aciertos: {porcentaje}%", True, Lib.Color.VERDE)

    pantalla.fill(Lib.Color.NEGRO)
    pantalla.blit(mensaje1, (ANCHO // 2 - mensaje1.get_width() // 2, 200))
    pantalla.blit(mensaje2, (ANCHO // 2 - mensaje2.get_width() // 2, 250))
    pantalla.blit(mensaje3, (ANCHO // 2 - mensaje3.get_width() // 2, 300))
    pygame.display.flip()


def calcular_porcentaje(puntos, disparos_totales):
    if disparos_totales > 0:
        return round((puntos / disparos_totales) * 100, 2)
    return 0.0


def pausa():
    fuente = pygame.font.SysFont("Arial", 36)
    mensaje = fuente.render("Juego Pausado. Presiona 'P' para continuar.", True, Lib.Color.BLANCO)
    pantalla = pygame.display.get_surface()
    pantalla.blit(mensaje, (ANCHO // 2 - mensaje.get_width() // 2, 300))
    pygame.display.flip()

    pausado = True
    while pausado:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_p:
                pausado = False


# Función que muestra pantalla de Game Over
def game_over(puntos, porcentaje, fuente_chica, fuente_grande):
    if not pygame.font.get_init():
        pygame.font.init()

    fuente = pygame.font.SysFont("Arial", 48)
    pantalla = pygame.display.get_surface()
    pantalla.fill(Lib.Color.NEGRO)

    texto_principal = fuente.render("GAME OVER", True, Lib.Color.ROJO)
    texto2 = fuente_chica.render(f"Puntos totales: {puntos}", True, Lib.Color.BLANCO)
    texto3 = fuente_chica.render(f"Precisión: {porcentaje:.2f}%", True, Lib.Color.BLANCO)
    texto_opciones = pygame.font.SysFont("Arial", 30).render(
        "Presiona R para reiniciar o ESC para salir", True, Lib.Color.BLANCO
    )

    centro_y = ALTO // 2
    pantalla.blit(texto_principal, (ANCHO // 2 - texto_principal.get_width() // 2, centro_y - 100))
    pantalla.blit(texto2, (ANCHO // 2 - texto2.get_width() // 2, centro_y - 40))
    pantalla.blit(texto3, (ANCHO // 2 - texto3.get_width() // 2, centro_y + 10))
    pantalla.blit(texto_opciones, (ANCHO // 2 - texto_opciones.get_width() // 2, centro_y + 70))
    pygame.display.flip()

    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    return "reiniciar"
                elif evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def mostrar_resumen_final(puntos, porcentaje, fuente_chica, fuente_grande):
    pantalla = pygame.display.get_surface()
    pantalla.fill(Lib.Color.NEGRO)

    texto1 = fuente_grande.render("Resumen de la Partida", True, Lib.Color.AMARILLO)
    texto2 = fuente_chica.render(f"Puntos totales: {puntos}", True, Lib.Color.BLANCO)
    texto3 = fuente_chica.render(f"Precisión: {porcentaje:.2f}%", True, Lib.Color.BLANCO)
    texto4 = fuente_chica.render(
        "¿Querés volver a jugar? Presioná R o ESC para salir.", True, (200, 200, 200)
    )

    pantalla.blit(texto1, (ANCHO // 2 - texto1.get_width() // 2, 200))
    pantalla.blit(texto2, (ANCHO // 2 - texto2.get_width() // 2, 280))
    pantalla.blit(texto3, (ANCHO // 2 - texto3.get_width() // 2, 320))
    pantalla.blit(texto4, (ANCHO // 2 - texto4.get_width() // 2, 380))
    pygame.display.flip()

    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    return "reiniciar"
                elif evento.key == pygame.K_ESCAPE:
                    return "salir"
