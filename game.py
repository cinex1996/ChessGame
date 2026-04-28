from board import Board
class Game:
    def __init__(self):
        self.selected_square = None
        self.current_turn = "w"
        self.board = Board()
    def draw(self,surface):
        self.board.draw(surface,self.selected_square)

    def handle_click(self,row,col):

        if self.selected_square is None:
            self.selected_square = (row,col)
        else:
            start = self.selected_square
            end = (row,col)
            if self.board.is_valid_move(start,end):
                self.board.move_piece(start,end)
            self.selected_square = None