import pygame
import sqlite3
from Menu import Menu
print(sqlite3.sqlite_version)
from Constants import screen_width, screen_height, background_image, buttons

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        self.selected_index = 0  # começa no primeiro botão

    def run(self):
        running = True
        while running:
            self.screen.blit(background_image, (0, 0))

            # Captura eventos
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        self.selected_index = (self.selected_index + 1) % len(buttons)
                    elif event.key == pygame.K_UP:
                        self.selected_index = (self.selected_index - 1) % len(buttons)
                    elif event.key == pygame.K_RETURN:
                        print(f"Você escolheu: {buttons[self.selected_index]}")
                        if buttons[self.selected_index].lower() == "sair":
                            running = False
                elif event.type == pygame.MOUSEMOTION:
                    # Verifica se o mouse está sobre algum botão
                    text_surfaces, text_rects = Menu.renderButton()
                    for i, rect in enumerate(text_rects):
                        if rect.collidepoint(event.pos):
                            self.selected_index = i

            # Renderiza os botões com destaque
            text_surfaces, text_rects = Menu.renderButton(self.selected_index)
            for surf, rect in zip(text_surfaces, text_rects):
                self.screen.blit(surf, rect)

            pygame.display.flip()

        pygame.quit()


game = Game()
game.run()
