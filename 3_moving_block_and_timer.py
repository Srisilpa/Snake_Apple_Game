import pygame
from pygame.locals import *

class Snake:
    def __init__(self, surface):
        self.parent_screen = surface
        self.block = pygame.image.load("resources/block.jpg").convert()
        self.x = 100
        self.y = 100
        self.direction = 'down'
        self.speed = 10

    def set_direction(self, direction):
        self.direction = direction

    def walk(self):
        if self.direction == 'left':
            self.x -= self.speed
        elif self.direction == 'right':
            self.x += self.speed
        elif self.direction == 'up':
            self.y -= self.speed
        elif self.direction == 'down':
            self.y += self.speed

        # Keep block inside the window
        self.x = max(0, min(500 - self.block.get_width(), self.x))
        self.y = max(0, min(500 - self.block.get_height(), self.y))

    def draw(self):
        self.parent_screen.fill((110, 110, 5))
        self.parent_screen.blit(self.block, (self.x, self.y))


class Game:
    def __init__(self):
        pygame.init()
        self.surface = pygame.display.set_mode((500, 500))
        pygame.display.set_caption("Moving Block with Timer")
        self.snake = Snake(self.surface)
        self.clock = pygame.time.Clock()
        self.running = True

    def run(self):
        while self.running:
            # Event handling
            for event in pygame.event.get():
                if event.type == QUIT:
                    self.running = False
                elif event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        self.running = False
                    elif event.key == K_LEFT:
                        self.snake.set_direction('left')
                    elif event.key == K_RIGHT:
                        self.snake.set_direction('right')
                    elif event.key == K_UP:
                        self.snake.set_direction('up')
                    elif event.key == K_DOWN:
                        self.snake.set_direction('down')

            # Update block position
            self.snake.walk()

            # Redraw screen
            self.snake.draw()
            pygame.display.flip()

            # Control the speed (timer)
            self.clock.tick(5)  # Moves 5 times per second

        pygame.quit()


if __name__ == '__main__':
    game = Game()
    game.run()
