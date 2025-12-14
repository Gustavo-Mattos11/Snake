from Settings import GRID_WIDTH, GRID_HEIGHT

class Snake:
    def __init__(self):
        # corpo simples: só a cabeça no centro
        self.body = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = (1, 0)  # começa indo para a direita
        self.grow = 0

    def set_direction(self, dx, dy):
        # evita reversão direta
        if (dx, dy) == (-self.direction[0], -self.direction[1]):
            return
        self.direction = (dx, dy)

    def update(self):
        head_x, head_y = self.body[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])
        self.body.insert(0, new_head)
        if self.grow > 0:
            self.grow -= 1
        else:
            self.body.pop()

    def feed(self):
        self.grow += 1

    def head(self):
        return self.body[0]

    def collides(self):
        x, y = self.head()
        return (
            x < 0 or y < 0 or
            x >= GRID_WIDTH or y >= GRID_HEIGHT or
            self.head() in self.body[1:]
        )
