import pygame

game = pygame.init()

GREEN = (0,255,0)
BLUE = (0,0,255)
BLACK = (0,0,0)

wescreen = pygame.display.set_mode((700,600))
pygame.display.set_caption("This is peak!!")

fonted = pygame.font.SysFont("Times New Roman", 48)

isdone = False

while not isdone:
    
    wescreen.fill((255,255,255))

    pygame.draw.circle(wescreen, GREEN, (200,300), 50)

    pygame.draw.rect(wescreen, BLUE, (450, 250, 150, 100))

    text_surface = fonted.render("Mmm yes", True, BLACK)
    wescreen.blit(text_surface, (250, 100))

    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isdone = True

pygame.quit()