import board


class Bishop:
    @staticmethod
    def bishop_move(start,end,piece,target_piece,board):
        start_row, start_col = start
        end_row, end_col = end
        row_diff = abs(end_row - start_row)
        col_diff = abs(end_col - start_col)
        if row_diff==col_diff:
            if end_row > start_row:
                row_step = 1
            else:
                row_step = -1
            if end_col > start_col:
                col_step = 1
            else:
                col_step = -1
            row = start_row + row_step
            col = start_col + col_step
            while row != end_row:
                if board[row][col] is not None:
                    return False
                row += row_step
                col += col_step

            if target_piece is None or target_piece[0] != piece[0]:
                return True


