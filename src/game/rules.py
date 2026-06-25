from typing import Tuple

from .state import GameState

Coordinate = Tuple[int, int]


def _is_blocked(state: GameState, position: Coordinate) -> bool:
    if position in state.level.walls:
        return True
    return position in state.box_positions


def _can_push(state: GameState, direction: Coordinate) -> bool:
    player = state.player_position
    box_position = (player[0] + direction[0], player[1] + direction[1])
    target = (box_position[0] + direction[0], box_position[1] + direction[1])
    if box_position not in state.box_positions:
        return False
    if target in state.level.walls or target in state.box_positions:
        return False
    return True


def _can_pull(state: GameState, direction: Coordinate) -> bool:
    player = state.player_position
    box_position = (player[0] - direction[0], player[1] - direction[1])
    if box_position not in state.box_positions:
        return False
    next_player = (player[0] + direction[0], player[1] + direction[1])
    if next_player in state.level.walls or next_player in state.box_positions:
        return False
    player_tile = player
    if player_tile in state.level.walls or player_tile in state.box_positions:
        return False
    return True


def apply_move(state: GameState, direction: Coordinate) -> GameState:
    next_player = (state.player_position[0] + direction[0], state.player_position[1] + direction[1])

    if next_player in state.level.walls:
        return state

    if next_player in state.box_positions:
        if not _can_push(state, direction):
            return state
        new_boxes = []
        pushed_box = (next_player[0] + direction[0], next_player[1] + direction[1])
        for box in state.box_positions:
            if box == next_player:
                new_boxes.append(pushed_box)
            else:
                new_boxes.append(box)
        return GameState(
            level=state.level,
            player_position=next_player,
            box_positions=new_boxes,
            won=is_won(GameState(level=state.level, player_position=next_player, box_positions=new_boxes, won=False)),
        )

    if _can_pull(state, direction):
        box_position = (state.player_position[0] - direction[0], state.player_position[1] - direction[1])
        new_boxes = []
        for box in state.box_positions:
            if box == box_position:
                new_boxes.append(state.player_position)
            else:
                new_boxes.append(box)
        return GameState(
            level=state.level,
            player_position=next_player,
            box_positions=new_boxes,
            won=is_won(GameState(level=state.level, player_position=next_player, box_positions=new_boxes, won=False)),
        )

    if _is_blocked(state, next_player):
        return state

    return GameState(
        level=state.level,
        player_position=next_player,
        box_positions=list(state.box_positions),
        won=is_won(GameState(level=state.level, player_position=next_player, box_positions=list(state.box_positions), won=False)),
    )


def is_won(state: GameState) -> bool:
    return all(box in state.level.targets for box in state.box_positions)
