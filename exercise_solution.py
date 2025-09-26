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
        self.x = random.randint(0, (SCREEN_WIDTH-SIZE)//SIZE) * SIZE
        self.y = random.randint(0, (SCREEN_HEIGHT-SIZE)//SIZE) * SIZE

class Snake:
    def __init__(self, parent_screen):
        self.parent_screen = parent_screen
        self.image = pygame.image.load("resources/block.jpg").convert()
        self.direction = 'down'
        self.length = 1
        self.initial_length = 1
        self.x = [40]
        self.y = [40]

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

class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Snake Game with Music & Background")
        pygame.mixer.init()
        self.surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

        # Load background once
        self.background = pygame.image.load("resources/background.jpg").convert()
        self.snake = Snake(self.surface)
        self.apple = Apple(self.surface)

        # Music & sounds
        pygame.mixer.music.load('resources/bg_music_1.mp3')
        pygame.mixer.music.play(-1,0)
        self.sound_ding = pygame.mixer.Sound("resources/ding.mp3")
        self.sound_crash = pygame.mixer.Sound("resources/crash.mp3")

        self.clock = pygame.time.Clock()
        self.running = True
        self.pause = False

    def reset(self):
        self.snake = Snake(self.surface)
        self.apple = Apple(self.surface)
        pygame.mixer.music.unpause()
        self.pause = False

    def is_collision(self, x1, y1, x2, y2):
        return x1 == x2 and y1 == y2

    def display_score(self):
        font = pygame.font.SysFont('arial',30)
        score = font.render(f"Score: {self.snake.length - self.snake.initial_length}", True, (255,255,255))
        self.surface.blit(score,(850,10))

    def show_game_over(self):
        self.surface.blit(self.background, (0,0))
        font = pygame.font.SysFont('arial', 40)
        line1 = font.render(f"Game Over! Score: {self.snake.length - self.snake.initial_length}", True, (255,255,255))
        self.surface.blit(line1, (200,300))
        line2 = font.render("Press Enter to play again or Escape to exit", True, (255,255,255))
        self.surface.blit(line2, (200,350))
        pygame.mixer.music.pause()
        pygame.display.flip()

    def play(self):
        self.surface.blit(self.background, (0,0))
        self.snake.walk()

        # Check apple collision (only head)
        if self.is_collision(self.snake.x[0], self.snake.y[0], self.apple.x, self.apple.y):
            self.sound_ding.play()
            self.snake.increase_length()
            self.apple.move()

        # Check self collision
        for i in range(1, self.snake.length):
            if self.is_collision(self.snake.x[0], self.snake.y[0], self.snake.x[i], self.snake.y[i]):
                self.sound_crash.play()
                self.pause = True

        # Check wall collision
        if not (0 <= self.snake.x[0] < SCREEN_WIDTH and 0 <= self.snake.y[0] < SCREEN_HEIGHT):
            self.sound_crash.play()
            self.pause = True

        self.snake.draw()
        self.apple.draw()
        self.display_score()
        pygame.display.flip()

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == QUIT:
                    self.running = False
                elif event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        self.running = False
                    elif event.key == K_RETURN and self.pause:
                        self.reset()
                    elif not self.pause:
                        if event.key == K_LEFT:
                            self.snake.set_direction('left')
                        elif event.key == K_RIGHT:
                            self.snake.set_direction('right')
                        elif event.key == K_UP:
                            self.snake.set_direction('up')
                        elif event.key == K_DOWN:
                            self.snake.set_direction('down')

            if self.pause:
                self.show_game_over()
            else:
                self.play()

            self.clock.tick(7)  # control speed (increase for harder game)

        pygame.quit()

if __name__ == '__main__':
    game = Game()
    game.run()
