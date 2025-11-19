import pygame
import sys

pygame.init()

# Ekran
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

# --- Klasa gracza ---
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 50))     # tworzymy kwadrat 50x50
        self.image.fill((0, 255, 0))              # kolor zielony
        self.rect = self.image.get_rect(center=(400, 300))  # pozycja startowa

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.rect.y -= 5
        if keys[pygame.K_s]:
            self.rect.y += 5
        if keys[pygame.K_a]:
            self.rect.x -= 5
        if keys[pygame.K_d]:
            self.rect.x += 5


# --- Tworzymy grupę sprite'ów ---
player = Player()
all_sprites = pygame.sprite.Group()
all_sprites.add(player)

# --- Główna pętla gry ---
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Aktualizacja logiki
    all_sprites.update()

    # Rysowanie
    screen.fill((30, 30, 30))
    all_sprites.draw(screen)
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
sys.exit()
