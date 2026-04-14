from dataclasses import dataclass
from pieces.pieces_types import PieceTypes, Color

@dataclass
class Piece():
    type: PieceTypes
    color: Color