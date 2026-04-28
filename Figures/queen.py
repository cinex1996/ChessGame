from .bishop import Bishop
from .rook import Rook
class Queen:
    @staticmethod
    def queen_move(start,end,piece,target_piece,board):
        if Bishop.bishop_move(start,end,piece,target_piece,board):
            return True
        if Rook.rook_move(start,end,piece,target_piece,board):
            return True
        return False