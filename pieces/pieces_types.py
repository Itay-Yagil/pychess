import enum

class PieceTypes(enum.Enum):
    PAWN = 0,
    BISHOP = 1,
    KNIGHT = 2,
    ROOK = 3,
    QUEEN = 4,
    KING = 5

class Color(enum.Enum):
    WHITE = 0,
    BLACK = 1