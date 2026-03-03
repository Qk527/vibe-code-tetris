import React from 'react';
import type { Tetromino } from '../types/game';
import './NextPiecePreview.css';

interface NextPiecePreviewProps {
  nextPiece: Tetromino | null;
}

/**
 * NextPiecePreview component displays a preview of the next tetromino.
 * Renders a 4x4 grid with the piece centered within it.
 * 
 * Requirements: 11.2, 11.3
 */
const NextPiecePreview: React.FC<NextPiecePreviewProps> = ({ nextPiece }) => {
  // Create a 4x4 preview grid
  const previewGrid: number[][] = Array(4).fill(null).map(() => Array(4).fill(0));

  // If there's a next piece, center it in the preview grid
  if (nextPiece) {
    // Calculate the bounding box of the piece to center it
    const blocks = nextPiece.blocks;
    
    if (blocks.length > 0) {
      const minRow = Math.min(...blocks.map(([r]) => r));
      const maxRow = Math.max(...blocks.map(([r]) => r));
      const minCol = Math.min(...blocks.map(([, c]) => c));
      const maxCol = Math.max(...blocks.map(([, c]) => c));
      
      const pieceHeight = maxRow - minRow + 1;
      const pieceWidth = maxCol - minCol + 1;
      
      // Calculate offset to center the piece in the 4x4 grid
      const rowOffset = Math.floor((4 - pieceHeight) / 2) - minRow;
      const colOffset = Math.floor((4 - pieceWidth) / 2) - minCol;
      
      // Place the piece blocks in the preview grid
      blocks.forEach(([row, col]) => {
        const previewRow = row + rowOffset;
        const previewCol = col + colOffset;
        
        if (previewRow >= 0 && previewRow < 4 && previewCol >= 0 && previewCol < 4) {
          previewGrid[previewRow][previewCol] = nextPiece.color;
        }
      });
    }
  }

  return (
    <div className="next-piece-preview-container">
      <h3 className="preview-title">Next Piece</h3>
      <div className="next-piece-preview">
        {previewGrid.map((row, rowIndex) => (
          row.map((cell, colIndex) => (
            <div
              key={`${rowIndex}-${colIndex}`}
              className={`preview-cell ${cell > 0 ? `color-${cell}` : 'empty'}`}
            />
          ))
        ))}
      </div>
    </div>
  );
};

export default NextPiecePreview;
