import pygame
import random

pygame.init()

screen = pygame.display.set_mode((1000, 800))
pygame.display.set_caption("catch the ball")

#postacie
player_green = pygame.Rect(100, 100, 50, 50)
player_2 = pygame.Rect(900, 100, 50, 50)
ball = pygame.Rect(500, 400, 30, 30)
bg = pygame.image.load("potato/001ae3fb-2986-418e-8593-3b0ab3fcc228.png")

score_block_red = pygame.Rect(875, 10, 100, 30)
score_block = pygame.Rect(10, 10, 100, 30)

big_font = pygame.font.SysFont("Arial", 150, bold=True)
font = pygame.font.SysFont("Arial", 20)

white = pygame.Color(255, 255, 255)

green_score = 0
red_score = 0
goal = 20

run = True
clock = pygame.time.Clock()

while run:



    if player_green.x > 1000:
        player_green.x = 0
    elif player_green.x < 0:
        player_green.x = 1000

    if player_2.x > 1000:
        player_2.x = 0
    elif player_2.x < 0:
        player_2.x = 1000

    if player_green.y > 800:
        player_green.y = 0
    elif player_green.y < 0:
        player_green.y = 800

    if player_2.y > 800:
        player_2.y = 0
    elif player_2.y < 0:
        player_2.y = 800

    screen.fill((0, 0, 0))

    screen.blit(bg, (0, 0))

    pygame.draw.rect(screen, (0, 255, 0), player_green, border_radius=20)
    pygame.draw.rect(screen, (255, 0, 0), player_2, border_radius=20)
    pygame.draw.rect(screen, (0, 0, 200), ball, border_radius=50)
    pygame.draw.rect(screen, (0, 100, 0), score_block, border_radius=10)
    pygame.draw.rect(screen, (100, 0, 0), score_block_red, border_radius=10)



    key = pygame.key.get_pressed()
    if key[pygame.K_a]:
        player_green.move_ip(-1, 0)
    elif key[pygame.K_d]:
        player_green.move_ip(1, 0)
    elif key[pygame.K_w]:
        player_green.move_ip(0, -1)
    elif key[pygame.K_s]:
        player_green.move_ip(0, 1)
    elif key[pygame.K_a] and key[pygame.K_w]:
        player_green.move_ip(-1, -1)

    if key[pygame.K_LEFT]:
        player_2.move_ip(-1, 0)
    elif key[pygame.K_RIGHT]:
        player_2.move_ip(1, 0)
    elif key[pygame.K_UP]:
        player_2.move_ip(0, -1)
    elif key[pygame.K_DOWN]:
        player_2.move_ip(0, 1)

    if key[pygame.K_SPACE]:
       clock.tick(10000)
    else:
        clock.tick(500)

    text = font.render(f"score: {green_score}", True, white)
    screen.blit(text, (25, 10))
    text = font.render(f"score: {red_score}", True, white)
    screen.blit(text, (890, 10))

    if player_green.colliderect(ball):
        print("player green score")
        ball = pygame.Rect(random.randint(10, 980), random.randint(10, 780), 30, 30)
        green_score = green_score + 1

        if green_score == goal:
            message = big_font.render(f"green wins", True, white)
            screen.blit(message, (250, 10))

    elif player_2.colliderect(ball):
        print("player red score")
        ball = pygame.Rect(random.randint(10, 980), random.randint(10, 780), 30, 30)
        red_score = red_score + 1

    if red_score >= goal:
        message = big_font.render(f"red wins", True, (255, 215, 0))
        screen.blit(message, (200, 250))
    elif green_score >= goal:
        message = big_font.render(f"green wins", True, (255, 215, 0))
        screen.blit(message, (200, 250))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            print("green score", green_score)
            print("red score", red_score)
            run = False

    pygame.display.update()

pygame.quit()
