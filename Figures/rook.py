class Rook:
    @staticmethod
    def rook_move(start,end,piece,target_piece,board):
        start_row, start_col = start
        end_row, end_col = end
        if start_row != end_row and start_col != end_col:
            return False
        if start_row == end_row:
            start = min(start_col, end_col)
            end = max(start_col, end_col)

            for col in range(start + 1, end):
                if board[start_row][col] is not None:
                    return False

            if target_piece is None or target_piece[0] != piece[0]:
                return True
        if start_col == end_col:
            start = min(start_row, end_row)
            end = max(start_row, end_row)
            for row in range(start + 1, end):
                if board[row][end_col] is not None:
                    return False
            if target_piece is None or target_piece[0] != piece[0]:
                return True
