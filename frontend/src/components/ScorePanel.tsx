import React from 'react';
import './ScorePanel.css';

interface ScorePanelProps {
  score: number;
  level: number;
  linesCleared: number;
}

/**
 * ScorePanel component displays the current score, level, and lines cleared.
 * Updates reactively when props change (React handles this automatically).
 * 
 * Requirements: 9.1, 9.2, 9.3, 9.4, 7.3
 */
const ScorePanel: React.FC<ScorePanelProps> = ({ score, level, linesCleared }) => {
  return (
    <div className="score-panel">
      <div className="score-item">
        <div className="score-label">Score</div>
        <div className="score-value">{score}</div>
      </div>
      
      <div className="score-item">
        <div className="score-label">Level</div>
        <div className="score-value">{level}</div>
      </div>
      
      <div className="score-item">
        <div className="score-label">Lines</div>
        <div className="score-value">{linesCleared}</div>
      </div>
    </div>
  );
};

export default ScorePanel;
