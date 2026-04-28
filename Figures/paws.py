class Pawns:
    @staticmethod
    def is_valid_move(start, end, piece, target_piece):
        start_row, start_col = start
        end_row, end_col = end

        if piece[0] == "w":
            if end_col == start_col and target_piece is None:
                if end_row == start_row - 1:
                    return True
                if start_row == 6 and end_row == 4:
                    return True
            if end_row == start_row - 1 and abs(end_col - start_col) == 1:
                if target_piece is not None and target_piece[0] == "b":
                    return True
        else:
            if end_col == start_col and target_piece is None:
                if end_row == start_row + 1:
                    return True
                if start_row == 1 and end_row == 3:
                    return True
            if end_row == start_row + 1 and abs(end_col - start_col) == 1:
                if target_piece is not None and target_piece[0] == "w":
                    return True

        return False
