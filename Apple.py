import random
from Constants import screen_width, screen_height
class Apple:
    def __init__(self):
        pass

    def Spawn(self):
        positionX = random.randint(10, (screen_width - 10))
        positionY = random.randint(10, (screen_height - 10))

        return positionX, positionY
    
