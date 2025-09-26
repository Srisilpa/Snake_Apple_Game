import pygame
from pygame.locals import *

def draw_block():
    surface.fill((110, 110, 5))          # Clear screen
    surface.blit(block, (block_x, block_y))  # Draw block
    pygame.display.flip()                # Update display

if __name__ == '__main__':
    pygame.init()

    # Window setup
    surface = pygame.display.set_mode((500, 500))
    pygame.display.set_caption("Moving Block")

    # Load block image
    block = pygame.image.load("resources/block.jpg").convert()
    block.set_colorkey((0,0,0))  # Optional: make black transparent if needed

    # Initial block position
    block_x, block_y = 100, 100
    speed = 5  # Movement speed

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            if event.type == KEYDOWN and event.key == K_ESCAPE:
                running = False

        # Continuous key press detection
        keys = pygame.key.get_pressed()
        if keys[K_LEFT]:
            block_x -= speed
        if keys[K_RIGHT]:
            block_x += speed
        if keys[K_UP]:
            block_y -= speed
        if keys[K_DOWN]:
            block_y += speed

        # Keep block inside window
        block_x = max(0, min(500 - block.get_width(), block_x))
        block_y = max(0, min(500 - block.get_height(), block_y))

        draw_block()
        clock.tick(60)  # 60 FPS

    pygame.quit()
