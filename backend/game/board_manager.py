from typing import List, Tuple
from models.tetromino import Tetromino


class BoardManager:
    """
    Manages game board operations including piece locking, line clearing, and game over detection.
    
    The board is represented as a 20x10 grid where:
    - 0 represents an empty cell
    - 1-7 represent locked tetromino blocks with their color codes
    """
    
    BOARD_HEIGHT = 20
    BOARD_WIDTH = 10
    
    @staticmethod
    def create_empty_board() -> List[List[int]]:
        """
        Create an empty game board.
        
        Returns:
            20x10 grid initialized with zeros
        """
        return [[0 for _ in range(BoardManager.BOARD_WIDTH)] 
                for _ in range(BoardManager.BOARD_HEIGHT)]
    
    @staticmethod
    def lock_piece(board: List[List[int]], piece: Tetromino) -> List[List[int]]:
        """
        Add tetromino blocks to the board, converting the active piece to locked blocks.
        
        Args:
            board: Current game board state
            piece: Tetromino to lock onto the board
        
        Returns:
            Updated board with the piece locked in place
        """
        # Create a copy of the board to avoid mutating the original
        new_board = [row[:] for row in board]
        
        # Get all block positions for the tetromino
        blocks = piece.get_blocks()
        
        # Add each block to the board with the piece's color
        for row, col in blocks:
            if 0 <= row < BoardManager.BOARD_HEIGHT and 0 <= col < BoardManager.BOARD_WIDTH:
                new_board[row][col] = piece.color
        
        return new_board
    
    @staticmethod
    def check_lines(board: List[List[int]]) -> List[int]:
        """
        Identify all completed rows (rows with no empty cells).
        
        Args:
            board: Current game board state
        
        Returns:
            List of row indices that are completely filled
        """
        completed_lines = []
        
        for row_idx in range(BoardManager.BOARD_HEIGHT):
            # A line is complete if all cells are non-zero
            if all(cell != 0 for cell in board[row_idx]):
                completed_lines.append(row_idx)
        
        return completed_lines
    
    @staticmethod
    def clear_lines(board: List[List[int]], lines: List[int]) -> List[List[int]]:
        """
        Remove completed rows and shift remaining rows down.
        
        Args:
            board: Current game board state
            lines: List of row indices to clear
        
        Returns:
            Updated board with lines removed and rows shifted down
        """
        if not lines:
            return board
        
        # Create a copy of the board
        new_board = [row[:] for row in board]
        
        # Sort lines in descending order to remove from bottom to top
        sorted_lines = sorted(lines, reverse=True)
        
        # Remove each completed line
        for line_idx in sorted_lines:
            del new_board[line_idx]
        
        # Add new empty rows at the top
        for _ in range(len(lines)):
            new_board.insert(0, [0 for _ in range(BoardManager.BOARD_WIDTH)])
        
        return new_board
    
    @staticmethod
    def is_game_over(board: List[List[int]], piece: Tetromino) -> bool:
        """
        Check if a newly spawned tetromino overlaps with existing locked blocks.
        
        This indicates that the board is full and the game is over.
        
        Args:
            board: Current game board state
            piece: Newly spawned tetromino to check
        
        Returns:
            True if the piece overlaps with locked blocks (game over), False otherwise
        """
        blocks = piece.get_blocks()
        
        for row, col in blocks:
            # Check if block is out of bounds
            if row < 0 or row >= BoardManager.BOARD_HEIGHT:
                return True
            if col < 0 or col >= BoardManager.BOARD_WIDTH:
                return True
            
            # Check if block overlaps with a locked block
            if board[row][col] != 0:
                return True
        
        return False
