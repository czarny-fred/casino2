import random

import pygame


def draw_dealer_cards() -> int:
    return random.choice([16, 17, 18, 19, 20, 21])


def draw_player_cards() -> int:
    return random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10])


def draw_second_cards() -> int:
    return random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10])


class Game:
    def __init__(self):
        self.state = "START"
        self.player_first_cards = draw_player_cards()
        self.player_second_cards = draw_second_cards()
        self.playerPoints = self.player_first_cards + self.player_second_cards
        self.dealerPoints = draw_dealer_cards()
        self.block_rect = pygame.Rect(250, 150, 100, 100)
        self.current_color = BLUE


    def player_hit(self):
        self.playerPoints += random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10])
        if self.playerPoints > 21:
            self.state = "loos"

    def player_stand(self):
        self.check_game_result()

    def check_game_result(self):
        if self.dealerPoints == 21 or self.dealerPoints > self.playerPoints or self.playerPoints > 21 or self.dealerPoints == self.playerPoints:
            self.state = "loos"
        elif self.playerPoints > self.dealerPoints:
            self.state = "win"

    def player_won(self):
        return self.state == "win"

    def player_lost(self):
        return self.state == "loos"

    def color_block(self):
            if self.current_color == BLUE:
                self.current_color = RED
            else:
                self.current_color = BLUE

            if self.current_color == BLUE:
                self.current_color = blue
class Player:
    player_cash = 0

    def __init__(self):
        self.player_cash = 0

    def add_player_cash(self):
        self.player_cash += 10

    def win_player_cash(self):
        self.player_cash += self.player_cash
        return self.player_cash

    def lose_player_cash(self):
        self.player_cash -= self.player_cash

player = Player()

pygame.init()

screen = pygame.display.set_mode((1000, 800))
pygame.display.set_caption("casino")

tlo = pygame.image.load("potato/resized_image_1000x800.jpg")
card_red = pygame.image.load("potato/images-2.png")
card_black = pygame.image.load("potato/images.jpg")
banknot = pygame.image.load("potato/banknot_150x100.png")

#tekst
font = pygame.font.SysFont("Arial", 50, bold=True)
big_font = pygame.font.SysFont("Arial", 100, bold=True)
big_font_2 = pygame.font.SysFont("Arial", 200, bold=True)

hit_button = pygame.Rect(20, 680, 200,100)
stand_button = pygame.Rect(680, 680, 300,100)
point_box = pygame.Rect(300, 600, 70, 60)
point_box_2 = pygame.Rect(560, 600, 70, 60)
all_point_box = pygame.Rect(290, 700, 330, 60)
light_yellow = (255, 0, 0)
blue = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
current_color = BLUE
block_rect = pygame.Rect(30, 150, 100, 100)

game = Game()

clock = pygame.time.Clock()
running = True


def print_game_result(lose):

    message = big_font_2.render(lose, True, (255, 255, 255))
    screen.blit(message, (100, 200))

    message = font.render(f"points: {game.dealerPoints}", True, (0, 0, 0))
    screen.blit(message, [360, 200])



while running:
    clock.tick(1000)

    screen.fill((0, 0, 0))
    #tlo
    screen.blit(tlo, (0, 0))
    screen.blit(card_red, (470, 540))
    screen.blit(card_black, (240, 540))
    screen.blit(banknot, (30, 10))
    #guziki
    pygame.draw.rect(screen, (255, 215, 0), hit_button, border_radius=10)
    pygame.draw.rect(screen, (255, 215, 0), stand_button, border_radius=10)
    pygame.draw.rect(screen, (200, 200, 200), all_point_box, border_radius=10)
    pygame.draw.rect(screen, game.current_color, block_rect, border_radius=20)

    text = font.render(f"all points: {game.playerPoints}", True, (0, 0, 0))
    screen.blit(text, [300, 700])

    text = big_font.render(f"HIT", True, (0, 0, 0))
    screen.blit(text, [30, 675])

    text = big_font.render(f"stand", True, (0, 0, 0))
    screen.blit(text, [700, 675])

    text = big_font.render(f"{player.player_cash}", True, (0, 0, 0))
    screen.blit(text, [180, 10])

    text = font.render(f" {game.player_first_cards}", True, (0, 0, 0))
    screen.blit(text, [290, 640])

    text = font.render(f" {game.player_second_cards}", True, (0, 0, 50))
    screen.blit(text, [530, 640])



    if game.player_lost():
        print_game_result("you lose")
        player.lose_player_cash()
    if game.player_won():
        print_game_result("you win")
        player.win_player_cash()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_h:
                game.player_hit()
                game.color_block()
            elif event.key == pygame.K_s:
                game.player_stand()
            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
            elif event.key == pygame.K_r:
                game = Game()
            elif event.key == pygame.K_1:
                player.add_player_cash()


    pygame.display.update()
pygame.quit()