from Constants import menu_buttons, font_size, font_color_blue, font_name, screen_width
import pygame

# Defina uma cor para o botão selecionado
font_color_selected = (255, 0, 0)  # Vermelho

class Menu:
    @staticmethod
    def renderButton(selected_index: int):
        font = pygame.font.SysFont(font_name, font_size)
        text_surfaces = []
        text_rects = []
        for i, button in enumerate(menu_buttons):
            # Se for o botão selecionado, usa a cor diferente
            color = font_color_selected if i == selected_index else font_color_blue
            surf = font.render(button.value, True, color)
            rect = surf.get_rect(center=(screen_width // 2, 100 + i * 40))
            text_surfaces.append(surf)
            text_rects.append(rect)
        return text_surfaces, text_rects
