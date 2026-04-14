from dataclasses import dataclass

@dataclass(frozen=True)
class Square:
    x: int
    y: int