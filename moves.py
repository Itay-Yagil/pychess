from square import Square
from dataclasses import dataclass

@dataclass(frozen=True)
class Move:
    source_square: Square
    dest_square: Square