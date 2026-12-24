import pygame

pygame.init()

screen = pygame.display.set_mode((150, 150))
pygame.display.set_caption("Hello Pygame")

orange_rect = pygame.Rect(35, 35, 80, 80)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                orange_rect.center = event.pos
    screen.fill("#02dcf0")
    pygame.draw.rect(screen, "#FF5733", orange_rect)
    pygame.display.flip()

pygame.quit()
