from typing import List, Optional
from square import Square
from pieces.piece import Piece
from move import Move

DEFAULT_BOARD_SIZE = 8

class Board:
    def __init__(self, board_size: int = DEFAULT_BOARD_SIZE) -> None:
        self._board = self._init_empty_board(board_size)
        self._size = board_size
    
    @property
    def size(self) -> int:
        return self._size

    @staticmethod
    def _init_empty_board(board_size: int) -> List[List[Optional[Piece]]]:
        board = []
        for i in range(board_size):
            row = []
            for j in range(board_size):
                row.append(None)
            board.append(row)
        return board

    def place_piece_by_square(self, piece: Piece, square: Square) -> None:
        self._board[square.x][square.y] = piece

    def remove_piece_by_index(self, square: Square) -> None:
        self._board[square.x][square.y] = None

    def move_piece_by_move(self, move: Move) -> None:
        move_source = move.source_square
        move_dest = move.dest_square
        if self._board[move_source.x][move_source.y] is None:
            raise ValueError
        
        self._board[move_dest.x][move_dest.y] = self._board[move_source.x][move_source.y]
        self._board[move_source.x][move_dest.y] = None
    
    def get_board_as_fen(self) -> str:
        pass