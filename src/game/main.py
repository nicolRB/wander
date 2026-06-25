import pygame

from .level import Level
from .renderer import Renderer
from .rules import apply_move
from .state import GameState


def create_default_level() -> Level:
    return Level(
        width=6,
        height=6,
        walls={(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (0, 1), (5, 1), (0, 2), (5, 2), (0, 3), (5, 3), (0, 4), (5, 4), (0, 5), (1, 5), (2, 5), (3, 5), (4, 5), (5, 5)},
        targets={(4, 4)},
        player_start=(1, 1),
        box_start_positions=[(2, 2)],
    )


def main() -> None:
    pygame.init()
    level = create_default_level()
    state = GameState(level=level, player_position=level.player_start, box_positions=list(level.box_start_positions), won=False)
    renderer = Renderer(level)
    screen = pygame.display.set_mode((renderer.width, renderer.height))
    pygame.display.set_caption("Box Puzzle Game")
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                direction = None
                if event.key == pygame.K_UP:
                    direction = (0, -1)
                elif event.key == pygame.K_DOWN:
                    direction = (0, 1)
                elif event.key == pygame.K_LEFT:
                    direction = (-1, 0)
                elif event.key == pygame.K_RIGHT:
                    direction = (1, 0)
                if direction is not None:
                    state = apply_move(state, direction)

        renderer.draw(screen, state)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
