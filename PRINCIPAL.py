# -------------------- LIBRERIAS --------------------
import pygame
import random
import sys

# -------------------- MODULOS ----------------------
import constants

# -------------- INICIALIZACION DE PYGAME -----------
pygame.init()
pygame.mixer.init()

# -------------------- CONSTANTES -------------------
ANCHO_BLOQUE = 30
COLUMNAS = 10
FILAS = 25

ANCHO_VENTANA = ANCHO_BLOQUE * COLUMNAS + 150  # espacio lateral
ALTO_VENTANA = ANCHO_BLOQUE * FILAS

ventana = pygame.display.set_mode((ANCHO_VENTANA, ALTO_VENTANA))
pygame.display.set_caption("TETRIS 2.0")
reloj = pygame.time.Clock()

# -------------------- MUSICA -----------------------
pygame.mixer.music.load("assets/sounds/background/tetris_musica.mp3")
pygame.mixer.music.play(-1)

sonido_fila = pygame.mixer.Sound("assets/sounds/background/logro.wav")

# -------------------- FORMAS ------------------------
S = [['.....',
      '.....',
      '..00.',
      '.00..',
      '.....'],
     ['.....',
      '..0..',
      '..00.',
      '...0.',
      '.....']]
Z = [['.....',
      '.....',
      '.00..',
      '..00.',
      '.....'],
     ['.....',
      '..0..',
      '.00..',
      '.0...',
      '.....']]
I = [['..0..',
      '..0..',
      '..0..',
      '..0..',
      '.....'],
     ['.....',
      '0000.',
      '.....',
      '.....',
      '.....']]
O = [['.....',
      '.....',
      '.00..',
      '.00..',
      '.....']]
J = [['.....',
      '.0...',
      '.000.',
      '.....',
      '.....'],
     ['.....',
      '..00.',
      '..0..',
      '..0..',
      '.....'],
     ['.....',
      '.....',
      '.000.',
      '...0.',
      '.....'],
     ['.....',
      '..0..',
      '..0..',
      '.00..',
      '.....']]
L = [['.....',
      '...0.',
      '.000.',
      '.....',
      '.....'],
     ['.....',
      '..0..',
      '..0..',
      '..00.',
      '.....'],
     ['.....',
      '.....',
      '.000.',
      '.0...',
      '.....'],
     ['.....',
      '.00..',
      '..0..',
      '..0..',
      '.....']]
T = [['.....',
      '..0..',
      '.000.',
      '.....',
      '.....'],
     ['.....',
      '..0..',
      '..00.',
      '..0..',
      '.....'],
     ['.....',
      '.....',
      '.000.',
      '..0..',
      '.....'],
     ['.....',
      '..0..',
      '.00..',
      '..0..',
      '.....']]

FORMAS = [S, Z, I, O, J, L, T]

# -------------------- COLORES  ---------------------
COLORES_CLASICOS = [
    (0, 255, 0),     # Verde
    (255, 0, 0),     # Rojo
    (0, 255, 255),   # Cyan
    (255, 255, 0),   # Amarillo
    (255, 165, 0),   # Naranja
    (0, 0, 255),     # Azul
    (128, 0, 128)    # Púrpura
]
COLORES_PASTELES = [
    (255, 204, 188), # Durazno
    (215, 190, 255), # Lila
    (255, 245, 157), # # Amarillo suave
    (180, 230, 255), # Azul cielo
    (255, 182, 193), # Rosa claro
    (170, 220, 200), # Menta
    (192, 192, 192)  # Plateado
]
COLORES_ALTERNATIVOS = [
    (192, 192, 192),  # Plata
    (47, 79, 79),     # Gris pizarra
    (54, 57, 63),     # Gris muy oscuro
    (169, 169, 169),  # Gris oscuro
    (230, 230, 250),  # Lavanda metálico
    (25, 25, 112),    # Azul noche
    (255, 250, 250)   # Blanco perla
]
COLORES_OCEANO = [
    (0, 191, 255),    # Azul cielo
    (0, 255, 255),    # Cyan
    (72, 209, 204),   # Turquesa
    (0, 128, 128),    # Verde mar
    (32, 178, 170),   # Verde azulado
    (176, 224, 230),  # Azul agua clara
    (95, 158, 160)    # Azul cadete
]
COLORES_ACTUALES_GLOBAL = COLORES_PASTELES
# -------------------- CLASE PIEZA --------------------
class Piece:
    def __init__(self, x, y, shape, paleta_colores):
        self.x = x
        self.y = y
        self.shape = shape
        self.color = paleta_colores[FORMAS.index(shape)]
        self.rotation = 0

# -------------------- CLASE PARTICULA ----------------
class Particula:
    def __init__(self, x, y, color=(255, 250, 250)):
        self.x = x + ANCHO_BLOQUE // 2  # centro del bloque
        self.y = y + ANCHO_BLOQUE // 2
        self.color = color
        self.radio = random.randint(2, 4)
        self.vel_x = random.uniform(-2, 2)
        self.vel_y = random.uniform(-5, -1)
        self.gravedad = 0.3
        self.alpha = 255  # transparencia
    def actualizar(self):
        self.vel_y += self.gravedad
        self.x += self.vel_x
        self.y += self.vel_y
        self.alpha -= 5
        if self.alpha < 0:
            self.alpha = 0
    def dibujar(self, surface):
        if self.alpha > 0:
            superficie = pygame.Surface((self.radio*2, self.radio*2), pygame.SRCALPHA)
            pygame.draw.circle(superficie, (*self.color, self.alpha), (self.radio, self.radio), self.radio)
            surface.blit(superficie, (self.x - self.radio, self.y - self.radio))

# -------------------- FUNCIONES --------------------
def mostrar_menu():
    opciones = ["Clásico", "Maratón", "Ultra", "Caos"]
    seleccionado = 0

    fuente = pygame.font.Font("letra.ttf", 15)

    esperando = True
    while esperando:
        #ventana.fill(constants.COLORES["NEGRO"])
        ventana.blit(constants.fondo_completo, (ANCHO_VENTANA // 2 - constants.fondo_completo.get_width() // 2, 0))

        titulo = fuente.render("SELECCIONA MODO DE JUEGO", True, constants.COLORES["AMARILLO"])
        ventana.blit(titulo, (ANCHO_VENTANA // 2 - titulo.get_width() // 2, 80))

        for i, opcion in enumerate(opciones):
            color = constants.COLORES["BLANCO"]
            if i == seleccionado:
                color = constants.COLORES["ROJO"]  # color distinto para el que está marcado
            texto = fuente.render(opcion, True, color)
            ventana.blit(texto, (ANCHO_VENTANA // 2 - texto.get_width() // 2, 150 + i * 40))

        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    seleccionado = (seleccionado - 1) % len(opciones)
                elif evento.key == pygame.K_DOWN:
                    seleccionado = (seleccionado + 1) % len(opciones)
                elif evento.key == pygame.K_RETURN:
                    return opciones[seleccionado]
def crear_grid(posiciones_ocupadas={}):
    grid = [[constants.COLORES["NEGRO"] for _ in range(COLUMNAS)] for _ in range(FILAS)]
    for y in range(FILAS):
        for x in range(COLUMNAS):
            # Si no hay bloques en la cuadrilla, los colorea con su color correspondiente
            if (x, y) in posiciones_ocupadas:
                grid[y][x] = posiciones_ocupadas[(x, y)]
    return grid
def convertir_formato(pieza):
    posiciones = []
    forma = pieza.shape[pieza.rotation % len(pieza.shape)]
    for i, fila in enumerate(forma):
        for j, columna in enumerate(fila):
            if columna == '0':
                posiciones.append((pieza.x + j, pieza.y + i))
    return posiciones
def dentro_limites(posiciones):
    for x, y in posiciones:
        if x < 0 or x >= COLUMNAS or y >= FILAS:
            return False
    return True
def no_colision(posiciones, grid):
    for x, y in posiciones:
        if y >= 0 and grid[y][x] != constants.COLORES["NEGRO"]:
            return False
    return True
def animar_filas(filas, grid):
    for _ in range(3):  # número de parpadeos
        for y in filas:
            for x in range(COLUMNAS):
                grid[y][x] = constants.COLORES["BLANCO"]  # cambia a blanco
        dibujar_grid(grid)
        pygame.display.update()
        pygame.time.delay(150)

        for y in filas:
            for x in range(COLUMNAS):
                grid[y][x] = constants.COLORES["NEGRO"]  # vuelve a negro
        dibujar_grid(grid)
        pygame.display.update()
        pygame.time.delay(150)
def obtener_posicion_sombra(pieza, grid, paleta_colores):
    # Copia de la pieza
    pieza_sombra = Piece(pieza.x, pieza.y, pieza.shape, paleta_colores)

    pieza_sombra.rotation = pieza.rotation

    grid_sin = [fila[:] for fila in grid]
    for x, y in convertir_formato(pieza):
        if 0 <= y < FILAS and 0 <= x < COLUMNAS:
            grid_sin[y][x] = constants.COLORES["NEGRO"]

    # Bajar la sombra hasta colisionar
    while True:
        pieza_sombra.y += 1
        pos = convertir_formato(pieza_sombra)
        if not (dentro_limites(pos) and no_colision(pos, grid_sin)):
            pieza_sombra.y -= 1
            break

    return convertir_formato(pieza_sombra)
def eliminar_filas_completas(grid, posiciones_ocupadas):
    filas_eliminadas = 0
    filas_a_eliminar = []

    for y in range(FILAS):
        if constants.COLORES["NEGRO"] not in grid[y]:
            filas_a_eliminar.append(y)

    if not filas_a_eliminar:
        return 0

    # Llamar a la animación antes de eliminar
    animar_filas(filas_a_eliminar, grid)

    # Generar partículas
    particulas = []
    for y in filas_a_eliminar:
        for x in range(COLUMNAS):
            particulas.append(Particula(x * ANCHO_BLOQUE, y * ANCHO_BLOQUE))

    # Animar partículas unos frames
    for _ in range(15):  # cantidad de frames de animación
        ventana.fill(constants.COLORES["NEGRO"])
        dibujar_grid(grid)

        for p in particulas:
            p.actualizar()
            p.dibujar(ventana)

        pygame.display.update()
        pygame.time.delay(30)

    # Ahora eliminar filas
    for y in filas_a_eliminar:
        for x in range(COLUMNAS):
            posiciones_ocupadas.pop((x, y), None)
        filas_eliminadas += 1

    # Desplazar bloques hacia abajo
    filas_a_eliminar.sort()
    for y in filas_a_eliminar:
        nuevos_ocupados = {}
        for (x, y_old), color in posiciones_ocupadas.items():
            if y_old < y:
                nuevos_ocupados[(x, y_old + 1)] = color
            else:
                nuevos_ocupados[(x, y_old)] = color
        posiciones_ocupadas.clear()
        posiciones_ocupadas.update(nuevos_ocupados)

    return filas_eliminadas
def mostrar_puntuacion(puntuacion):
    fuente = pygame.font.Font("letra.ttf", 10)
    texto = fuente.render(f"Puntos: {puntuacion}", True, constants.COLORES["AMARILLO"])
    ventana.blit(texto, (ANCHO_BLOQUE * COLUMNAS + 10, 10))
def mostrar_siguiente_pieza(pieza):
    fuente = pygame.font.Font("letra.ttf", 8)
    label = fuente.render("Siguiente:", True, constants.COLORES["BLANCO"])
    ventana.blit(label, (ANCHO_BLOQUE * COLUMNAS + 10, 60))

    forma = pieza.shape[pieza.rotation % len(pieza.shape)]
    for i, fila in enumerate(forma):
        for j, columna in enumerate(fila):
            if columna == '0':
                pygame.draw.rect(
                    ventana,
                    pieza.color,
                    (ANCHO_BLOQUE * COLUMNAS + 10 + j * ANCHO_BLOQUE,
                     90 + i * ANCHO_BLOQUE,
                     ANCHO_BLOQUE,
                     ANCHO_BLOQUE)
                )
def dibujar_grid(grid):
    for y in range(FILAS):
        for x in range(COLUMNAS):
            pygame.draw.rect(ventana, grid[y][x], (x * ANCHO_BLOQUE, y * ANCHO_BLOQUE, ANCHO_BLOQUE, ANCHO_BLOQUE))
    for i in range(FILAS):
        pygame.draw.line(ventana, constants.COLORES["BLANCO"], (0, i * ANCHO_BLOQUE), (ANCHO_BLOQUE * COLUMNAS, i * ANCHO_BLOQUE))
    for j in range(COLUMNAS):
        pygame.draw.line(ventana, constants.COLORES["BLANCO"], (j * ANCHO_BLOQUE, 0), (j * ANCHO_BLOQUE, ALTO_VENTANA))
def dibujar_pieza(pieza):
    for x, y in convertir_formato(pieza):
        if y >= 0:
            pygame.draw.rect(ventana, pieza.color, (x * ANCHO_BLOQUE, y * ANCHO_BLOQUE, ANCHO_BLOQUE, ANCHO_BLOQUE))
def dibujar_sombra(pieza, grid, paleta_colores):
    posiciones = obtener_posicion_sombra(pieza, grid, paleta_colores)

    # Surface con canal alpha (transparencia)
    sombra_surface = pygame.Surface((ANCHO_BLOQUE, ANCHO_BLOQUE), pygame.SRCALPHA)

    # Color con alpha (último número = transparencia, 0 invisible - 255 sólido)
    sombra_surface.fill((*pieza.color, 80))  # 80 = semitransparente

    for x, y in posiciones:
        if y >= 0:
            ventana.blit(sombra_surface, (x * ANCHO_BLOQUE, y * ANCHO_BLOQUE))
def dibujar_grid_con_offset(grid, ox, oy):
    for y in range(FILAS):
        for x in range(COLUMNAS):
            pygame.draw.rect(
                ventana,
                grid[y][x],
                (x * ANCHO_BLOQUE + ox, y * ANCHO_BLOQUE + oy, ANCHO_BLOQUE, ANCHO_BLOQUE)
            )
def dibujar_pieza_con_offset(pieza, ox, oy):
    for x, y in convertir_formato(pieza):
        if y >= 0:
            pygame.draw.rect(
                ventana,
                pieza.color,
                (x * ANCHO_BLOQUE + ox, y * ANCHO_BLOQUE + oy, ANCHO_BLOQUE, ANCHO_BLOQUE)
            )
def sacudir_pantalla(grid, pieza_actual, siguiente_pieza, puntuacion, intensidad=10, duracion=300):
    tiempo_inicial = pygame.time.get_ticks()
    while pygame.time.get_ticks() - tiempo_inicial < duracion:
        offset_x = random.randint(-intensidad, intensidad)
        offset_y = random.randint(-intensidad, intensidad)

        ventana.fill(constants.COLORES["NEGRO"])

        dibujar_grid_con_offset(grid, offset_x, offset_y)
        dibujar_pieza_con_offset(pieza_actual, offset_x, offset_y)
        mostrar_puntuacion(puntuacion)
        mostrar_siguiente_pieza(siguiente_pieza)

        pygame.display.update()
        pygame.time.delay(30)  # controla la velocidad del “temblor”
def mostrar_cartel(texto, grid, pieza_actual):
    fuente = pygame.font.Font("letra.ttf", 24)
    mensaje = fuente.render(texto, True, (255, 215, 0))  # color dorado

    tiempo_inicial = pygame.time.get_ticks()
    duracion = 500  # dura medio segundo
    while pygame.time.get_ticks() - tiempo_inicial < duracion:
        # dibujamos todo el juego de fondo
        ventana.fill(constants.COLORES["NEGRO"])
        dibujar_grid(grid)
        dibujar_sombra(pieza_actual, grid, COLORES_ACTUALES_GLOBAL)
        dibujar_pieza(pieza_actual)

        # Rectángulo semitransparente como fondo del cartel
        ancho_cartel = 200
        alto_cartel = 80
        s = pygame.Surface((ancho_cartel, alto_cartel), pygame.SRCALPHA)
        s.fill((255, 0, 0, 180))  # rojo semitransparente
        ventana.blit(s, (ANCHO_VENTANA//2 - ancho_cartel//2, ALTO_VENTANA//2 - alto_cartel//2))

        # Texto centrado dentro del rectángulo
        ventana.blit(mensaje, (ANCHO_VENTANA//2 - mensaje.get_width()//2, ALTO_VENTANA//2 - mensaje.get_height()//2))

        pygame.display.update()
        pygame.time.delay(30)
def efecto_lineas_especial(cantidad, grid, pieza_actual):
    fuente = pygame.font.Font("letra.ttf", 24)

    if cantidad == 2:
        mostrar_cartel("¡DOBLE!", grid, pieza_actual)
    elif cantidad == 3:
        mostrar_cartel("¡TRIPLE!", grid, pieza_actual)
    elif cantidad == 4:
        mostrar_cartel("¡CUADRUPLE!", grid, pieza_actual)
    elif cantidad >= 5:
        mostrar_cartel("¡EXCELENTE!", grid, pieza_actual)

def obtener_nueva_pieza():
    return Piece(3, 0, random.choice(FORMAS))
def verificar_fin_juego(posiciones_ocupadas):
    for (x, y) in posiciones_ocupadas:
        if y < 1:
            return True
    return False
def mostrar_pantalla_inicio(modo):
    #ventana.fill(constants.COLORES["NEGRO"])
    ventana.blit(constants.fondo_completo, (ANCHO_VENTANA // 2 - constants.fondo_completo.get_width() // 2, 0))

    texto = pygame.font.Font("letra.ttf", 15).render(f"{modo}", True, constants.COLORES["AMARILLO"])
    ventana.blit(texto, (ANCHO_VENTANA // 2 - texto.get_width() // 2, ALTO_VENTANA // 6))

    subtexto = pygame.font.Font("letra.ttf", 12).render("Pulsa cualquier tecla para comenzar", True, constants.COLORES["BLANCO"])
    ventana.blit(subtexto, (ANCHO_VENTANA // 2 - subtexto.get_width() // 2, ALTO_VENTANA // 4))

    instruccion = pygame.font.Font("letra.ttf", 12).render("Usa las flechas para moverte :)", True, constants.COLORES["BLANCO"])
    ventana.blit(instruccion, (ANCHO_VENTANA // 2 - subtexto.get_width() // 2, ALTO_VENTANA // 3))

    pygame.display.update()

    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif evento.type == pygame.KEYDOWN:
                esperando = False
def mostrar_game_over():

    #ventana.fill(constants.COLORES["NEGRO"])
    ventana.blit(constants.fondo_completo, (ANCHO_VENTANA // 2 - constants.fondo_completo.get_width() // 2, 0))

    texto = pygame.font.Font("letra.ttf", 15).render(f"GAME OVER", True,
                                                     constants.COLORES["ROJO"])
    ventana.blit(texto, (ANCHO_VENTANA // 2 - texto.get_width() // 2, ALTO_VENTANA // 6))

    subtexto = pygame.font.Font("letra.ttf", 10).render("Pulsa R para reiniciar o ESC para salir", True, constants.COLORES["BLANCO"])
    ventana.blit(subtexto, (ANCHO_VENTANA // 2 - subtexto.get_width() // 2, ALTO_VENTANA // 4))

    pygame.display.update()

    esperando = True
    while esperando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    esperando = False
                elif evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()
def menu_colores(colores_actuales):
    paletas = {
        "Clásicos": COLORES_CLASICOS,
        "Pasteles": COLORES_PASTELES,
        "Alternativos": COLORES_ALTERNATIVOS,
        "Océano": COLORES_OCEANO
    }
    opciones = list(paletas.keys())
    seleccionado = 0
    fuente = pygame.font.Font("letra.ttf", 15)

    while True:
        #ventana.fill(constants.COLORES["NEGRO"])
        ventana.blit(constants.fondo_completo, (ANCHO_VENTANA // 2 - constants.fondo_completo.get_width() // 2, 0))

        titulo = fuente.render("CONFIGURACIÓN DE COLORES", True, constants.COLORES["AMARILLO"])
        ventana.blit(titulo, (ANCHO_VENTANA // 2 - titulo.get_width() // 2, 60))

        for i, opcion in enumerate(opciones):
            color = constants.COLORES["BLANCO"] if i != seleccionado else constants.COLORES["ROJO"]
            texto = fuente.render(opcion, True, color)
            ventana.blit(texto, (ANCHO_VENTANA // 2 - texto.get_width() // 2, 150 + i * 40))

        pygame.display.update()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    seleccionado = (seleccionado - 1) % len(opciones)
                elif evento.key == pygame.K_DOWN:
                    seleccionado = (seleccionado + 1) % len(opciones)
                elif evento.key == pygame.K_RETURN:
                    return paletas[opciones[seleccionado]]
def dibujar_barra_volumen(ventana, volumen, x, y, ancho=200, alto=15):
    # Fondo gris
    pygame.draw.rect(ventana, (100, 100, 100), (x, y, ancho, alto))
    # Nivel actual (verde)
    pygame.draw.rect(ventana, (0, 200, 0), (x, y, int(ancho * volumen), alto))
    # Borde blanco
    pygame.draw.rect(ventana, (255, 255, 255), (x, y, ancho, alto), 2)
def menu_pausa(ventana, colores_actuales, volumen_actual):
    clock = pygame.time.Clock()
    opcion = 0
    opciones = ["Volver al juego", "Configuración de colores", "Volumen", "Salir"]
    ejecutando = True

    while ejecutando:
        #ventana.fill(constants.COLORES["NEGRO"])
        ventana.blit(constants.fondo_completo, (ANCHO_VENTANA // 2 - constants.fondo_completo.get_width() // 2, 0))
        # Dibujar título
        fuente_titulo = pygame.font.Font("letra.ttf", 30)
        titulo = fuente_titulo.render("PAUSA", True, constants.COLORES["AMARILLO"])
        ventana.blit(titulo, (ANCHO_VENTANA // 2 - titulo.get_width() // 2, 100))

        # Dibujar opciones
        fuente_opciones = pygame.font.Font("letra.ttf", 15)
        for i, texto in enumerate(opciones):
            color = (255, 0, 0) if i == opcion else (255, 255, 255)
            label = fuente_opciones.render(texto, True, color)
            ventana.blit(label, (ANCHO_VENTANA // 2 - label.get_width() // 2, 250 + i * 60))

        # Si estamos en la opción "Volumen", mostrar la barra justo debajo
        if opcion == 2:
            dibujar_barra_volumen(
                ventana,
                volumen_actual,
                ANCHO_VENTANA // 2 - 100,
                250 + 2 * 60 + 40  # debajo de la palabra "Volumen"
            )

        pygame.display.update()

        # Manejo de eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    opcion = (opcion - 1) % len(opciones)
                elif evento.key == pygame.K_DOWN:
                    opcion = (opcion + 1) % len(opciones)
                elif evento.key == pygame.K_RETURN:
                    if opcion == 0:  # Volver al juego
                        return colores_actuales, volumen_actual

                    elif opcion == 1:  # Configuración de colores
                        colores_actuales = menu_colores(ventana)

                    elif opcion == 3:  # Salir del juego
                        pygame.quit()
                        sys.exit()


                # Ajustar volumen con flechas izquierda/derecha
                elif evento.key == pygame.K_LEFT and opcion == 2:
                    volumen_actual = max(0.0, volumen_actual - 0.1)
                    pygame.mixer.music.set_volume(volumen_actual)
                elif evento.key == pygame.K_RIGHT and opcion == 2:
                    volumen_actual = min(1.0, volumen_actual + 0.1)
                    pygame.mixer.music.set_volume(volumen_actual)

        clock.tick(30)
# -------------------- LOGICA PRINCIPAL --------------------
def main(modo):
    pygame.mixer.music.unpause()
    posiciones_ocupadas = {}
    grid = crear_grid(posiciones_ocupadas)
    volumen_actual = 0.5

    # Musica inicial
    pygame.mixer.music.set_volume(volumen_actual)

    # 👉 Paleta inicial (puedes poner la que quieras de inicio)
    colores_actuales = COLORES_PASTELES

    # 👉 Las piezas usan siempre la paleta activa
    pieza_actual = Piece(3, 0, random.choice(FORMAS), colores_actuales)
    siguiente_pieza = Piece(3, 0, random.choice(FORMAS), colores_actuales)
    cambio = False
    puntuacion = 0
    caida_tiempo = 0
    velocidad = 0.5

    # ------------------- VELOCIDAD -------------------
    if modo == "Clásico":
        velocidad = 0.7
    elif modo == "Maratón":
        velocidad = 0.5
    elif modo == "Caos":
        velocidad = 0.3
    elif modo == "Rotacion":
        velocidad = 0.1

    ejecutando = True
    while ejecutando:
        grid = crear_grid(posiciones_ocupadas)

        reloj.tick()
        caida_tiempo += reloj.get_rawtime()


        # ------------------- EVENTOS -------------------
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_LEFT:
                    pieza_actual.x -= 1
                    if not (dentro_limites(convertir_formato(pieza_actual)) and no_colision(
                            convertir_formato(pieza_actual), grid)):
                        pieza_actual.x += 1
                elif evento.key == pygame.K_RIGHT:
                    pieza_actual.x += 1
                    if not (dentro_limites(convertir_formato(pieza_actual)) and no_colision(
                            convertir_formato(pieza_actual), grid)):
                        pieza_actual.x -= 1
                elif evento.key == pygame.K_DOWN:
                    pieza_actual.y += 1
                    if not (dentro_limites(convertir_formato(pieza_actual)) and no_colision(
                            convertir_formato(pieza_actual), grid)):
                        pieza_actual.y -= 1
                elif evento.key == pygame.K_UP:
                    pieza_actual.rotation += 1
                    if not (dentro_limites(convertir_formato(pieza_actual)) and no_colision(
                            convertir_formato(pieza_actual), grid)):
                        pieza_actual.rotation -= 1
                elif evento.key == pygame.K_ESCAPE:
                    # 👉 Abrimos el menú de pausa
                    pygame.mixer.music.pause()
                    colores_actuales, volumen_actual = menu_pausa(ventana, colores_actuales, volumen_actual)
                    pygame.mixer.music.unpause()

                    # 👉 Actualizamos colores de las piezas según la nueva paleta
                    pieza_actual.color = colores_actuales[FORMAS.index(pieza_actual.shape)]
                    siguiente_pieza.color = colores_actuales[FORMAS.index(siguiente_pieza.shape)]

                elif evento.key == pygame.K_SPACE:
                    # Hard drop (bajar pieza instantáneamente)
                    posiciones_sombra = obtener_posicion_sombra(pieza_actual, grid, colores_actuales)
                    if posiciones_sombra:
                        max_y_sombra = max(y for _, y in posiciones_sombra)
                        max_y_pieza = max(y for _, y in convertir_formato(pieza_actual))
                        pieza_actual.y += (max_y_sombra - max_y_pieza)
                    cambio = True



        # ------------------- CAÍDA AUTOMÁTICA -------------------
        if caida_tiempo / 1000 >= velocidad:
            pieza_actual.y += 1
            if not (dentro_limites(convertir_formato(pieza_actual)) and no_colision(convertir_formato(pieza_actual), grid)):
                pieza_actual.y -= 1
                cambio = True
            caida_tiempo = 0

        forma_pos = convertir_formato(pieza_actual)
        for x, y in forma_pos:
            if y >= 0:
                grid[y][x] = pieza_actual.color

        # ------------------- CAMBIO DE PIEZA -------------------
        if cambio:
            for pos in forma_pos:
                posiciones_ocupadas[(pos[0], pos[1])] = pieza_actual.color

            pieza_actual = siguiente_pieza
            # 👉 La siguiente pieza usa la paleta actual
            siguiente_pieza = Piece(3, 0, random.choice(FORMAS), colores_actuales)
            cambio = False

            if not no_colision(convertir_formato(pieza_actual), grid):
                pygame.mixer.music.pause()
                mostrar_game_over()
                return True

            lineas = eliminar_filas_completas(grid, posiciones_ocupadas)
            if lineas > 0:
                sonido_fila.play()
                intensidad = 5 + lineas * 3
                duracion = 150 + lineas * 80
                sacudir_pantalla(grid, pieza_actual, siguiente_pieza, puntuacion, intensidad, duracion)

            # ------------------- EFECTOS -------------------
            if lineas >= 2:
                efecto_lineas_especial(lineas, grid, pieza_actual)

            # ------------------- PUNTAJE -------------------
            if lineas == 1:
                puntuacion += 100
            elif lineas == 2:
                puntuacion += 300
            elif lineas == 3:
                puntuacion += 500
            elif lineas >= 4:
                puntuacion += 1000

            if verificar_fin_juego(posiciones_ocupadas):
                pygame.mixer.music.pause()
                mostrar_game_over()
                return True

        # ------------------- DIBUJADO -------------------
        ventana.fill(constants.COLORES["VIOLETA_OSCURO"])

        dibujar_grid(grid)
        dibujar_sombra(pieza_actual, grid, colores_actuales)
        dibujar_pieza(pieza_actual)
        mostrar_puntuacion(puntuacion)
        mostrar_siguiente_pieza(siguiente_pieza)

        pygame.display.update()


# -------------------- ACTIVACION DEL JUEGO --------------------
def run_juego():
    while True:
        modo = mostrar_menu()   # 👉 ahora elegís el modo
        mostrar_pantalla_inicio(modo)
        resultado = main(modo)  # 👉 pasás el modo al juego
        if not resultado:
            break


if __name__ == "__main__":
    run_juego()

