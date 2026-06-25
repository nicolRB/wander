# Research Notes: Box Puzzle Game

## Approach

- Use a two-dimensional integer grid as the source of truth for all gameplay state.
- Keep entities as simple coordinate pairs for the player and each box, rather than introducing a larger object model too early.
- Separate gameplay rules from rendering so the same state can be tested without a window.
- Use a fixed tile size and a simple map of symbols for the predefined level.

## Technical Notes

- Pygame will be used for input handling, the game loop, and drawing.
- Keyboard input will be mapped to the four movement directions.
- The game loop will update the state on each input event and redraw the frame.
- The initial version will not include a backend, persistence, or editing tools.
