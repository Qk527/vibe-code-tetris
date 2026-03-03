import random
from typing import List, Tuple
from models.tetromino import Tetromino, TetrominoType


class TetrominoManager:
    """
    Manages tetromino creation, movement, rotation, and collision detection.
    
    This class handles all operations related to tetromino manipulation including:
    - Random tetromino generation
    - Movement validation and execution
    - Rotation with SRS (Super Rotation System) wall kicks
    - Collision detection with board boundaries and locked pieces
    """
    
    # SRS Wall Kick Data for most pieces (I, O, T, S, Z, J, L)
    # Format: rotation_from -> rotation_to -> list of (row_offset, col_offset) attempts
    WALL_KICK_DATA = {
        # 0 -> 1 (0° to 90°)
        (0, 1): [(0, 0), (0, -1), (-1, -1), (2, 0), (2, -1)],
        # 1 -> 0 (90° to 0°)
        (1, 0): [(0, 0), (0, 1), (1, 1), (-2, 0), (-2, 1)],
        # 1 -> 2 (90° to 180°)
        (1, 2): [(0, 0), (0, 1), (-1, 1), (2, 0), (2, 1)],
        # 2 -> 1 (180° to 90°)
        (2, 1): [(0, 0), (0, -1), (1, -1), (-2, 0), (-2, -1)],
        # 2 -> 3 (180° to 270°)
        (2, 3): [(0, 0), (0, -1), (-1, -1), (2, 0), (2, -1)],
        # 3 -> 2 (270° to 180°)
        (3, 2): [(0, 0), (0, 1), (1, 1), (-2, 0), (-2, 1)],
        # 3 -> 0 (270° to 0°)
        (3, 0): [(0, 0), (0, 1), (-1, 1), (2, 0), (2, 1)],
        # 0 -> 3 (0° to 270°)
        (0, 3): [(0, 0), (0, -1), (1, -1), (-2, 0), (-2, -1)],
    }
    
    # SRS Wall Kick Data for I piece (different from other pieces)
    I_WALL_KICK_DATA = {
        (0, 1): [(0, 0), (0, -2), (0, 1), (1, -2), (-2, 1)],
        (1, 0): [(0, 0), (0, 2), (0, -1), (-1, 2), (2, -1)],
        (1, 2): [(0, 0), (0, -1), (0, 2), (2, -1), (-1, 2)],
        (2, 1): [(0, 0), (0, 1), (0, -2), (-2, 1), (1, -2)],
        (2, 3): [(0, 0), (0, 2), (0, -1), (1, 2), (-2, -1)],
        (3, 2): [(0, 0), (0, -2), (0, 1), (-1, -2), (2, 1)],
        (3, 0): [(0, 0), (0, 1), (0, -2), (2, 1), (-1, -2)],
        (0, 3): [(0, 0), (0, -1), (0, 2), (-2, -1), (1, 2)],
    }
    
    BOARD_HEIGHT = 20
    BOARD_WIDTH = 10
    
    @staticmethod
    def create_random_tetromino() -> Tetromino:
        """
        Generate a random tetromino of one of the 7 standard types.
        
        The tetromino is spawned at the top center of the board (row 0, col 4)
        with rotation state 0.
        
        Returns:
            Newly created Tetromino instance
        """
        tetromino_type = random.choice(list(TetrominoType))
        return Tetromino(tetromino_type=tetromino_type, row=0, col=4, rotation=0)
    
    @staticmethod
    def is_valid_position(piece: Tetromino, board: List[List[int]]) -> bool:
        """
        Check if a tetromino position is valid (no collisions with board or locked pieces).
        
        A position is valid if:
        - All blocks are within board boundaries
        - No blocks overlap with locked pieces (non-zero cells)
        
        Args:
            piece: Tetromino to validate
            board: Current game board state
        
        Returns:
            True if position is valid, False if collision detected
        """
        blocks = piece.get_blocks()
        
        for row, col in blocks:
            # Check boundary collisions
            if row < 0 or row >= TetrominoManager.BOARD_HEIGHT:
                return False
            if col < 0 or col >= TetrominoManager.BOARD_WIDTH:
                return False
            
            # Check collision with locked pieces
            if board[row][col] != 0:
                return False
        
        return True
    
    @staticmethod
    def move(piece: Tetromino, direction: str, board: List[List[int]]) -> Tetromino:
        """
        Attempt to move a tetromino in the specified direction.
        
        If the move would result in a collision, the original piece is returned unchanged.
        
        Args:
            piece: Tetromino to move
            direction: Movement direction ('left', 'right', or 'down')
            board: Current game board state
        
        Returns:
            New Tetromino at the new position if valid, otherwise original piece
        """
        # Determine movement delta based on direction
        if direction == 'left':
            row_delta, col_delta = 0, -1
        elif direction == 'right':
            row_delta, col_delta = 0, 1
        elif direction == 'down':
            row_delta, col_delta = 1, 0
        else:
            # Invalid direction, return original piece
            return piece
        
        # Create new piece at the target position
        new_piece = piece.move(row_delta, col_delta)
        
        # Validate the new position
        if TetrominoManager.is_valid_position(new_piece, board):
            return new_piece
        else:
            return piece
    
    @staticmethod
    def rotate(piece: Tetromino, board: List[List[int]]) -> Tetromino:
        """
        Attempt to rotate a tetromino 90 degrees clockwise.
        
        Uses SRS (Super Rotation System) wall kick rules to adjust position
        if the basic rotation would result in a collision.
        
        Args:
            piece: Tetromino to rotate
            board: Current game board state
        
        Returns:
            New Tetromino with rotation applied if successful, otherwise original piece
        """
        # Create rotated piece
        rotated_piece = piece.rotate_clockwise()
        
        # Try basic rotation first (no wall kick)
        if TetrominoManager.is_valid_position(rotated_piece, board):
            return rotated_piece
        
        # Basic rotation failed, try wall kicks
        adjusted_piece = TetrominoManager.apply_wall_kicks(piece, rotated_piece, board)
        
        return adjusted_piece
    
    @staticmethod
    def apply_wall_kicks(
        original_piece: Tetromino,
        rotated_piece: Tetromino,
        board: List[List[int]]
    ) -> Tetromino:
        """
        Apply SRS wall kick adjustments to make rotation valid.
        
        Tries a series of position offsets to find a valid position for the rotated piece.
        If no valid position is found, returns the original unrotated piece.
        
        Args:
            original_piece: Tetromino before rotation
            rotated_piece: Tetromino after rotation (may be invalid)
            board: Current game board state
        
        Returns:
            Adjusted rotated piece if wall kick succeeds, otherwise original piece
        """
        # Determine which wall kick data to use (I piece has different rules)
        if original_piece.type == TetrominoType.I:
            kick_data = TetrominoManager.I_WALL_KICK_DATA
        else:
            kick_data = TetrominoManager.WALL_KICK_DATA
        
        # Get the rotation transition key
        rotation_key = (original_piece.rotation, rotated_piece.rotation)
        
        # O piece doesn't need wall kicks (it's a square)
        if original_piece.type == TetrominoType.O:
            return rotated_piece if TetrominoManager.is_valid_position(rotated_piece, board) else original_piece
        
        # Get wall kick offsets for this rotation
        if rotation_key not in kick_data:
            return original_piece
        
        kick_offsets = kick_data[rotation_key]
        
        # Try each wall kick offset
        for row_offset, col_offset in kick_offsets:
            test_piece = Tetromino(
                tetromino_type=rotated_piece.type,
                row=rotated_piece.row + row_offset,
                col=rotated_piece.col + col_offset,
                rotation=rotated_piece.rotation
            )
            
            if TetrominoManager.is_valid_position(test_piece, board):
                return test_piece
        
        # No valid wall kick found, return original piece
        return original_piece
