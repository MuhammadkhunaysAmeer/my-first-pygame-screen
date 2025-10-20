import pygame
pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("simple pygame program")
running = True
pygame.fill = (0, 128, 255)
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0,128,255))
pygame.display.flip()
