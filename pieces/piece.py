class Piece():
    def __init__(self, piece_type, piece_color):
        self._type = piece_type
        self._color = piece_color
    
    @property
    def type(self):
        return self._type
    
    @property
    def color(self):
        return self._color