import React from 'react';
import type { GameAction } from '../types/game';
import './GameControls.css';

interface GameControlsProps {
  /** Callback to send actions to the backend */
  onAction: (action: GameAction) => void;
  /** Whether the game is currently paused */
  isPaused: boolean;
  /** Whether the game is over */
  isGameOver: boolean;
}

/**
 * GameControls component displays control instructions and action buttons.
 * Provides buttons for starting a new game and pausing/resuming gameplay.
 */
const GameControls: React.FC<GameControlsProps> = ({ onAction, isPaused, isGameOver }) => {
  const handleNewGame = () => {
    onAction('NEW_GAME');
  };

  const handleTogglePause = () => {
    if (!isGameOver) {
      onAction('TOGGLE_PAUSE');
    }
  };

  return (
    <div className="game-controls">
      <div className="controls-section">
        <h3>Controls</h3>
        <div className="control-instructions">
          <div className="control-item">
            <span className="control-key">←</span>
            <span className="control-label">Move Left</span>
          </div>
          <div className="control-item">
            <span className="control-key">→</span>
            <span className="control-label">Move Right</span>
          </div>
          <div className="control-item">
            <span className="control-key">↓</span>
            <span className="control-label">Move Down</span>
          </div>
          <div className="control-item">
            <span className="control-key">↑</span>
            <span className="control-label">Rotate</span>
          </div>
          <div className="control-item">
            <span className="control-key">Space</span>
            <span className="control-label">Hard Drop</span>
          </div>
          <div className="control-item">
            <span className="control-key">P</span>
            <span className="control-label">Pause</span>
          </div>
        </div>
      </div>

      <div className="controls-section">
        <h3>Actions</h3>
        <div className="action-buttons">
          <button 
            className="action-button new-game-button" 
            onClick={handleNewGame}
          >
            New Game
          </button>
          <button 
            className="action-button pause-button" 
            onClick={handleTogglePause}
            disabled={isGameOver}
          >
            {isPaused ? 'Resume' : 'Pause'}
          </button>
        </div>
      </div>

      {isPaused && !isGameOver && (
        <div className="pause-indicator">
          <div className="pause-message">PAUSED</div>
        </div>
      )}
    </div>
  );
};

export default GameControls;
