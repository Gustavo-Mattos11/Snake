import random
import pygame
from Settings import GRID_WIDTH, GRID_HEIGHT, CELL_SIZE
from Constants import resource_path

class Food:
    def __init__(self, snake_body):
        self.image = pygame.image.load(resource_path("Assets/Apple/apple_red_32.png")).convert_alpha()
        self.image = pygame.transform.scale(self.image, (CELL_SIZE, CELL_SIZE))
        self.pos = self._random_pos(snake_body)

    def _random_pos(self, snake_body):
        while True:
            p = (random.randrange(GRID_WIDTH), random.randrange(GRID_HEIGHT))
            if p not in snake_body:
                return p

    def respawn(self, snake_body):
        self.pos = self._random_pos(snake_body)

    def draw(self, screen):
        x = self.pos[0] * CELL_SIZE
        y = self.pos[1] * CELL_SIZE
        screen.blit(self.image, (x, y))
