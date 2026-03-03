import { useEffect } from 'react';
import { useWebSocket } from './hooks/useWebSocket';
import { useInputHandler } from './hooks/useInputHandler';
import GameBoard from './components/GameBoard';
import NextPiecePreview from './components/NextPiecePreview';
import ScorePanel from './components/ScorePanel';
import GameControls from './components/GameControls';
import './App.css';

/**
 * Main App component for the Tetris game.
 * 
 * Responsibilities:
 * - Manages WebSocket connection to the backend
 * - Captures keyboard input via useInputHandler hook
 * - Renders all game components with current state
 * - Displays connection status and error messages
 * - Handles game over state display
 * - Sends NEW_GAME action on initial load
 * 
 * Requirements: 13.1, 13.2, 13.3, 13.5, 8.4, 12.4
 */
function App() {
  // WebSocket connection to backend
  const WS_URL = 'ws://localhost:8000/ws';
  const { gameState, sendAction, connectionStatus, error } = useWebSocket(WS_URL);

  // Enable input handling when connected and game is not over
  const inputEnabled = connectionStatus === 'CONNECTED' && 
                       gameState !== null && 
                       !gameState.game_over &&
                       !gameState.paused;

  // Keyboard input handler
  useInputHandler(sendAction, inputEnabled);

  // Send NEW_GAME action on initial load when connected
  useEffect(() => {
    if (connectionStatus === 'CONNECTED') {
      sendAction('NEW_GAME');
    }
  }, [connectionStatus, sendAction]);

  // Render connection status while connecting or disconnected
  if (connectionStatus === 'CONNECTING') {
    return (
      <div className="app">
        <div className="connection-status connecting">
          <div className="status-message">Connecting to game server...</div>
        </div>
      </div>
    );
  }

  if (connectionStatus === 'DISCONNECTED' || connectionStatus === 'ERROR') {
    return (
      <div className="app">
        <div className="connection-status error">
          <div className="status-message">
            {error || 'Disconnected from game server'}
          </div>
          <div className="status-hint">
            Please ensure the backend server is running on port 8000
          </div>
        </div>
      </div>
    );
  }

  // Wait for initial game state
  if (!gameState) {
    return (
      <div className="app">
        <div className="connection-status connecting">
          <div className="status-message">Loading game...</div>
        </div>
      </div>
    );
  }

  return (
    <div className="app">
      <header className="app-header">
        <h1>Tetris</h1>
        <div className={`connection-indicator ${connectionStatus.toLowerCase()}`}>
          <span className="status-dot"></span>
          <span className="status-text">{connectionStatus}</span>
        </div>
      </header>

      {error && (
        <div className="error-banner">
          <span className="error-icon">⚠</span>
          <span className="error-text">{error}</span>
        </div>
      )}

      <main className="game-container">
        <div className="left-panel">
          <ScorePanel 
            score={gameState.score}
            level={gameState.level}
            linesCleared={gameState.lines_cleared}
          />
          <NextPiecePreview nextPiece={gameState.next_piece} />
        </div>

        <div className="center-panel">
          <GameBoard 
            board={gameState.board}
            activePiece={gameState.active_piece}
            gameOver={gameState.game_over}
          />
        </div>

        <div className="right-panel">
          <GameControls 
            onAction={sendAction}
            isPaused={gameState.paused}
            isGameOver={gameState.game_over}
          />
        </div>
      </main>

      {gameState.game_over && (
        <div className="game-over-banner">
          <div className="game-over-content">
            <h2>Game Over!</h2>
            <p className="final-score">Final Score: {gameState.score}</p>
            <p className="final-stats">
              Level {gameState.level} • {gameState.lines_cleared} Lines
            </p>
            <button 
              className="new-game-button-large"
              onClick={() => sendAction('NEW_GAME')}
            >
              Play Again
            </button>
          </div>
        </div>
      )}
    </div>
  );
}

export default App;
