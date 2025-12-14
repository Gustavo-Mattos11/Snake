import pygame
from Constants import font_color_blue, controls_text, get_fonts
from Settings import SCREEN_WIDTH, SCREEN_HEIGHT

class Controls:
    @staticmethod
    def renderControls():
        font, small_font = get_fonts(SCREEN_WIDTH, SCREEN_HEIGHT)

        text_surfaces = []
        text_rects = []

        # POSIÇÕES RESPONSIVAS
        start_y = int(SCREEN_HEIGHT * 0.25)
        step = int(SCREEN_HEIGHT * 0.07)

        for i, (key, value) in enumerate(controls_text.items()):
            text = f"{key}: {value}"
            surf = font.render(text, True, font_color_blue)
            rect = surf.get_rect(center=(SCREEN_WIDTH // 2, start_y + i * step))

            text_surfaces.append(surf)
            text_rects.append(rect)

        # TEXTO FINAL
        tip = small_font.render("ESC para voltar", True, font_color_blue)
        tip_rect = tip.get_rect(center=(SCREEN_WIDTH // 2, start_y + len(text_surfaces) * step + step))
        
        text_surfaces.append(tip)
        text_rects.append(tip_rect)

        return text_surfaces, text_rects
