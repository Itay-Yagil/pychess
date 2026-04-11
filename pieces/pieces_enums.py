import enum

class pieces_type(enum.Enum):
    Pawn = 0,
    Bishop = 1,
    Knight = 2,
    Rook = 3,
    Queen = 4,
    King = 5

class piece_color(enum.Enum):
    White = 0,
    Black = 1
