import pygame
import PRINCIPAL

# COLORES
COLORES = {
    "BLANCO": (255, 255, 255),
    "NEGRO": (0, 0, 0),
    "ROJO": (255, 0, 0),
    "VERDE": (0, 255, 0),
    "AZUL": (0, 0, 255),
    "AMARILLO": (255, 255, 0),
    "CIAN": (0, 255, 255),
    "MAGENTA": (255, 0, 255),
    "GRIS": (200, 200, 200),
    "GRIS_OSCURO": (50, 50, 50),
    "NARANJA": (255, 165, 0),
    "MARRON": (139, 69, 19),
    "ROSA": (255, 192, 203),
    "VIOLETA": (128, 0, 128),

    "VIOLETA_OSCURO": (44, 16, 60),

    "VERDE_LIMA": (50, 205, 50),
    "AZUL_CIELO": (135, 206, 235),
    "ORO": (255, 215, 0),
    "PLATEADO": (192, 192, 192),
    "MENTA": (170, 220, 200),
    "DURAZNO": (255, 204, 188),
    "LILA":  (215, 190, 255),
    "AMARILLO_SUAVE": (255, 245, 157),
    "AZUL_CIELO": (180, 230, 255),
    "ROSA_CLARO": (255, 182, 193)
}

# COLORES PASTELES
MENTA = (170, 220, 200)
DURAZNO = (255, 204, 188)
LILA = (215, 190, 255)
AMARILLO_SUAVE = (255, 245, 157)
AZUL_CIELO = (180, 230, 255)
ROSA_CLARO = (255, 182, 193)
# FONDO
fondo_completo = pygame.image.load("assets//images//background//fondo_completo.png")

# AJUSTE DE PIXELES...
fondo_completo = pygame.transform.scale(fondo_completo, (PRINCIPAL.ANCHO_VENTANA, PRINCIPAL.ALTO_VENTANA))
