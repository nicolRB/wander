from dataclasses import dataclass, field
from typing import List, Set, Tuple

Coordinate = Tuple[int, int]


@dataclass(frozen=True)
class Level:
    width: int
    height: int
    walls: Set[Coordinate] = field(default_factory=set)
    targets: Set[Coordinate] = field(default_factory=set)
    player_start: Coordinate = (0, 0)
    box_start_positions: List[Coordinate] = field(default_factory=list)
