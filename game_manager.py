from typing import List
from game_state import GameState
from move import Move
from move_handler import MoveHanlder
from board import Board
from square import Square


class GameManager:
    def __init__(self, board: Board, move_handler: MoveHanlder, game_state: GameState) -> None:
        self._board = board
        self._move_handler = move_handler
        self._game_state = game_state

    def get_possible_moves(self) -> List[Move]:
        possible_moves = self._move_handler.get_possible_moves(self._board, self._game_state)
        return possible_moves

    def get_moves_by_position(self, square: Square) -> List[Move]:
        return self._move_handler.get_moves_by_square(self._board, self._game_state, square)

    def play_move(self, move: Move) -> None:
        try:
            self._move_handler.play_move(move, self._board)
        except:
            print("Not a legal move...")

    def get_game_by_fen(self) -> str:
        return_string = self._board.get_board_as_fen() + self._game_state.get_state_as_fen()
        return return_string