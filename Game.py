import pygame;
import sqlite3;
from Menu import Menu
print(sqlite3.sqlite_version)
from Constants import screen_width, screen_height, background_image
class Game:
    def __init__(self,):
        pygame.init()
        self.screen = pygame.display.set_mode(( screen_width, screen_height))


    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                self.screen.blit(background_image, (0, 0))
                text_surfaces, text_rects = Menu.renderButton()
                for surf, rect in zip(text_surfaces, text_rects):
                    self.screen.blit(surf, rect)
            pygame.display.flip()
        pygame.quit()
            

game = Game()
game.run()