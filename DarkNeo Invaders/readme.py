"""
Estructura del proyecto

mi_juego/
├── main.py                  # arranque del juego
├── config.py                # constantes (pantalla, FPS, colores, etc.)
├── clases/
│   ├── jugador.py           # clase Jugador
│   ├── enemigo.py           # clase Enemigo
│   ├── bala.py              # clase Bala
│   └── ...                  # otros objetos si se agregan
├── recursos/
│   ├── Imgagenes/           # imágenes (jugador, enemigos, fondo)
│   └── Sonidos/             # sonidos (disparos, explosiones, música)
├── utilidades/
│   └── funciones.py         # funciones auxiliares 
└── README.txt               # instrucciones o notas

Fases del desarrollo

1- Configuración base
    * Ventana, título, FPS, colores.
2- Clase Jugador
    * Movimiento, imagen, disparar.
3- Clase Bala
    * Movimiento y colisiones.
4- Clase bala enemiga
    * Movimiento y colisiones.
5- Clase Enemigo
    * Movimiento y aparición.
6- Clase Nivel
    * Fondo, enemigos, puntuación.
7- Colisiones y puntuación
8- Sonido e imágenes
9- Constructor y destructor
    * Mostrar su uso real en clases.
10- Game Over, reinicio, menú (si da el tiempo)

Recursos
🔍 Sprites: spritedatabase.net o spriters-resource.com (jugador, enemigos, fondo, etc.)
🎵 Sonidos: freesound.org.
📘 Documentación: pygame.org y pygame-zero.

Modo de juego
El jugador controla una nave que debe disparar a enemigos que aparecen en la pantalla. Cada enemigo destruido otorga puntos, 
y el objetivo es alcanzar la mayor puntuación posible antes de que el jugador pierda todas sus vidas. Durante el juego, el jugador 
puede pausar la partida y reiniciar o salir al finalizar.  El juego incluye niveles con diferentes enemigos y dificultades, y al 
finalizar cada nivel se muestra un resumen de puntos y precisión.

Para desplazamiento horizontal se usan las teclas "Flecha izquierda" y "Flecha derecha". Para disparar se usa la tecla "Espacio", 
para poner pausa durante la partida se usa la tecla "P", y para reiniciar el juego se usa la tecla "R".

Fuentes de consulta
* Pygame: https://www.pygame.org/docs/
* Pygame Zero: https://pygame-zero.readthedocs.io/en/stable/
* google: "pygame tutorial" o "pygame examples"
* chatGPT: para resolver dudas específicas o problemas de código.
* youtybe: buscar tipos de juegos.
* Material de la cursada: https://ultra.uaionline.edu.ar/ultra/courses/_138369_1/outline
"""