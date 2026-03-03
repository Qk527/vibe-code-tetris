import React from 'react';
import type { Tetromino } from '../types/game';
import './GameBoard.css';

interface GameBoardProps {
  board: number[][];
  activePiece: Tetromino | null;
  gameOver: boolean;
}

/**
 * GameBoard component renders the 20x10 Tetris game grid.
 * Displays locked blocks and overlays the active falling piece.
 * 
 * Requirements: 10.1, 10.2, 10.3, 10.4, 10.5
 */
const GameBoard: React.FC<GameBoardProps> = ({ board, activePiece, gameOver }) => {
  // Create a copy of the board to overlay the active piece
  const displayBoard = board.map(row => [...row]);

  // Overlay active piece on the display board
  if (activePiece && !gameOver) {
    activePiece.blocks.forEach(([row, col]) => {
      if (row >= 0 && row < 20 && col >= 0 && col < 10) {
        displayBoard[row][col] = activePiece.color;
      }
    });
  }

  return (
    <div className="game-board-container">
      <div className="game-board">
        {displayBoard.map((row, rowIndex) => (
          row.map((cell, colIndex) => (
            <div
              key={`${rowIndex}-${colIndex}`}
              className={`cell ${cell > 0 ? `color-${cell}` : 'empty'}`}
            />
          ))
        ))}
      </div>
      {gameOver && (
        <div className="game-over-overlay">
          <div className="game-over-message">GAME OVER</div>
        </div>
      )}
    </div>
  );
};

export default GameBoard;
