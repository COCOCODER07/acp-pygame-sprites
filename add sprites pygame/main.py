import pygame
pygame.init()

screen = pygame.display.set_mode((600, 400))

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

x = 100
y = 150

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -= 5
    if keys[pygame.K_RIGHT]:
        x += 5
    if keys[pygame.K_UP]:
        y -= 5
    if keys[pygame.K_DOWN]:
        y += 5
    screen.fill(WHITE)

    pygame.draw.rect(screen, BLUE, (x, y, 50, 50))

    pygame.draw.rect(screen, RED, (400, 150, 50, 50))

    pygame.display.update()

pygame.quit()