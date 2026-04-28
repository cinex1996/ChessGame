import pygame
from game import Game
from settings import WIDTH, HEIGHT, SQUARE_SIZE

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
game = Game()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            col = x // SQUARE_SIZE
            row = y // SQUARE_SIZE
            game.handle_click(row, col)
            print(row, col)
    game.draw(screen)
    pygame.display.update()
