import pygame
from Menu import Menu
from Controls import Controls
from Estate import State
from Constants import screen_width, screen_height, background_image, menu_buttons

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        self.selected_index = 0
        self.state = State.MENU

    def render_current_state(self):
        if self.state == State.MENU:
            text_surfaces, text_rects = Menu.renderButton(self.selected_index)
        elif self.state == State.CONTROL:
            text_surfaces, text_rects = Controls.renderControls()
        else:
            text_surfaces, text_rects = [], []

        for surf, rect in zip(text_surfaces, text_rects):
            self.screen.blit(surf, rect)

    def run(self):
        running = True
        clock = pygame.time.Clock()
        while running:
            clock.tick(60)
            self.screen.blit(background_image, (0, 0))

            self.render_current_state()
            pygame.display.flip()

            # Eventos
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if self.state == State.MENU:
                        if event.key == pygame.K_DOWN:
                            self.selected_index = (self.selected_index + 1) % len(menu_buttons)
                        elif event.key == pygame.K_UP:
                            self.selected_index = (self.selected_index - 1) % len(menu_buttons)
                        elif event.key == pygame.K_RETURN:
                            escolha = menu_buttons[self.selected_index]
                            print(f"Você escolheu: {escolha.value}")  # usa .value para mostrar texto
                            if escolha == State.QUIT:
                                running = False
                            elif escolha == State.CONTROL:
                                self.state = State.CONTROL

                    elif self.state == State.CONTROL:
                        if event.key == pygame.K_ESCAPE:  # volta para o menu
                            self.state = State.MENU

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()
