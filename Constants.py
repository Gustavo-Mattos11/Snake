import pygame
from Estate import State

# B
background_image = pygame.image.load('./Assets/background_grass.png')


# C
controls_text = {
    "UP": "Move Up",
    "DOWN": "Move Down",
    "RIGHT": "Move Right",
    "LEFT": "Move Left"
}

# Fonte
font_color_selected = (255, 0, 0)
font_name = "Arial"
font_color_blue = (0, 0, 255)
font_size = 20

# M
menu_buttons = [State.START, State.CONTROL, State.QUIT]

# S
screen_width = 300
screen_height = 300
