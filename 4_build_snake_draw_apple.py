import pygame
from pygame.locals import *
import random

SIZE = 40
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 800

class Apple:
    def __init__(self, parent_screen):
        self.parent_screen = parent_screen
        self.image = pygame.image.load("resources/apple.jpg").convert()
        self.move()

    def draw(self):
        self.parent_screen.blit(self.image, (self.x, self.y))

    def move(self):
        self.x = random.randint(0, (SCREEN_WIDTH - SIZE)//SIZE) * SIZE
        self.y = random.randint(0, (SCREEN_HEIGHT - SIZE)//SIZE) * SIZE

class Snake:
    def __init__(self, parent_screen, length):
        self.parent_screen = parent_screen
        self.image = pygame.image.load("resources/block.jpg").convert()
        self.direction = 'down'

        self.length = length
        self.x = [SIZE]*length
        self.y = [SIZE]*length

    def set_direction(self, direction):
        self.direction = direction

    def walk(self):
        # update body
        for i in range(self.length-1,0,-1):
            self.x[i] = self.x[i-1]
            self.y[i] = self.y[i-1]

        # update head
        if self.direction == 'left':
            self.x[0] -= SIZE
        elif self.direction == 'right':
            self.x[0] += SIZE
        elif self.direction == 'up':
            self.y[0] -= SIZE
        elif self.direction == 'down':
            self.y[0] += SIZE

    def draw(self):
        for i in range(self.length):
            self.parent_screen.blit(self.image, (self.x[i], self.y[i]))

    def increase_length(self):
        self.length += 1
        self.x.append(-1)
        self.y.append(-1)

    def collide_with_self(self):
        for i in range(1, self.length):
            if self.x[0] == self.x[i] and self.y[0] == self.y[i]:
                return True
        return False

    def collide_with_wall(self):
        return not (0 <= self.x[0] < SCREEN_WIDTH and 0 <= self.y[0] < SCREEN_HEIGHT)

class Game:
    def __init__(self):
        pygame.init()
        self.surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game OOP")
        self.snake = Snake(self.surface, 5)
        self.apple = Apple(self.surface)
        self.clock = pygame.time.Clock()
        self.running = True

    def play(self):
        self.snake.walk()

        # Check collision with apple
        if self.snake.x[0] == self.apple.x and self.snake.y[0] == self.apple.y:
            self.snake.increase_length()
            self.apple.move()

        # Check collisions
        if self.snake.collide_with_self() or self.snake.collide_with_wall():
            print("Game Over!")
            self.running = False

        # Draw everything
        self.surface.fill((110, 110, 5))
        self.snake.draw()
        self.apple.draw()
        pygame.display.flip()

    def run(self):
        while self.running:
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

            self.play()
            self.clock.tick(5)  # Moves 5 steps per second

        pygame.quit()

if __name__ == '__main__':
    game = Game()
    game.run()
