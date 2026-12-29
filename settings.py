import pygame

LOGICAL_WIDTH = 550
LOGICAL_HEIGHT = 360
SCALE = 2
WINDOW_WIDTH = LOGICAL_WIDTH * SCALE
WINDOW_HEIGHT = LOGICAL_HEIGHT * SCALE
FPS = 60
TITLE = "MGUESS.exe | THE CLASSIC NUMBER CHALLENGE"

# Midnight arcade palette
BG_TOP = (10, 12, 38)
BG_BOTTOM = (45, 25, 83)
PANEL = (20, 23, 58)
PANEL_ALT = (34, 31, 78)
PLUM = (238, 231, 255)
CREAM = (250, 246, 255)
CYAN = (94, 224, 255)
PINK = (255, 105, 190)
PURPLE = (151, 105, 255)
YELLOW = (255, 220, 112)
MINT = (105, 245, 190)
MUTED = (218, 222, 246)
SHADOW = (4, 5, 22)
BORDER = (91, 84, 170)
DANGER = (255, 117, 139)
ORANGE = (255, 166, 105)
GRASS = (41, 48, 91)
DARK_GRASS = (22, 27, 61)
SKY_BLUE = (10, 12, 38)


def make_fonts():
    # Only the game logo uses a deliberately pixelated bitmap-style treatment.
    modern = "dejavusans"
    return {
        # Balanced UI sizing: readable at desktop scale without dominating
        # the panels. Pixel styling remains exclusive to the game title.
        "tiny": pygame.font.SysFont(modern, 9, bold=True),
        "small": pygame.font.SysFont(modern, 11, bold=True),
        "medium": pygame.font.SysFont(modern, 13, bold=True),
        "large": pygame.font.SysFont(modern, 21, bold=True),
        "title": pygame.font.SysFont("dejavusansmono", 19, bold=True),
    }
