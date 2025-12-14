import pygame
from Menu import Menu
from Controls import Controls
from Estate import State
from Constants import background_image_loader, menu_buttons, get_fonts
from Snake import Snake
from Food import Food
from Settings import *
class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Menu + Game")
        self.selected_index = 0
        self.state = State.MENU

        # fundo
        self.background_image = background_image_loader(SCREEN_WIDTH, SCREEN_HEIGHT)

        # snake game
        self.snake = None
        self.food = None
        self.game_over = False

    def render_current_state(self):
        if self.state == State.MENU:
            text_surfaces, text_rects = Menu.renderButton(self.selected_index)
        elif self.state == State.CONTROL:
            text_surfaces, text_rects = Controls.renderControls()
        elif self.state == State.PLAYING:
            # render do jogo
            self.screen.blit(self.background_image, (0, 0))

            # comida
            self.food.draw(self.screen)

            # cobra
            for i, pos in enumerate(self.snake.body):
                rect = pygame.Rect(pos[0] * CELL_SIZE, pos[1] * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(self.screen, HEAD if i == 0 else SNAKE, rect)

            # HUD
            font, _ = get_fonts(SCREEN_WIDTH, SCREEN_HEIGHT)

            score = len(self.snake.body) - 1
            msg = "Game Over! Enter para reiniciar" if self.game_over else f"Score: {score}"
            hud = font.render(msg, True, TEXT)
            self.screen.blit(hud, (10, 10))

            # nada a blitar via lista
            text_surfaces, text_rects = [], []
        else:
            text_surfaces, text_rects = [], []

        for surf, rect in zip(text_surfaces, text_rects):
            self.screen.blit(surf, rect)

    def start_game(self):
        self.snake = Snake()
        self.food = Food(self.snake.body)
        self.game_over = False
        self.state = State.PLAYING

    def run(self):
        running = True
        clock = pygame.time.Clock()
        while running:
            clock.tick(FPS)

            # fundo para telas de menu
            if self.state != State.PLAYING:
                self.screen.blit(self.background_image, (0, 0))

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
                            if escolha == State.QUIT:
                                running = False
                            elif escolha == State.CONTROL:
                                self.state = State.CONTROL
                            elif escolha == State.START:
                                self.start_game()

                    elif self.state == State.CONTROL:
                        if event.key == pygame.K_ESCAPE:  # volta para o menu
                            self.state = State.MENU

                    elif self.state == State.PLAYING:
                        if not self.game_over:
                            if event.key == pygame.K_UP:
                                self.snake.set_direction(0, -1)
                            elif event.key == pygame.K_DOWN:
                                self.snake.set_direction(0, 1)
                            elif event.key == pygame.K_LEFT:
                                self.snake.set_direction(-1, 0)
                            elif event.key == pygame.K_RIGHT:
                                self.snake.set_direction(1, 0)
                        else:
                            if event.key == pygame.K_RETURN:
                                self.start_game()
                            elif event.key == pygame.K_ESCAPE:
                                self.state = State.MENU

            # Atualização do Snake
            if self.state == State.PLAYING and not self.game_over:
                self.snake.update()

                if self.snake.head() == self.food.pos:
                    self.snake.feed()
                    self.food.respawn(self.snake.body)

                # colisões
                if self.snake.collides():
                    self.game_over = True

        pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.run()
