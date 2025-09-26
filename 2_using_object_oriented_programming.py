import pygame
from pygame.locals import *

class Snake:
    def __init__(self, surface):
        self.parent_screen = surface
        self.block = pygame.image.load("resources/block.jpg").convert()
        self.x = 100
        self.y = 100
        self.speed = 5

    def move(self, direction):
        if direction == 'left':
            self.x -= self.speed
        elif direction == 'right':
            self.x += self.speed
        elif direction == 'up':
            self.y -= self.speed
        elif direction == 'down':
            self.y += self.speed

        # Keep block inside window
        self.x = max(0, min(500 - self.block.get_width(), self.x))
        self.y = max(0, min(500 - self.block.get_height(), self.y))

    def draw(self):
        self.parent_screen.blit(self.block, (self.x, self.y))


class Game:
    def __init__(self):
        pygame.init()
        self.surface = pygame.display.set_mode((500, 500))
        pygame.display.set_caption("OOP Moving Block")
        self.snake = Snake(self.surface)
        self.clock = pygame.time.Clock()
        self.running = True

    def run(self):
        while self.running:
            # Event handling
            for event in pygame.event.get():
                if event.type == QUIT:
                    self.running = False
                elif event.type == KEYDOWN and event.key == K_ESCAPE:
                    self.running = False

            # Continuous key press detection
            keys = pygame.key.get_pressed()
            if keys[K_LEFT]:
                self.snake.move('left')
            if keys[K_RIGHT]:
                self.snake.move('right')
            if keys[K_UP]:
                self.snake.move('up')
            if keys[K_DOWN]:
                self.snake.move('down')

            # Redraw screen
            self.surface.fill((110, 110, 5))  # Clear screen
            self.snake.draw()                 # Draw block
            pygame.display.flip()             # Update display

            self.clock.tick(60)               # Limit to 60 FPS


if __name__ == '__main__':
    game = Game()
    game.run()
    pygame.quit()
