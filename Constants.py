import pygame
from Estate import State
import sys
import os
font_color_selected = (255, 255, 0)   # amarelo
font_color_blue = (0, 150, 255)

def load_background(width, height):
    try:
        img = pygame.image.load(resource_path("Assets/background_grass.png"))
        return pygame.transform.scale(img, (width, height))
    except:
        surface = pygame.Surface((width, height))
        surface.fill((30, 30, 30))
        return surface



def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS   # Quando rodar como .exe
    except AttributeError:
        base_path = os.path.abspath(".")  # Quando rodar como .py normal

    return os.path.join(base_path, relative_path)

background_image_loader = load_background

# Botões de menu
menu_buttons = [State.START, State.CONTROL, State.QUIT]

# Texto dos controles
controls_text = {
    "UP": "Move Up",
    "DOWN": "Move Down",
    "RIGHT": "Move Right",
    "LEFT": "Move Left"
}
font_name = "Arial"
def get_fonts(width, height):
    base = min(width, height)
    main = max(16, base // 12)
    small = max(12, base // 22)
    return (
        pygame.font.SysFont(font_name, main),
        pygame.font.SysFont(font_name, small)
    )

