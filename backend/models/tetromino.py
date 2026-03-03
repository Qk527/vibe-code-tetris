from typing import List, Tuple
from enum import Enum


class TetrominoType(Enum):
    """Enum representing the 7 standard Tetromino types."""
    I = 1
    O = 2
    T = 3
    S = 4
    Z = 5
    J = 6
    L = 7


# Shape matrices for each tetromino type at rotation state 0
# Each shape is represented as a list of (row, col) offsets from the center position
TETROMINO_SHAPES = {
    TetrominoType.I: [
        [(0, -1), (0, 0), (0, 1), (0, 2)],  # Rotation 0: Horizontal
        [(-1, 1), (0, 1), (1, 1), (2, 1)],  # Rotation 1: Vertical
        [(1, -1), (1, 0), (1, 1), (1, 2)],  # Rotation 2: Horizontal
        [(-1, 0), (0, 0), (1, 0), (2, 0)],  # Rotation 3: Vertical
    ],
    TetrominoType.O: [
        [(0, 0), (0, 1), (1, 0), (1, 1)],  # Rotation 0: Square (all rotations same)
        [(0, 0), (0, 1), (1, 0), (1, 1)],  # Rotation 1
        [(0, 0), (0, 1), (1, 0), (1, 1)],  # Rotation 2
        [(0, 0), (0, 1), (1, 0), (1, 1)],  # Rotation 3
    ],
    TetrominoType.T: [
        [(0, -1), (0, 0), (0, 1), (1, 0)],  # Rotation 0: T pointing up
        [(0, 0), (1, 0), (1, 1), (2, 0)],   # Rotation 1: T pointing right
        [(0, 0), (1, -1), (1, 0), (1, 1)],  # Rotation 2: T pointing down
        [(0, 0), (1, -1), (1, 0), (2, 0)],  # Rotation 3: T pointing left
    ],
    TetrominoType.S: [
        [(0, 0), (0, 1), (1, -1), (1, 0)],  # Rotation 0
        [(0, 0), (1, 0), (1, 1), (2, 1)],   # Rotation 1
        [(1, 0), (1, 1), (2, -1), (2, 0)],  # Rotation 2
        [(0, -1), (1, -1), (1, 0), (2, 0)], # Rotation 3
    ],
    TetrominoType.Z: [
        [(0, -1), (0, 0), (1, 0), (1, 1)],  # Rotation 0
        [(0, 1), (1, 0), (1, 1), (2, 0)],   # Rotation 1
        [(1, -1), (1, 0), (2, 0), (2, 1)],  # Rotation 2
        [(0, 0), (1, -1), (1, 0), (2, -1)], # Rotation 3
    ],
    TetrominoType.J: [
        [(0, -1), (1, -1), (1, 0), (1, 1)],  # Rotation 0: J pointing up
        [(0, 0), (0, 1), (1, 0), (2, 0)],    # Rotation 1: J pointing right
        [(0, -1), (0, 0), (0, 1), (1, 1)],   # Rotation 2: J pointing down
        [(0, 0), (1, 0), (2, -1), (2, 0)],   # Rotation 3: J pointing left
    ],
    TetrominoType.L: [
        [(0, 1), (1, -1), (1, 0), (1, 1)],  # Rotation 0: L pointing up
        [(0, 0), (1, 0), (2, 0), (2, 1)],   # Rotation 1: L pointing right
        [(0, -1), (0, 0), (0, 1), (1, -1)], # Rotation 2: L pointing down
        [(0, -1), (0, 0), (1, 0), (2, 0)],  # Rotation 3: L pointing left
    ],
}


class Tetromino:
    """
    Represents a Tetromino piece with type, rotation, position, and color.
    
    Attributes:
        type: The tetromino type (I, O, T, S, Z, J, L)
        rotation: Current rotation state (0-3)
        row: Row position of the tetromino center
        col: Column position of the tetromino center
        color: Color code (1-7) corresponding to the tetromino type
    """
    
    def __init__(
        self,
        tetromino_type: TetrominoType,
        row: int = 0,
        col: int = 4,
        rotation: int = 0
    ):
        """
        Initialize a Tetromino.
        
        Args:
            tetromino_type: The type of tetromino
            row: Initial row position (default 0 for spawn at top)
            col: Initial column position (default 4 for center of 10-wide board)
            rotation: Initial rotation state (default 0)
        """
        self.type = tetromino_type
        self.rotation = rotation % 4  # Ensure rotation is 0-3
        self.row = row
        self.col = col
        self.color = tetromino_type.value  # Color code matches type value (1-7)
    
    def get_blocks(self) -> List[Tuple[int, int]]:
        """
        Get the absolute positions of all blocks in this tetromino.
        
        Returns:
            List of (row, col) tuples representing block positions
        """
        shape = TETROMINO_SHAPES[self.type][self.rotation]
        return [(self.row + dr, self.col + dc) for dr, dc in shape]
    
    def rotate_clockwise(self) -> 'Tetromino':
        """
        Create a new Tetromino rotated 90 degrees clockwise.
        
        Returns:
            New Tetromino instance with incremented rotation
        """
        return Tetromino(
            tetromino_type=self.type,
            row=self.row,
            col=self.col,
            rotation=(self.rotation + 1) % 4
        )
    
    def move(self, row_delta: int, col_delta: int) -> 'Tetromino':
        """
        Create a new Tetromino moved by the specified deltas.
        
        Args:
            row_delta: Change in row position
            col_delta: Change in column position
        
        Returns:
            New Tetromino instance at the new position
        """
        return Tetromino(
            tetromino_type=self.type,
            row=self.row + row_delta,
            col=self.col + col_delta,
            rotation=self.rotation
        )
    
    def to_dict(self) -> dict:
        """
        Serialize the Tetromino to a dictionary.
        
        Returns:
            Dictionary representation of the Tetromino
        """
        return {
            "type": self.type.name,
            "rotation": self.rotation,
            "row": self.row,
            "col": self.col,
            "color": self.color,
            "blocks": self.get_blocks()
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Tetromino':
        """
        Deserialize a Tetromino from a dictionary.
        
        Args:
            data: Dictionary containing tetromino data
        
        Returns:
            Tetromino instance
        """
        return cls(
            tetromino_type=TetrominoType[data["type"]],
            row=data["row"],
            col=data["col"],
            rotation=data["rotation"]
        )
