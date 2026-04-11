DEFAULT_BOARD_SIZE = 8

class Board:
    def __init__(self, board_size = DEFAULT_BOARD_SIZE):
        self._board = self._init_empty_board(board_size)
    
    @staticmethod
    def _init_empty_board(board_size):
        board = []
        for i in range(board_size):
            row = []
            for j in range(board_size):
                row.append(None)
            board.append(row)
        return board

    def place_piece_by_indexes(self, piece, row, column):
        self._board[row][column] = piece

    def remove_piece_by_index(self, row, column):
        self._board[row][column] = None

    def move_piece_by_indexes(self, from_row, from_column, to_row, to_column):
        if self._board[from_row][from_column] is None:
            raise ValueError
        
        self._board[to_row][to_column] = self._board[from_row][from_column]
        self._board[from_row][from_column] = None
