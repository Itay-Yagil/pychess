from typing import Optional
from pieces.pieces_types import Color
from dataclasses import dataclass

@dataclass
class GameState:
    _current_color_turn: Color = Color.WHITE
    _can_white_big_caslte: bool = True
    _can_white_small_caslte: bool = True
    _can_black_big_castle: bool = True
    _can_black_small_castle: bool = True
    _halfmove_clock: int = 0
    _fullmove_number: int = 0
    _en_passant_square: Optional[tuple] = None 

    def change_turn(self) -> None:
        if self._current_color_turn is Color.WHITE:
            self._current_color_turn = Color.BLACK
        else:
            self._current_color_turn = Color.WHITE

    def get_current_turn(self) -> Color:
        return self._current_color_turn

    def get_state_as_fen(self) -> str:
        pass