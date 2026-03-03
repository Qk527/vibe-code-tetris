# Technical Design Document: Tetris Game

## Overview

This document describes the technical design for a Tetris game implementation featuring a React-based frontend (UI_Client) and Python backend (Game_Engine). The system implements classic Tetris gameplay with real-time state synchronization via WebSocket communication.

### System Architecture

The application follows a client-server architecture with clear separation of concerns:

- **Frontend (UI_Client)**: React application responsible for rendering the game interface, capturing user input, and displaying game state
- **Backend (Game_Engine)**: Python server responsible for game logic, state management, rule enforcement, and state broadcasting
- **Communication Layer**: WebSocket-based bidirectional communication for real-time state synchronization

### Technology Stack

**Frontend:**
- React 18+ with functional components and hooks
- TypeScript for type safety
- WebSocket API for real-time communication
- CSS3 for styling and animations
- Vite for development and build tooling

**Backend:**
- Python 3.8+
- FastAPI for HTTP and WebSocket server
- Pydantic for data validation and serialization
- asyncio for asynchronous game loop management
- uvicorn as ASGI server

### Design Principles

1. **Authoritative Server**: All game logic executes on the backend to prevent cheating and ensure consistency
2. **Optimistic UI Updates**: Frontend predicts movement for responsive feel, with server validation
3. **State Synchronization**: Backend broadcasts complete game state at regular intervals
4. **Separation of Concerns**: Clear boundaries between presentation (React), communication (WebSocket), and logic (Python)

## Architecture

### High-Level Architecture Diagram

```mermaid
graph TB
    subgraph "UI_Client (React)"
        A[Game Component]
        B[Board Renderer]
        C[Input Handler]
        D[WebSocket Client]
        E[State Manager]
    end
    
    subgraph "Game_Engine (Python)"
        F[WebSocket Server]
        G[Game Controller]
        H[Game State]
        I[Tetromino Manager]
        J[Board Manager]
        K[Scoring System]
    end
    
    A --> B
    A --> C
    A --> E
    C --> D
    D <--> F
    E <--> D
    F <--> G
    G --> H
    G --> I
    G --> J
    G --> K
    I --> H
    J --> H
    K --> H
```

### Component Interaction Flow

**Game Initialization:**
1. UI_Client establishes WebSocket connection to Game_Engine
2. UI_Client sends `NEW_GAME` action
3. Game_Engine initializes game state and starts game loop
4. Game_Engine broadcasts initial state to UI_Client
5. UI_Client renders initial game board

**Player Input:**
1. User presses key (arrow, space, etc.)
2. Input Handler captures event and maps to game action
3. WebSocket Client sends action to Game_Engine
4. Game_Engine validates and processes action
5. Game_Engine updates game state
6. Game_Engine broadcasts updated state to UI_Client
7. UI_Client re-renders with new state

**Automatic Descent:**
1. Game_Engine timer triggers descent event
2. Game_Engine moves active tetromino down
3. Game_Engine checks for locking condition
4. If locked: spawn new piece, check lines, update score
5. Game_Engine broadcasts updated state
6. UI_Client renders new state

### Data Flow Architecture

```mermaid
sequenceDiagram
    participant User
    participant UI_Client
    participant WebSocket
    participant Game_Engine
    
    User->>UI_Client: Press Left Arrow
    UI_Client->>WebSocket: {action: "MOVE_LEFT"}
    WebSocket->>Game_Engine: Forward action
    Game_Engine->>Game_Engine: Validate & process
    Game_Engine->>Game_Engine: Update state
    Game_Engine->>WebSocket: Broadcast state
    WebSocket->>UI_Client: Receive state
    UI_Client->>UI_Client: Update display
    UI_Client->>User: Show updated board
```


## Components and Interfaces

### Frontend Components (React)

#### 1. App Component
**Responsibility**: Root component managing WebSocket connection and global state

**State:**
- `gameState`: Current game state received from backend
- `connectionStatus`: WebSocket connection status
- `error`: Error messages for display

**Methods:**
- `connectToServer()`: Establishes WebSocket connection
- `handleDisconnect()`: Handles connection loss
- `sendAction(action)`: Sends player action to backend

#### 2. GameBoard Component
**Responsibility**: Renders the 10x20 game grid with locked and active pieces

**Props:**
- `board`: 2D array representing locked blocks
- `activePiece`: Current falling tetromino
- `gameOver`: Boolean indicating game over state

**Rendering Logic:**
- Iterates through board array
- Renders each cell with appropriate color
- Overlays active piece on top of board
- Applies CSS grid for layout

#### 3. NextPiecePreview Component
**Responsibility**: Displays preview of next tetromino

**Props:**
- `nextPiece`: Tetromino type and rotation

**Rendering Logic:**
- Renders 4x4 grid
- Centers piece within grid
- Uses same color scheme as main board

#### 4. ScorePanel Component
**Responsibility**: Displays score, level, and lines cleared

**Props:**
- `score`: Current score
- `level`: Current level
- `linesCleared`: Total lines cleared

#### 5. GameControls Component
**Responsibility**: Displays control instructions and pause button

**Methods:**
- `handlePause()`: Sends pause action to backend
- `handleNewGame()`: Sends new game action to backend

#### 6. InputHandler (Custom Hook)
**Responsibility**: Captures keyboard input and maps to game actions

**Hook Signature:**
```typescript
useInputHandler(onAction: (action: GameAction) => void, enabled: boolean)
```

**Key Mappings:**
- ArrowLeft → MOVE_LEFT
- ArrowRight → MOVE_RIGHT
- ArrowDown → MOVE_DOWN
- ArrowUp → ROTATE_CLOCKWISE
- Space → HARD_DROP
- P → TOGGLE_PAUSE

#### 7. WebSocketClient (Custom Hook)
**Responsibility**: Manages WebSocket connection and message handling

**Hook Signature:**
```typescript
useWebSocket(url: string): {
  gameState: GameState | null;
  sendAction: (action: GameAction) => void;
  connectionStatus: ConnectionStatus;
  error: string | null;
}
```

**Methods:**
- `connect()`: Establishes WebSocket connection
- `disconnect()`: Closes connection
- `sendAction(action)`: Sends action message
- `handleMessage(message)`: Processes incoming state updates

### Backend Components (Python)

#### 1. WebSocketServer
**Responsibility**: Manages WebSocket connections and message routing

**Class:** `ConnectionManager`

**Methods:**
- `connect(websocket: WebSocket)`: Registers new client connection
- `disconnect(websocket: WebSocket)`: Removes client connection
- `broadcast(message: dict)`: Sends message to all connected clients
- `send_personal(message: dict, websocket: WebSocket)`: Sends to specific client

#### 2. GameController
**Responsibility**: Orchestrates game logic and manages game loop

**Class:** `GameController`

**Attributes:**
- `game_state: GameState`: Current game state
- `game_loop_task: asyncio.Task`: Async task for game loop
- `is_running: bool`: Game active flag

**Methods:**
- `start_new_game()`: Initializes new game session
- `process_action(action: GameAction)`: Handles player input
- `game_loop()`: Async loop for automatic descent
- `end_game()`: Terminates game session
- `get_state()`: Returns current game state as dict

#### 3. GameState
**Responsibility**: Maintains complete game state

**Class:** `GameState` (Pydantic model)

**Attributes:**
- `board: List[List[int]]`: 20x10 grid (0 = empty, 1-7 = tetromino colors)
- `active_piece: Tetromino`: Currently falling piece
- `next_piece: Tetromino`: Next piece to spawn
- `score: int`: Current score
- `level: int`: Current level
- `lines_cleared: int`: Total lines cleared
- `game_over: bool`: Game over flag
- `paused: bool`: Pause state

**Methods:**
- `to_dict()`: Serializes state for transmission
- `from_dict(data: dict)`: Deserializes state

#### 4. TetrominoManager
**Responsibility**: Manages tetromino creation, movement, and rotation

**Class:** `TetrominoManager`

**Methods:**
- `create_random_tetromino()`: Generates random tetromino
- `move(piece: Tetromino, direction: Direction)`: Attempts to move piece
- `rotate(piece: Tetromino)`: Attempts clockwise rotation
- `apply_wall_kicks(piece: Tetromino)`: Applies SRS wall kick rules
- `is_valid_position(piece: Tetromino, board: Board)`: Checks collision

#### 5. BoardManager
**Responsibility**: Manages game board state and line clearing

**Class:** `BoardManager`

**Methods:**
- `create_empty_board()`: Returns 20x10 grid of zeros
- `lock_piece(board: Board, piece: Tetromino)`: Adds piece to board
- `check_lines(board: Board)`: Identifies completed lines
- `clear_lines(board: Board, lines: List[int])`: Removes lines and shifts down
- `is_game_over(board: Board, piece: Tetromino)`: Checks spawn collision

#### 6. ScoringSystem
**Responsibility**: Calculates scores and manages level progression

**Class:** `ScoringSystem`

**Methods:**
- `calculate_score(lines_cleared: int, level: int)`: Returns points for line clear
- `calculate_level(total_lines: int)`: Returns level based on lines cleared
- `get_descent_interval(level: int)`: Returns milliseconds between descents

**Scoring Formula:**
- 1 line: 100 × level
- 2 lines: 300 × level
- 3 lines: 500 × level
- 4 lines: 800 × level

**Level Formula:**
- Level = (total_lines // 10) + 1

**Descent Interval:**
- Base: 1000ms at level 1
- Decrease: 100ms per level
- Minimum: 100ms

