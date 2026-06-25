from src.game.level import Level
from src.game.rules import apply_move, is_won
from src.game.state import GameState


def make_level(*, walls=None, targets=None, player_start=(1, 1), box_start_positions=None):
    return Level(
        width=5,
        height=5,
        walls=set(walls or []),
        targets=set(targets or []),
        player_start=player_start,
        box_start_positions=list(box_start_positions or []),
    )


def test_pushes_box_into_empty_space():
    level = make_level(player_start=(1, 1), box_start_positions=[(2, 1)])
    state = GameState(level=level, player_position=(1, 1), box_positions=[(2, 1)], won=False)

    new_state = apply_move(state, (1, 0))

    assert new_state.player_position == (2, 1)
    assert new_state.box_positions == [(3, 1)]


def test_pulls_box_when_player_moves_away_from_it():
    level = make_level(player_start=(2, 1), box_start_positions=[(3, 1)])
    state = GameState(level=level, player_position=(2, 1), box_positions=[(3, 1)], won=False)

    new_state = apply_move(state, (-1, 0))

    assert new_state.player_position == (1, 1)
    assert new_state.box_positions == [(2, 1)]


def test_blocked_push_does_not_change_state():
    level = make_level(player_start=(1, 1), box_start_positions=[(2, 1)], walls=[(3, 1)])
    state = GameState(level=level, player_position=(1, 1), box_positions=[(2, 1)], won=False)

    new_state = apply_move(state, (1, 0))

    assert new_state.player_position == (1, 1)
    assert new_state.box_positions == [(2, 1)]


def test_blocked_pull_does_not_change_state():
    level = make_level(player_start=(2, 1), box_start_positions=[(3, 1)], walls=[(1, 1)])
    state = GameState(level=level, player_position=(2, 1), box_positions=[(3, 1)], won=False)

    new_state = apply_move(state, (-1, 0))

    assert new_state.player_position == (2, 1)
    assert new_state.box_positions == [(3, 1)]


def test_win_detected_when_all_boxes_are_on_targets():
    level = make_level(player_start=(1, 1), box_start_positions=[(2, 1)], targets=[(2, 1)])
    state = GameState(level=level, player_position=(1, 1), box_positions=[(2, 1)], won=False)

    assert is_won(state) is True
