# Data Model: Box Puzzle Game

## Core Concepts

### Level
Represents the static layout for a single puzzle.

- width: integer
- height: integer
- walls: set of coordinate pairs
- targets: set of coordinate pairs
- player_start: coordinate pair
- box_start_positions: list of coordinate pairs

### GameState
Represents the mutable state for a running session.

- level: Level
- player_position: coordinate pair
- box_positions: list of coordinate pairs
- won: boolean

### Coordinate
A simple grid position expressed as an $(x, y)$ pair.

## Rules

- Movement is resolved on the grid using discrete tile positions.
- A push succeeds only when the destination tile is free and the tile beyond it is also free.
- A pull succeeds only when the player is adjacent to the box and the tile the player is moving from is free and the destination tile for the box is free.
- The game enters a win state when every box position is also a target position.
