# Tasks: Box Puzzle Game

**Input**: Design documents from [spec.md](spec.md) and [plan.md](plan.md)

## Phase 1: Setup

**Purpose**: Create the minimal project structure and Python dependencies for the game.

- [ ] T001 Create the source tree under src/game and tests
- [ ] T002 Initialize Python packaging and install pygame and pytest dependencies
- [ ] T003 [P] Add a minimal README or quickstart reference for running the game

---

## Phase 2: Foundational

**Purpose**: Establish the core data model and rule engine that the game will use.

- [ ] T004 Define the level data structure and a built-in predefined level
- [ ] T005 Implement initial game state management for player, boxes, targets, and win state
- [ ] T006 Implement grid-based movement and collision rules for walking, pushing, and pulling
- [ ] T007 Implement deterministic win condition detection based on current board state

**Checkpoint**: The core rule engine can now be exercised without rendering.

---

## Phase 3: User Story 1 - Move the player and manipulate boxes (Priority: P1) 🎯 MVP

**Goal**: Deliver playable movement, pushing, and pulling interactions.

**Independent Test**: The game can be driven through keyboard input and the board state changes according to valid and invalid actions.

### Tests for User Story 1

- [ ] T008 [P] [US1] Add unit tests for walking and collision behavior in tests/test_state.py
- [ ] T009 [P] [US1] Add unit tests for pushing boxes in tests/test_state.py
- [ ] T010 [P] [US1] Add unit tests for pulling boxes and blocked pull cases in tests/test_state.py

### Implementation for User Story 1

- [ ] T011 [US1] Implement game logic for movement in src/game/rules.py
- [ ] T012 [US1] Implement state update helpers in src/game/state.py
- [ ] T013 [US1] Implement level parsing and initialization in src/game/level.py
- [ ] T014 [US1] Expose a simple game loop entry point in src/game/main.py

**Checkpoint**: User Story 1 should be fully playable and independently testable.

---

## Phase 4: User Story 2 - Load a predefined level and complete it by placing all boxes on targets (Priority: P1)

**Goal**: Deliver the puzzle objective and win state.

**Independent Test**: A predefined level can be loaded and completed by placing every box on a target tile.

### Tests for User Story 2

- [ ] T015 [P] [US2] Add unit tests for win detection when all boxes are on targets in tests/test_state.py
- [ ] T016 [P] [US2] Add unit tests for ongoing state when boxes remain off targets in tests/test_state.py

### Implementation for User Story 2

- [ ] T017 [US2] Implement win detection and state transitions in src/game/state.py
- [ ] T018 [US2] Ensure the initial level and game state start in an ongoing, not-yet-won state

**Checkpoint**: The level can be solved and the game reports victory clearly.

---

## Phase 5: User Story 3 - Respect movement constraints and prevent invalid actions (Priority: P2)

**Goal**: Ensure the rules are enforced consistently and the game behaves predictably.

**Independent Test**: Invalid moves are blocked without changing the board state.

### Tests for User Story 3

- [ ] T019 [P] [US3] Add unit tests for blocked pushes into walls in tests/test_state.py
- [ ] T020 [P] [US3] Add unit tests for blocked pulls caused by walls or other boxes in tests/test_state.py

### Implementation for User Story 3

- [ ] T021 [US3] Validate movement constraints in src/game/rules.py
- [ ] T022 [US3] Keep game state unchanged for rejected actions

**Checkpoint**: All core rules behave correctly and are testable.

---

## Phase 6: Rendering and Polish

**Purpose**: Render the game state visually with Pygame and complete the experience.

- [ ] T023 Implement rendering for walls, floor, boxes, targets, and the player in src/game/renderer.py
- [ ] T024 Connect keyboard input to game state updates and redraw the screen in src/game/main.py
- [ ] T025 Display a simple win message or overlay when the puzzle is solved
- [ ] T026 Run the quickstart flow and verify the game can launch locally
