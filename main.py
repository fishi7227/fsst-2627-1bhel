import pygame

pygame.init()

PLAYER_GROESSEX = 50
PLAYER_GROESSEY = 50

SCREEN_WIDTH = 960
SCREEN_HEIGHT = 640
FPS = 60
PLAYER_SPEED = 100

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Cubegame")
clock = pygame.time.Clock()

player = pygame.Rect(0, 0, PLAYER_GROESSEX, PLAYER_GROESSEY)
player.center = (SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        player.x -= PLAYER_SPEED
    if keys[pygame.K_d]:
        player.x += PLAYER_SPEED
    if keys[pygame.K_w]:
        player.y -= PLAYER_SPEED
    if keys[pygame.K_s]:
        player.y += PLAYER_SPEED

    if player.x < 0:
        player.x = 0
    if player.y < 0:
        player.y = 0
    if player.x > SCREEN_WIDTH - PLAYER_GROESSEX:
        player.x = SCREEN_WIDTH - PLAYER_GROESSEX
    if player.y > SCREEN_HEIGHT - PLAYER_GROESSEY:
        player.y = SCREEN_HEIGHT - PLAYER_GROESSEY

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 20, 255), player)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
