import pygame;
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
            pygame.display.flip()
        pygame.quit()
            

game = Game()
game.run()