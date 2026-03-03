import asyncio
from typing import Optional
from models.game_state import GameState
from models.tetromino import Tetromino
from game.tetromino_manager import TetrominoManager
from game.board_manager import BoardManager
from game.scoring_system import ScoringSystem


class GameController:
    """
    Orchestrates game logic and manages the game loop for Tetris.
    
    The GameController is responsible for:
    - Initializing and managing game state
    - Running the automatic descent game loop
    - Processing player actions (movement, rotation, hard drop, pause)
    - Handling piece locking and spawning
    - Coordinating with TetrominoManager, BoardManager, and ScoringSystem
    - Detecting game over conditions
    """
    
    def __init__(self):
        """Initialize the GameController with no active game."""
        self.game_state: Optional[GameState] = None
        self.game_loop_task: Optional[asyncio.Task] = None
        self.is_running: bool = False
        self.tetromino_manager = TetrominoManager()
        self.board_manager = BoardManager()
        self.scoring_system = ScoringSystem()
    
    def start_new_game(self) -> GameState:
        """
        Initialize a new game session.
        
        Creates a new GameState with:
        - Empty 20x10 board
        - Initial score of 0
        - Initial level of 1
        - First active tetromino spawned at top center
        - Next tetromino generated for preview
        
        Returns:
            Newly created GameState
        
        **Validates: Requirements 1.1, 1.2, 1.3, 1.4, 1.5**
        """
        # Generate first two tetrominoes
        active_piece = self.tetromino_manager.create_random_tetromino()
        next_piece = self.tetromino_manager.create_random_tetromino()
        
        # Create initial game state
        self.game_state = GameState.create_initial_state(
            active_piece=active_piece,
            next_piece=next_piece
        )
        
        self.is_running = True
        
        return self.game_state

    async def game_loop(self):
        """
        Async game loop for automatic tetromino descent.
        
        Continuously moves the active piece down at intervals determined by the current level.
        When a piece cannot move down, it triggers the locking logic.
        
        The loop respects pause state and game over conditions.
        
        **Validates: Requirements 4.1, 4.2, 4.3, 4.4, 12.2**
        """
        while self.is_running and self.game_state and not self.game_state.game_over:
            # Skip descent if game is paused
            if self.game_state.paused:
                await asyncio.sleep(0.1)  # Short sleep to avoid busy waiting
                continue
            
            # Calculate descent interval based on current level
            descent_interval = self.scoring_system.get_descent_interval(self.game_state.level)
            await asyncio.sleep(descent_interval / 1000.0)  # Convert ms to seconds
            
            # Skip if game ended or paused during sleep
            if not self.is_running or not self.game_state or self.game_state.game_over or self.game_state.paused:
                continue
            
            # Attempt to move active piece down
            if self.game_state.active_piece:
                active_piece = Tetromino.from_dict(self.game_state.active_piece)
                moved_piece = self.tetromino_manager.move(active_piece, 'down', self.game_state.board)
                
                # Check if piece moved successfully
                if moved_piece.row == active_piece.row and moved_piece.col == active_piece.col:
                    # Piece couldn't move down - trigger locking logic
                    self._lock_and_spawn()
                else:
                    # Update active piece position
                    self.game_state.active_piece = moved_piece.to_dict()
    
    def process_action(self, action: str) -> GameState:
        """
        Process player input actions.
        
        Handles the following actions:
        - MOVE_LEFT: Move active piece left
        - MOVE_RIGHT: Move active piece right
        - MOVE_DOWN: Move active piece down (soft drop)
        - ROTATE: Rotate active piece clockwise
        - HARD_DROP: Instantly drop piece to lowest position
        - TOGGLE_PAUSE: Toggle pause state
        
        Args:
            action: Action string identifier
        
        Returns:
            Updated GameState after processing the action
        
        **Validates: Requirements 2.1, 2.2, 2.3, 2.4, 2.5, 3.1, 12.1, 12.3**
        """
        if not self.game_state or self.game_state.game_over:
            return self.game_state
        
        # Handle pause toggle (works even when paused)
        if action == 'TOGGLE_PAUSE':
            self.game_state.paused = not self.game_state.paused
            return self.game_state
        
        # Reject all other actions when paused
        if self.game_state.paused:
            return self.game_state
        
        # Get current active piece
        if not self.game_state.active_piece:
            return self.game_state
        
        active_piece = Tetromino.from_dict(self.game_state.active_piece)
        
        # Process movement actions
        if action == 'MOVE_LEFT':
            moved_piece = self.tetromino_manager.move(active_piece, 'left', self.game_state.board)
            self.game_state.active_piece = moved_piece.to_dict()
        
        elif action == 'MOVE_RIGHT':
            moved_piece = self.tetromino_manager.move(active_piece, 'right', self.game_state.board)
            self.game_state.active_piece = moved_piece.to_dict()
        
        elif action == 'MOVE_DOWN':
            moved_piece = self.tetromino_manager.move(active_piece, 'down', self.game_state.board)
            # If piece couldn't move down, lock it
            if moved_piece.row == active_piece.row:
                self._lock_and_spawn()
            else:
                self.game_state.active_piece = moved_piece.to_dict()
        
        elif action == 'ROTATE':
            rotated_piece = self.tetromino_manager.rotate(active_piece, self.game_state.board)
            self.game_state.active_piece = rotated_piece.to_dict()
        
        elif action == 'HARD_DROP':
            # Drop piece to lowest valid position
            current_piece = active_piece
            while True:
                moved_piece = self.tetromino_manager.move(current_piece, 'down', self.game_state.board)
                if moved_piece.row == current_piece.row:
                    # Can't move down anymore
                    break
                current_piece = moved_piece
            
            self.game_state.active_piece = current_piece.to_dict()
            # Lock the piece immediately after hard drop
            self._lock_and_spawn()
        
        return self.game_state
    
    def end_game(self):
        """
        Stop the game loop and end the current game session.
        
        Cancels the async game loop task and sets the running flag to False.
        
        **Validates: Requirements 8.2, 8.3**
        """
        self.is_running = False
        
        if self.game_loop_task and not self.game_loop_task.done():
            self.game_loop_task.cancel()
        
        if self.game_state:
            self.game_state.game_over = True
    
    def get_state(self) -> dict:
        """
        Get the current game state as a serialized dictionary.
        
        Returns:
            Dictionary representation of the current GameState,
            or empty dict if no game is active
        """
        if self.game_state:
            return self.game_state.to_dict()
        return {}

    def _lock_and_spawn(self):
        """
        Lock the active piece to the board and spawn the next piece.
        
        This internal method handles the complete locking sequence:
        1. Lock the active piece to the board
        2. Check for completed lines
        3. Clear completed lines and update score
        4. Update level based on total lines cleared
        5. Spawn the next tetromino
        6. Generate a new next piece
        7. Check for game over condition
        
        **Validates: Requirements 5.1, 5.2, 5.3, 5.4, 6.1, 6.2, 8.1, 11.1**
        """
        if not self.game_state or not self.game_state.active_piece:
            return
        
        # Get the active piece
        active_piece = Tetromino.from_dict(self.game_state.active_piece)
        
        # Lock the piece to the board
        self.game_state.board = self.board_manager.lock_piece(
            self.game_state.board,
            active_piece
        )
        
        # Check for completed lines
        completed_lines = self.board_manager.check_lines(self.game_state.board)
        
        # Clear lines and update score if any lines were completed
        if completed_lines:
            # Clear the lines from the board
            self.game_state.board = self.board_manager.clear_lines(
                self.game_state.board,
                completed_lines
            )
            
            # Calculate and add score
            lines_cleared_count = len(completed_lines)
            points = self.scoring_system.calculate_score(
                lines_cleared_count,
                self.game_state.level
            )
            self.game_state.score += points
            
            # Update total lines cleared
            self.game_state.lines_cleared += lines_cleared_count
            
            # Update level based on total lines cleared
            new_level = self.scoring_system.calculate_level(self.game_state.lines_cleared)
            self.game_state.level = new_level
        
        # Spawn next tetromino as the new active piece
        if self.game_state.next_piece:
            new_active_piece = Tetromino.from_dict(self.game_state.next_piece)
            
            # Check for game over (new piece overlaps with locked blocks)
            if self.board_manager.is_game_over(self.game_state.board, new_active_piece):
                self.game_state.game_over = True
                self.game_state.active_piece = None
                self.is_running = False
                return
            
            # Set the new active piece
            self.game_state.active_piece = new_active_piece.to_dict()
        
        # Generate new next piece
        new_next_piece = self.tetromino_manager.create_random_tetromino()
        self.game_state.next_piece = new_next_piece.to_dict()
