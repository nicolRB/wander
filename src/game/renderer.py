import pygame

from .level import Level
from .state import GameState


class Renderer:
    def __init__(self, level: Level, tile_size: int = 48):
        self.level = level
        self.tile_size = tile_size
        self.width = level.width * tile_size
        self.height = level.height * tile_size

    def draw(self, screen: pygame.Surface, state: GameState) -> None:
        screen.fill((20, 20, 20))
        for y in range(self.level.height):
            for x in range(self.level.width):
                rect = pygame.Rect(x * self.tile_size, y * self.tile_size, self.tile_size, self.tile_size)
                if (x, y) in self.level.walls:
                    pygame.draw.rect(screen, (70, 70, 70), rect)
                elif (x, y) in self.level.targets:
                    pygame.draw.rect(screen, (40, 80, 40), rect)
                else:
                    pygame.draw.rect(screen, (35, 35, 35), rect)
                pygame.draw.rect(screen, (80, 80, 80), rect, 1)

        for box in state.box_positions:
            x, y = box
            rect = pygame.Rect(x * self.tile_size, y * self.tile_size, self.tile_size, self.tile_size)
            pygame.draw.rect(screen, (180, 120, 40), rect)

        px, py = state.player_position
        player_rect = pygame.Rect(px * self.tile_size, py * self.tile_size, self.tile_size, self.tile_size)
        pygame.draw.rect(screen, (80, 140, 220), player_rect)

        if state.won:
            font = pygame.font.SysFont(None, 36)
            text = font.render("You win!", True, (255, 255, 255))
            screen.blit(text, (10, 10))
