from typing import List, Optional
from pydantic import BaseModel, Field
from .tetromino import Tetromino


class GameState(BaseModel):
    """
    Pydantic model representing the complete game state.
    
    This model is used for data validation and serialization for WebSocket transmission.
    
    Attributes:
        board: 20x10 grid where 0 = empty, 1-7 = locked tetromino blocks with color codes
        active_piece: The currently falling tetromino that the player controls
        next_piece: The next tetromino that will spawn after the active piece locks
        score: Current score accumulated from line clears
        level: Current difficulty level (affects descent speed)
        lines_cleared: Total number of lines cleared in this game session
        game_over: Flag indicating if the game has ended
        paused: Flag indicating if the game is currently paused
    """
    
    board: List[List[int]] = Field(
        description="20x10 grid representing the game board"
    )
    active_piece: Optional[dict] = Field(
        default=None,
        description="Currently falling tetromino"
    )
    next_piece: Optional[dict] = Field(
        default=None,
        description="Next tetromino to spawn"
    )
    score: int = Field(
        default=0,
        ge=0,
        description="Current score"
    )
    level: int = Field(
        default=1,
        ge=1,
        description="Current level"
    )
    lines_cleared: int = Field(
        default=0,
        ge=0,
        description="Total lines cleared"
    )
    game_over: bool = Field(
        default=False,
        description="Game over flag"
    )
    paused: bool = Field(
        default=False,
        description="Pause state flag"
    )
    
    class Config:
        """Pydantic configuration."""
        arbitrary_types_allowed = True
    
    def to_dict(self) -> dict:
        """
        Serialize the GameState to a dictionary for WebSocket transmission.
        
        Returns:
            Dictionary representation of the game state
        """
        return {
            "board": self.board,
            "active_piece": self.active_piece,
            "next_piece": self.next_piece,
            "score": self.score,
            "level": self.level,
            "lines_cleared": self.lines_cleared,
            "game_over": self.game_over,
            "paused": self.paused
        }
    
    @classmethod
    def create_initial_state(
        cls,
        active_piece: Optional[Tetromino] = None,
        next_piece: Optional[Tetromino] = None
    ) -> 'GameState':
        """
        Create a new GameState with initial values for a new game.
        
        Args:
            active_piece: The first tetromino to spawn (optional)
            next_piece: The next tetromino after the first (optional)
        
        Returns:
            GameState instance with empty board and initial values
        """
        # Create empty 20x10 board
        board = [[0 for _ in range(10)] for _ in range(20)]
        
        return cls(
            board=board,
            active_piece=active_piece.to_dict() if active_piece else None,
            next_piece=next_piece.to_dict() if next_piece else None,
            score=0,
            level=1,
            lines_cleared=0,
            game_over=False,
            paused=False
        )
