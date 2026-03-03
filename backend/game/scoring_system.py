class ScoringSystem:
    """Manages scoring calculations and level progression for Tetris game."""
    
    # Scoring multipliers for line clears
    SCORE_MULTIPLIERS = {
        1: 100,   # Single line
        2: 300,   # Double lines
        3: 500,   # Triple lines
        4: 800    # Tetris (4 lines)
    }
    
    # Level progression constants
    LINES_PER_LEVEL = 10
    BASE_DESCENT_INTERVAL = 1000  # milliseconds
    DESCENT_DECREASE_PER_LEVEL = 100  # milliseconds
    MIN_DESCENT_INTERVAL = 100  # milliseconds
    
    @staticmethod
    def calculate_score(lines_cleared: int, level: int) -> int:
        """
        Calculate score based on number of lines cleared and current level.
        
        Args:
            lines_cleared: Number of lines cleared (1-4)
            level: Current game level
            
        Returns:
            Points awarded for the line clear
        """
        if lines_cleared < 1 or lines_cleared > 4:
            return 0
        
        base_score = ScoringSystem.SCORE_MULTIPLIERS.get(lines_cleared, 0)
        return base_score * level
    
    @staticmethod
    def calculate_level(total_lines: int) -> int:
        """
        Calculate current level based on total lines cleared.
        
        Args:
            total_lines: Total number of lines cleared in the game
            
        Returns:
            Current level (starts at 1)
        """
        return (total_lines // ScoringSystem.LINES_PER_LEVEL) + 1
    
    @staticmethod
    def get_descent_interval(level: int) -> int:
        """
        Calculate descent interval (time between automatic piece movements) based on level.
        
        Args:
            level: Current game level
            
        Returns:
            Descent interval in milliseconds
        """
        interval = ScoringSystem.BASE_DESCENT_INTERVAL - ((level - 1) * ScoringSystem.DESCENT_DECREASE_PER_LEVEL)
        return max(interval, ScoringSystem.MIN_DESCENT_INTERVAL)
