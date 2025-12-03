import pygame
from Constants import font_name, font_size, font_color_blue, screen_width, controls_text

class Controls:
    @staticmethod
    def renderControls():
        font = pygame.font.SysFont(font_name, font_size)
        text_surfaces = []
        text_rects = []
        # percorre chave e valor juntos
        for i, (key, value) in enumerate(controls_text.items()):
            color = font_color_blue
            text = f"{key}: {value}"   # monta a string "UP: Move Up"
            surf = font.render(text, True, color)
            rect = surf.get_rect(center=(screen_width // 2, 100 + i * 40))
            text_surfaces.append(surf)
            text_rects.append(rect)
        return text_surfaces, text_rects
