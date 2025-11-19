import pygame

pygame.init()

# Ustawienia okna
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Zmiana koloru po kliknięciu H")

# Kolory (R, G, B)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
current_color = BLUE

# Pozycja i rozmiar bloku
block_rect = pygame.Rect(250, 150, 100, 100)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Wykrywanie naciśnięcia klawisza
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_h:
                # Zmiana koloru bloku po kliknięciu "H"
                if current_color == BLUE:
                    current_color = RED
                else:
                    current_color = BLUE

    # Rysowanie
    screen.fill((255, 255, 255))  # tło
    pygame.draw.rect(screen, current_color, block_rect)
    pygame.display.flip()

pygame.quit()
