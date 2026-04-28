import pygame

from Figures.king import King
from Figures.paws import Pawns
from Figures.knight import Knight
from Figures.rook import Rook
from Figures.bishop import Bishop
from Figures.queen import Queen
from settings import *
class Board:
    def draw(self,surface,selected_square):
        for row in range(ROWS):
            for col in range(COLS):
                x = col*SQUARE_SIZE
                y = row*SQUARE_SIZE
                if (row+col)%2 == 0:
                    color = WHITE
                    if selected_square == (row,col):
                        color = YELLOW
                else:
                    color = BLACK
                    if selected_square == (row,col):
                        color = YELLOW
                pygame.draw.rect(surface,color,(x,y,SQUARE_SIZE,SQUARE_SIZE))
                piece = self.board[row][col]
                if piece is not None:
                    img = pygame.transform.scale(self.images[piece], (SQUARE_SIZE, SQUARE_SIZE))
                    surface.blit(img, (x, y))


    def __init__(self):
        self.board = [[None for _ in range(COLS)] for _ in range(ROWS)]
        for col in range(COLS):
            self.board[1][col] = "bP"
            self.board[6][col] = "wP"
        self.board[0][4] = "bK"
        self.board[7][4] = "wK"
        self.board[0][3] = "bQ"
        self.board[7][3] = "wQ"
        self.board[7][1] = "wN"
        self.board[7][6] = "wN"
        self.board[0][1] = "bN"
        self.board[0][6] = "bN"
        self.board[7][2] = "wB"
        self.board[7][5] = "wB"
        self.board[0][2] = "bB"
        self.board[0][5] = "bB"
        self.board[7][0] = "wR"
        self.board[7][7] = "wR"
        self.board[0][0] = "bR"
        self.board[0][7] = "bR"
        self.font = pygame.font.SysFont("Arial", 50)
        self.images = {
            "bP": pygame.image.load("pictures_figures/blackPawn.png").convert_alpha(),
            "wP": pygame.image.load("pictures_figures/whitePawn.png").convert_alpha(),
            "bN": pygame.image.load("pictures_figures/knightBlack.png").convert_alpha(),
            "wN": pygame.image.load("pictures_figures/knightWhite.png").convert_alpha(),
            "bR": pygame.image.load("pictures_figures/rookBlack.png").convert_alpha(),
            "wR": pygame.image.load("pictures_figures/rookWhite.png").convert_alpha(),
            "bB": pygame.image.load("pictures_figures/bishoopBlack.png").convert_alpha(),
            "wB": pygame.image.load("pictures_figures/bishopWhite.png").convert_alpha(),
            "bQ": pygame.image.load("pictures_figures/queenBack.png").convert_alpha(),
            "wQ": pygame.image.load("pictures_figures/queenWhite.png").convert_alpha(),
            "bK": pygame.image.load("pictures_figures/kingBack.png").convert_alpha(),
            "wK": pygame.image.load("pictures_figures/kingWhite.png").convert_alpha(),
        }

    def move_piece(self,start,end):
        start_row,start_col = start
        end_row,end_col = end
        piece = self.board[start_row][start_col]
        self.board[end_row][end_col] = piece
        self.board[start_row][start_col] = None


    def is_valid_move(self, start, end):
        start_row, start_col = start
        end_row, end_col = end

        piece = self.board[start_row][start_col]
        target_piece = self.board[end_row][end_col]

        if piece is None:
            return False

        if piece[1] == "P":
            return Pawns.is_valid_move(start, end, piece, target_piece)

        if piece[1] == "N":

            return Knight.move_piece(start, end, piece, target_piece)
        if piece[1] == "R":

            return Rook.rook_move(start, end, piece, target_piece,board=self.board)

        if piece[1] == "B":
            return Bishop.bishop_move(start, end, piece, target_piece,board=self.board)

        if piece[1] == "Q":
            return Queen.queen_move(start, end, piece, target_piece,board=self.board)
        if piece[1] == "K":
            return King.king_move(start, end, piece, target_piece)