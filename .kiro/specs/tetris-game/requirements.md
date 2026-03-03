# Requirements Document

## Introduction

This document specifies the requirements for a Tetris game implementation with a React-based frontend and Python backend. The system provides classic Tetris gameplay mechanics including piece movement, rotation, line clearing, and scoring. The frontend handles user interface rendering and input, while the backend manages game logic and state.

## Glossary

- **Game_Engine**: The Python backend component responsible for game logic, state management, and rule enforcement
- **UI_Client**: The React frontend component responsible for rendering the game interface and capturing user input
- **Tetromino**: A geometric shape composed of four square blocks (I, O, T, S, Z, J, L pieces)
- **Game_Board**: A 10-column by 20-row grid where Tetrominoes are placed
- **Active_Tetromino**: The currently falling Tetromino that the player controls
- **Locked_Tetromino**: A Tetromino that has been placed on the Game_Board and can no longer move
- **Line_Clear**: The removal of a completely filled horizontal row from the Game_Board
- **Game_Session**: A single playthrough from start to game over
- **Game_State**: The current condition of the game including board contents, score, level, and active piece

## Requirements

### Requirement 1: Game Initialization

**User Story:** As a player, I want to start a new game, so that I can begin playing Tetris.

#### Acceptance Criteria

1. WHEN the player requests a new game, THE Game_Engine SHALL initialize an empty Game_Board with 10 columns and 20 rows
2. WHEN a new game starts, THE Game_Engine SHALL set the initial score to 0
3. WHEN a new game starts, THE Game_Engine SHALL set the initial level to 1
4. WHEN a new game starts, THE Game_Engine SHALL spawn the first Active_Tetromino at the top center of the Game_Board
5. WHEN a new game starts, THE Game_Engine SHALL select a random Tetromino type from the seven standard types (I, O, T, S, Z, J, L)

### Requirement 2: Tetromino Movement

**User Story:** As a player, I want to control the falling Tetromino, so that I can position it where I want.

#### Acceptance Criteria

1. WHEN the player presses the left arrow key, THE Game_Engine SHALL move the Active_Tetromino one column to the left
2. WHEN the player presses the right arrow key, THE Game_Engine SHALL move the Active_Tetromino one column to the right
3. WHEN the player presses the down arrow key, THE Game_Engine SHALL move the Active_Tetromino one row down
4. WHEN the player presses the space bar, THE Game_Engine SHALL instantly drop the Active_Tetromino to the lowest valid position
5. IF the requested movement would cause the Active_Tetromino to overlap with a Locked_Tetromino or exceed Game_Board boundaries, THEN THE Game_Engine SHALL reject the movement and keep the Active_Tetromino in its current position

### Requirement 3: Tetromino Rotation

**User Story:** As a player, I want to rotate the falling Tetromino, so that I can fit it into different spaces.

#### Acceptance Criteria

1. WHEN the player presses the up arrow key, THE Game_Engine SHALL rotate the Active_Tetromino 90 degrees clockwise
2. IF the rotation would cause the Active_Tetromino to overlap with a Locked_Tetromino or exceed Game_Board boundaries, THEN THE Game_Engine SHALL attempt wall kick adjustments
3. IF wall kick adjustments succeed, THEN THE Game_Engine SHALL apply the rotation with the position adjustment
4. IF wall kick adjustments fail, THEN THE Game_Engine SHALL reject the rotation and keep the Active_Tetromino in its current state

### Requirement 4: Automatic Tetromino Descent

**User Story:** As a player, I want Tetrominoes to fall automatically, so that the game progresses without constant input.

#### Acceptance Criteria

1. WHILE a Game_Session is active, THE Game_Engine SHALL move the Active_Tetromino down one row at regular intervals
2. WHEN the level is 1, THE Game_Engine SHALL move the Active_Tetromino down every 1000 milliseconds
3. WHEN the level increases, THE Game_Engine SHALL decrease the descent interval by 100 milliseconds per level
4. THE Game_Engine SHALL enforce a minimum descent interval of 100 milliseconds

### Requirement 5: Tetromino Locking

**User Story:** As a player, I want Tetrominoes to lock in place when they land, so that I can build up the board.

#### Acceptance Criteria

1. WHEN the Active_Tetromino cannot move down further, THE Game_Engine SHALL lock the Active_Tetromino in its current position
2. WHEN a Tetromino is locked, THE Game_Engine SHALL convert it to Locked_Tetromino blocks on the Game_Board
3. WHEN a Tetromino is locked, THE Game_Engine SHALL spawn a new Active_Tetromino at the top center of the Game_Board
4. WHEN a Tetromino is locked, THE Game_Engine SHALL check for completed lines

### Requirement 6: Line Clearing

**User Story:** As a player, I want completed lines to be cleared, so that I can continue playing and score points.

#### Acceptance Criteria

1. WHEN a horizontal row is completely filled with Locked_Tetromino blocks, THE Game_Engine SHALL remove that row from the Game_Board
2. WHEN one or more lines are cleared, THE Game_Engine SHALL move all rows above the cleared lines down by the number of lines cleared
3. WHEN 1 line is cleared, THE Game_Engine SHALL award 100 points multiplied by the current level
4. WHEN 2 lines are cleared simultaneously, THE Game_Engine SHALL award 300 points multiplied by the current level
5. WHEN 3 lines are cleared simultaneously, THE Game_Engine SHALL award 500 points multiplied by the current level
6. WHEN 4 lines are cleared simultaneously, THE Game_Engine SHALL award 800 points multiplied by the current level

### Requirement 7: Level Progression

**User Story:** As a player, I want the game to get harder as I progress, so that I face an increasing challenge.

#### Acceptance Criteria

1. WHEN the player clears 10 lines, THE Game_Engine SHALL increase the level by 1
2. WHEN the level increases, THE Game_Engine SHALL increase the descent speed according to Requirement 4
3. THE UI_Client SHALL display the current level to the player

### Requirement 8: Game Over Detection

**User Story:** As a player, I want to know when the game is over, so that I can see my final score and start a new game.

#### Acceptance Criteria

1. WHEN a newly spawned Active_Tetromino overlaps with existing Locked_Tetromino blocks, THE Game_Engine SHALL end the Game_Session
2. WHEN the Game_Session ends, THE Game_Engine SHALL stop spawning new Tetrominoes
3. WHEN the Game_Session ends, THE Game_Engine SHALL stop the automatic descent timer
4. WHEN the Game_Session ends, THE UI_Client SHALL display a game over message with the final score

### Requirement 9: Score Display

**User Story:** As a player, I want to see my current score, so that I can track my progress.

#### Acceptance Criteria

1. THE UI_Client SHALL display the current score
2. WHEN the score changes, THE UI_Client SHALL update the displayed score within 100 milliseconds
3. THE UI_Client SHALL display the number of lines cleared
4. THE UI_Client SHALL display the current level

### Requirement 10: Game Board Rendering

**User Story:** As a player, I want to see the game board and pieces, so that I can play the game.

#### Acceptance Criteria

1. THE UI_Client SHALL render the Game_Board as a 10-column by 20-row grid
2. THE UI_Client SHALL render each Locked_Tetromino block with its corresponding color
3. THE UI_Client SHALL render the Active_Tetromino with its corresponding color
4. WHEN the Game_State changes, THE UI_Client SHALL update the display within 50 milliseconds
5. THE UI_Client SHALL use distinct colors for each of the seven Tetromino types

### Requirement 11: Next Piece Preview

**User Story:** As a player, I want to see the next piece, so that I can plan my moves ahead.

#### Acceptance Criteria

1. THE Game_Engine SHALL generate the next Tetromino when the current Active_Tetromino spawns
2. THE UI_Client SHALL display a preview of the next Tetromino
3. WHEN a new Active_Tetromino spawns, THE UI_Client SHALL update the next piece preview within 100 milliseconds

### Requirement 12: Game Pause

**User Story:** As a player, I want to pause the game, so that I can take a break without losing progress.

#### Acceptance Criteria

1. WHEN the player presses the P key, THE Game_Engine SHALL toggle between paused and active states
2. WHILE the game is paused, THE Game_Engine SHALL stop the automatic descent timer
3. WHILE the game is paused, THE Game_Engine SHALL reject all movement and rotation inputs
4. WHILE the game is paused, THE UI_Client SHALL display a pause indicator
5. WHEN the player unpauses, THE Game_Engine SHALL resume the automatic descent timer

### Requirement 13: Frontend-Backend Communication

**User Story:** As a system, the frontend and backend need to communicate, so that game state stays synchronized.

#### Acceptance Criteria

1. WHEN the UI_Client starts, THE UI_Client SHALL establish a connection to the Game_Engine
2. WHEN the player performs an action, THE UI_Client SHALL send the action to the Game_Engine
3. WHEN the Game_State changes, THE Game_Engine SHALL send the updated state to the UI_Client
4. THE Game_Engine SHALL send Game_State updates at least every 50 milliseconds during active gameplay
5. IF the connection between UI_Client and Game_Engine is lost, THEN THE UI_Client SHALL display a connection error message

### Requirement 14: Local Development Setup

**User Story:** As a developer, I want clear setup instructions, so that I can run the game locally.

#### Acceptance Criteria

1. THE system documentation SHALL include instructions for installing Python dependencies
2. THE system documentation SHALL include instructions for installing Node.js dependencies
3. THE system documentation SHALL include instructions for starting the Game_Engine server
4. THE system documentation SHALL include instructions for starting the UI_Client development server
5. THE system documentation SHALL specify the required Python version (3.8 or higher)
6. THE system documentation SHALL specify the required Node.js version (16 or higher)

### Requirement 15: Game State Persistence

**User Story:** As a player, I want my game state to persist during a session, so that I don't lose progress if I refresh the page.

#### Acceptance Criteria

1. WHEN the UI_Client reconnects to the Game_Engine, THE Game_Engine SHALL send the current Game_State
2. WHILE a Game_Session is active, THE Game_Engine SHALL maintain the Game_State in memory
3. WHEN the Game_Engine restarts, THE Game_Engine SHALL clear all previous Game_Sessions

