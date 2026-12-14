import pygame

pygame.init()

FPS = 60

# 1. Fenster
resolution = BREITE, HOHE = (1024, 768)
screen = pygame.display.set_mode(resolution)
clock = pygame.time.Clock()

# Spieler anlegen
w, h = 100, 100
x, y = (BREITE-w)/2, (HOHE-h)/2
player = pygame.Rect(x, y, w, h)

# 2. Game loop
running = True
while running == True:

    # 3. Event Handler
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            running = False

    # Rendering
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 150, 0), player)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
