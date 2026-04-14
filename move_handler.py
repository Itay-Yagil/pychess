from typing import List
from board import Board
from game_state import GameState
from move import Move
from square import Square


class MoveHanlder:
    def __init__(self, board: Board, game_state: GameState) -> None:
        self._possible_moves = []
        self.update_possible_moves(board, game_state)
    
    def update_possible_moves(self, board: Board, game_state: GameState):
        pass

    def get_possible_moves(self, board: Board, game_state: GameState) -> List[Move]:
        return self._possible_moves

    def get_moves_by_square(self, board: Board, game_state: GameState, square: Square) -> List[Move]:
        pass

    def play_move