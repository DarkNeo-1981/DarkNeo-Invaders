#region imports
import os, sys, time, pygame, random
from config import ANCHO, ALTO, FPS, TITULO, RUTA_SONIDO_FONDO, RUTA_SONIDO_BALA
from Core.jugador import Jugador
from Core.bala import Bala
from Core.bala_enemiga import BalaEnemiga
from Core.niveles import Nivel1, Nivel2, Nivel3, Nivel4, Nivel5
from Utilidades.funciones import mostrar_mensaje_nivel_completo as nivel_completo
from Utilidades.funciones import calcular_porcentaje, mostrar_resumen_final, game_over, pausa, mostrar_menu_inicio
import Lib.Color
import Lib.Fuente
#endregion

# === Inicializar Pygame y fuentes ===
pygame.init()
Lib.Fuente.cargar_fuentes()

# Función que ejecuta la partida del juego
def ejecutar_juego(dificultad):
    pygame.mixer.init()
    sonido_bala = pygame.mixer.Sound(RUTA_SONIDO_BALA)
    sonido_bala.set_volume(0.1)
    pygame.mixer.music.set_volume(0.1)
    pygame.mixer.music.load(RUTA_SONIDO_FONDO)
    pygame.mixer.music.play(-1)

    # === Fuentes para textos ===
    fuente_grande = pygame.font.SysFont("Arial", 48)
    fuente_chica = pygame.font.SysFont("Arial", 30)
    fuente_puntos = pygame.font.SysFont("Arial", 20)
    color_puntos = Lib.Color.BLANCO

    # === Puntos y Precisión ===
    puntos = 0
    disparos_totales = 0
    porcentaje = 0.0

    # === Pantalla y Reloj ===
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption(TITULO)
    reloj = pygame.time.Clock()

    # === Niveles ===
    niveles = [Nivel1(), Nivel2(), Nivel3(), Nivel4(), Nivel5()]
    indice_nivel = 0
    nivel_actual = niveles[indice_nivel]

    # === Sprites ===
    grupo_balas = pygame.sprite.Group()
    grupo_balas_enemigas = pygame.sprite.Group()
    jugador = Jugador(ANCHO // 2, ALTO - 30, grupo_balas)

    # === Ajuste de dificultad ===
    jugador.danio_recibido = {
        "Fácil": 5,
        "Normal": 10,
        "Difícil": 20
    }.get(dificultad, 10)

    grupo_jugador = pygame.sprite.GroupSingle(jugador)
    
    corriendo = True
    while corriendo:
        reloj.tick(FPS)

        # === Disparos enemigos ===
        for enemigo in nivel_actual.enemigos:
            if random.random() < 0.0005:
                bala = BalaEnemiga(enemigo.rect.centerx, enemigo.rect.bottom)
                grupo_balas_enemigas.add(bala)

        # === Eventos ===
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    jugador.disparar()
                    sonido_bala.play()
                    disparos_totales += 1
                if evento.key == pygame.K_p:
                    pausa()

        # === Lógica de juego ===
        teclas = pygame.key.get_pressed()
        jugador.actualizar(teclas, ANCHO)

        grupo_balas.update()
        grupo_balas_enemigas.update()
        nivel_actual.enemigos.update()

        # === Colisiones ===
        if pygame.sprite.spritecollide(jugador, grupo_balas_enemigas, True):
            jugador.recibir_danio(jugador.danio_recibido)

        colisiones = pygame.sprite.groupcollide(nivel_actual.enemigos, grupo_balas, True, True)
        puntos += len(colisiones)

        # === Dibujar ===
        pantalla.blit(nivel_actual.fondo, (0, 0))
        grupo_balas.draw(pantalla)
        grupo_balas_enemigas.draw(pantalla)
        grupo_jugador.draw(pantalla)
        nivel_actual.enemigos.draw(pantalla)

        # === Vida ===
        barra_ancho = 200
        barra_alto = 20
        barra_x = ANCHO - barra_ancho - 10
        barra_y = 10
        vida_ratio = jugador.vida_actual / jugador.vida_max
        vida_actual_ancho = int(barra_ancho * vida_ratio)
        pygame.draw.rect(pantalla, Lib.Color.ROJO, (barra_x, barra_y, barra_ancho, barra_alto))
        pygame.draw.rect(pantalla, Lib.Color.VERDE, (barra_x, barra_y, vida_actual_ancho, barra_alto))
        texto_vida = fuente_puntos.render(f"{int(vida_ratio * 100)}%", True, color_puntos)
        pantalla.blit(texto_vida, (barra_x + barra_ancho // 2 - texto_vida.get_width() // 2, barra_y))

        # === Puntaje y Nivel ===
        pantalla.blit(fuente_puntos.render(f"Puntos: {puntos}", True, color_puntos), (10, 10))
        pantalla.blit(fuente_puntos.render(f"Nivel: {nivel_actual.numero}", True, color_puntos), (10, 40))

        # === Nivel completo ===
        if len(nivel_actual.enemigos) == 0:
            porcentaje = calcular_porcentaje(puntos, disparos_totales)
            nivel_completo(pantalla, puntos, porcentaje, nivel_actual.numero)
            pygame.time.delay(3000)
            if indice_nivel + 1 < len(niveles):
                indice_nivel += 1
                nivel_actual = niveles[indice_nivel]
            else:
                mostrar_resumen_final(puntos, porcentaje, fuente_chica, fuente_grande)
                pygame.quit()
                sys.exit()

        # === Game Over ===
        if jugador.vida_actual <= 0:
            accion = game_over(puntos, porcentaje, fuente_chica, fuente_grande)
            return accion

        pygame.display.flip()

    return "salir"

# === Funcionalidad principal ===
def main():
    dificultad = mostrar_menu_inicio()
    salir = False
    while not salir:
        resultado = ejecutar_juego(dificultad)
        if resultado != "reiniciar":
            salir = True
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
