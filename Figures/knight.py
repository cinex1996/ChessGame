class Knight:
    @staticmethod
    def move_piece(start,end,piece,target_piece):
        start_row, start_col = start
        end_row, end_col = end
        row_diff = abs(end_row - start_row)
        col_diff = abs(end_col - start_col)

        if (row_diff == 2 and col_diff == 1) or (row_diff == 1 and col_diff == 2):
            if target_piece is None or target_piece[0] != piece[0]:
                return True

        return False