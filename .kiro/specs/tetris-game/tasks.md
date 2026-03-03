# Implementation Plan: Tetris Game

## Overview

This implementation plan covers building a full-stack Tetris game with a React TypeScript frontend and Python FastAPI backend. The system uses WebSocket communication for real-time state synchronization. Tasks are organized to build incrementally, starting with core backend logic, then frontend components, followed by integration and testing.

## Tasks

- [x] 1. Set up project structure and dependencies
  - Create backend directory with Python virtual environment
  - Create frontend directory with React TypeScript project using Vite
  - Install backend dependencies: fastapi, uvicorn, pydantic, websockets
  - Install frontend dependencies: react, typescript, vite
  - Create basic directory structure for both projects
  - _Requirements: 14.1, 14.2, 14.5, 14.6_

- [x] 2. Implement backend core data models
  - [x] 2.1 Create Tetromino data model
    - Define Tetromino class with type, rotation, position, and color
    - Implement shape matrices for all 7 tetromino types (I, O, T, S, Z, J, L)
    - Add rotation state management
    - _Requirements: 1.5, 10.5_
  
  - [x] 2.2 Create GameState data model
    - Define GameState Pydantic model with board, active_piece, next_piece, score, level, lines_cleared, game_over, paused
    - Implement to_dict() serialization method
    - _Requirements: 1.1, 1.2, 1.3, 1.4, 9.1, 9.3, 9.4_

- [x] 3. Implement BoardManager
  - [x] 3.1 Create BoardManager class
    - Implement create_empty_board() returning 20x10 grid
    - Implement lock_piece() to add tetromino blocks to board
    - Implement check_lines() to identify completed rows
    - Implement clear_lines() to remove rows and shift down
    - Implement is_game_over() to check spawn collision
    - _Requirements: 1.1, 5.2, 6.1, 6.2, 8.1_
  
  - [ ]* 3.2 Write unit tests for BoardManager
    - Test line clearing with 1, 2, 3, 4 simultaneous lines
    - Test board shifting after line clear
    - Test game over detection
    - _Requirements: 6.1, 6.2, 8.1_

- [x] 4. Implement TetrominoManager
  - [x] 4.1 Create TetrominoManager class
    - Implement create_random_tetromino() selecting from 7 types
    - Implement is_valid_position() for collision detection
    - Implement move() for left, right, down movement with validation
    - Implement rotate() for 90-degree clockwise rotation
    - Implement apply_wall_kicks() for SRS wall kick adjustments
    - _Requirements: 1.5, 2.1, 2.2, 2.3, 2.5, 3.1, 3.2, 3.3, 3.4_
  
  - [ ]* 4.2 Write unit tests for TetrominoManager
    - Test movement validation and boundary checking
    - Test rotation with wall kicks
    - Test collision detection
    - _Requirements: 2.5, 3.2, 3.3, 3.4_

- [x] 5. Implement ScoringSystem
  - [x] 5.1 Create ScoringSystem class
    - Implement calculate_score() with line clear multipliers (100, 300, 500, 800)
    - Implement calculate_level() based on lines cleared (10 lines per level)
    - Implement get_descent_interval() with level-based speed (1000ms base, -100ms per level, 100ms minimum)
    - _Requirements: 6.3, 6.4, 6.5, 6.6, 7.1, 4.2, 4.3, 4.4_
  
  - [ ]* 5.2 Write unit tests for ScoringSystem
    - Test scoring calculations for 1-4 line clears
    - Test level progression
    - Test descent interval calculations
    - _Requirements: 6.3, 6.4, 6.5, 6.6, 7.1, 4.2, 4.3, 4.4_

- [x] 6. Implement GameController
  - [x] 6.1 Create GameController class with game loop
    - Implement start_new_game() to initialize GameState
    - Implement async game_loop() for automatic descent
    - Implement process_action() to handle player inputs (MOVE_LEFT, MOVE_RIGHT, MOVE_DOWN, ROTATE, HARD_DROP, TOGGLE_PAUSE)
    - Implement end_game() to stop game loop
    - Implement get_state() to return serialized state
    - Integrate TetrominoManager, BoardManager, and ScoringSystem
    - _Requirements: 1.1, 1.2, 1.3, 1.4, 1.5, 2.1, 2.2, 2.3, 2.4, 3.1, 4.1, 5.1, 5.3, 8.2, 8.3, 12.2, 12.3, 12.5_
  
  - [x] 6.2 Implement tetromino locking logic
    - Check if active piece cannot move down
    - Lock piece to board using BoardManager
    - Check and clear completed lines
    - Update score based on lines cleared
    - Spawn next tetromino and generate new next piece
    - Check for game over condition
    - _Requirements: 5.1, 5.2, 5.3, 5.4, 6.1, 6.2, 8.1, 11.1_
  
  - [ ]* 6.3 Write unit tests for GameController
    - Test game initialization
    - Test action processing
    - Test automatic descent
    - Test locking and line clearing integration
    - _Requirements: 1.1, 1.2, 1.3, 1.4, 4.1, 5.1, 5.4_

- [x] 7. Checkpoint - Ensure backend core logic tests pass
  - Ensure all tests pass, ask the user if questions arise.

- [x] 8. Implement WebSocket server
  - [x] 8.1 Create ConnectionManager class
    - Implement connect() to register WebSocket clients
    - Implement disconnect() to remove clients
    - Implement broadcast() to send state to all clients
    - Implement send_personal() for individual client messages
    - _Requirements: 13.1, 13.3, 13.4_
  
  - [x] 8.2 Create FastAPI WebSocket endpoint
    - Create /ws WebSocket route
    - Handle connection establishment
    - Parse incoming action messages
    - Route actions to GameController
    - Broadcast state updates at 50ms intervals
    - Handle disconnections gracefully
    - _Requirements: 13.1, 13.2, 13.3, 13.4, 13.5_
  
  - [x] 8.3 Create main FastAPI application
    - Set up FastAPI app with CORS middleware
    - Add WebSocket endpoint
    - Add health check endpoint
    - Configure uvicorn server settings
    - _Requirements: 13.1, 14.3_

- [x] 9. Implement frontend TypeScript types and interfaces
  - [x] 9.1 Create type definitions
    - Define GameState interface matching backend model
    - Define Tetromino interface
    - Define GameAction enum (MOVE_LEFT, MOVE_RIGHT, MOVE_DOWN, ROTATE_CLOCKWISE, HARD_DROP, TOGGLE_PAUSE, NEW_GAME)
    - Define ConnectionStatus enum
    - _Requirements: 13.2, 13.3_

- [x] 10. Implement WebSocket client hook
  - [x] 10.1 Create useWebSocket custom hook
    - Establish WebSocket connection to backend
    - Handle connection status (connecting, connected, disconnected, error)
    - Implement sendAction() to send player actions
    - Parse and store incoming game state updates
    - Handle connection errors and reconnection
    - _Requirements: 13.1, 13.2, 13.3, 13.5, 15.1_
  
  - [ ]* 10.2 Write tests for useWebSocket hook
    - Test connection establishment
    - Test message sending and receiving
    - Test error handling
    - _Requirements: 13.1, 13.2, 13.5_

- [x] 11. Implement input handler hook
  - [x] 11.1 Create useInputHandler custom hook
    - Capture keyboard events (ArrowLeft, ArrowRight, ArrowDown, ArrowUp, Space, P)
    - Map keys to GameAction enum values
    - Call sendAction callback with mapped actions
    - Respect enabled flag to disable input when paused or game over
    - _Requirements: 2.1, 2.2, 2.3, 2.4, 3.1, 12.1, 12.3_
  
  - [ ]* 11.2 Write tests for useInputHandler hook
    - Test key mapping
    - Test enabled/disabled states
    - _Requirements: 2.1, 2.2, 2.3, 2.4, 12.3_

- [x] 12. Implement GameBoard component
  - [x] 12.1 Create GameBoard React component
    - Accept board, activePiece, and gameOver props
    - Render 20x10 grid using CSS Grid
    - Render locked blocks with colors (1-7 map to tetromino colors)
    - Overlay active piece on board
    - Apply distinct colors for each tetromino type
    - Update display when props change
    - _Requirements: 10.1, 10.2, 10.3, 10.4, 10.5_
  
  - [x] 12.2 Add CSS styling for GameBoard
    - Style grid cells with borders
    - Define color palette for 7 tetromino types
    - Add game over overlay styling
    - _Requirements: 10.2, 10.3, 10.5_

- [x] 13. Implement NextPiecePreview component
  - [x] 13.1 Create NextPiecePreview React component
    - Accept nextPiece prop
    - Render 4x4 preview grid
    - Center piece within grid
    - Use same color scheme as main board
    - Update when nextPiece changes
    - _Requirements: 11.2, 11.3_

- [x] 14. Implement ScorePanel component
  - [x] 14.1 Create ScorePanel React component
    - Accept score, level, linesCleared props
    - Display current score
    - Display current level
    - Display lines cleared count
    - Update within 100ms of prop changes
    - _Requirements: 9.1, 9.2, 9.3, 9.4, 7.3_

- [x] 15. Implement GameControls component
  - [x] 15.1 Create GameControls React component
    - Display control instructions (arrow keys, space, P)
    - Add "New Game" button that sends NEW_GAME action
    - Add "Pause" button that sends TOGGLE_PAUSE action
    - Display pause indicator when game is paused
    - _Requirements: 12.1, 12.4_

- [x] 16. Implement main App component
  - [x] 16.1 Create App root component
    - Use useWebSocket hook to manage connection
    - Use useInputHandler hook to capture keyboard input
    - Manage gameState from WebSocket
    - Render GameBoard, NextPiecePreview, ScorePanel, GameControls
    - Display connection status and errors
    - Handle game over state display
    - Send NEW_GAME action on initial load
    - _Requirements: 13.1, 13.2, 13.3, 13.5, 8.4, 12.4_
  
  - [x] 16.2 Add global CSS styling
    - Create layout for game components
    - Style connection status indicator
    - Style error messages
    - Add responsive design considerations
    - _Requirements: 10.4, 13.5_

- [x] 17. Checkpoint - Ensure frontend components render correctly
  - Ensure all tests pass, ask the user if questions arise.

- [x] 18. Create local development setup documentation
  - [x] 18.1 Create README.md with setup instructions
    - Document Python version requirement (3.8+)
    - Document Node.js version requirement (16+)
    - Provide backend setup steps (venv creation, pip install, uvicorn command)
    - Provide frontend setup steps (npm install, npm run dev)
    - Document WebSocket connection configuration
    - Add troubleshooting section
    - _Requirements: 14.1, 14.2, 14.3, 14.4, 14.5, 14.6_
  
  - [x] 18.2 Create requirements.txt for Python dependencies
    - List fastapi, uvicorn, pydantic, websockets with versions
    - _Requirements: 14.1_
  
  - [x] 18.3 Create package.json scripts for frontend
    - Add dev script for development server
    - Add build script for production build
    - _Requirements: 14.4_

- [ ] 19. Integration testing and bug fixes
  - [ ]* 19.1 Test complete game flow
    - Start backend server
    - Start frontend development server
    - Test new game initialization
    - Test all movement controls (left, right, down, rotate, hard drop)
    - Test line clearing and scoring
    - Test level progression and speed increase
    - Test pause functionality
    - Test game over detection
    - Test next piece preview
    - _Requirements: 1.1, 2.1, 2.2, 2.3, 2.4, 3.1, 4.1, 5.1, 6.1, 7.1, 8.1, 11.1, 12.1_
  
  - [ ]* 19.2 Test WebSocket communication
    - Test connection establishment
    - Test state synchronization timing (50ms updates)
    - Test reconnection after disconnect
    - Test multiple simultaneous clients
    - _Requirements: 13.1, 13.3, 13.4, 13.5, 15.1_
  
  - [ ]* 19.3 Test edge cases and error conditions
    - Test rapid input handling
    - Test pause during piece lock
    - Test game over with full board
    - Test wall kicks at boundaries
    - _Requirements: 2.5, 3.2, 3.3, 3.4, 8.1, 12.3_

- [ ] 20. Final checkpoint - Ensure complete system works end-to-end
  - Ensure all tests pass, ask the user if questions arise.

## Notes

- Tasks marked with `*` are optional and can be skipped for faster MVP
- Each task references specific requirements for traceability
- Backend tasks (2-8) should be completed before frontend tasks (9-16) for easier testing
- Checkpoints ensure incremental validation at major milestones
- The implementation uses TypeScript for frontend and Python for backend as specified in the design
- WebSocket communication enables real-time state synchronization between client and server
- All game logic is authoritative on the backend to prevent cheating
