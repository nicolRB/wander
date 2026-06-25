from dataclasses import dataclass
from typing import List, Tuple

from .level import Level

Coordinate = Tuple[int, int]


@dataclass
class GameState:
    level: Level
    player_position: Coordinate
    box_positions: List[Coordinate]
    won: bool = False
