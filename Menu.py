import pygame
from Constants import font_color_selected, font_color_blue, menu_buttons, get_fonts
from Settings import SCREEN_WIDTH, SCREEN_HEIGHT

class Menu:
    @staticmethod
    def renderButton(selected_index):
        font, _ = get_fonts(SCREEN_WIDTH, SCREEN_HEIGHT)

        text_surfaces = []
        text_rects = []

        # posições RESPONSIVAS
        start_y = int(SCREEN_HEIGHT * 0.4)
        step = int(SCREEN_HEIGHT * 0.08)

        for i, button in enumerate(menu_buttons):
            color = font_color_selected if i == selected_index else font_color_blue
            text = button.value

            surf = font.render(text, True, color)
            rect = surf.get_rect(center=(SCREEN_WIDTH // 2, start_y + i * step))

            text_surfaces.append(surf)
            text_rects.append(rect)

        return text_surfaces, text_rects
