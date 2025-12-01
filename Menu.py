from Constants import buttons, font_size, font_color_blue, font_name, screen_width
import pygame
pygame.init()
class Menu:
    @staticmethod
    def renderButton():
        font = pygame.font.SysFont(font_name, font_size)
        text_surfaces = []
        text_rects = []
        for i, button in enumerate(buttons):
            
            surf = font.render(button, True, font_color_blue)
            rect = surf.get_rect(center=(screen_width // 2, 100 + i * 40))
            text_surfaces.append(surf)
            text_rects.append(rect)
        return text_surfaces, text_rects
    

            
