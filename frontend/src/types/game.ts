/**
 * Type definitions for the Tetris game frontend.
 * These types match the backend models for proper serialization/deserialization.
 */

/**
 * Tetromino type values.
 * Matches backend TetrominoType enum.
 */
export type TetrominoType = "I" | "O" | "T" | "S" | "Z" | "J" | "L";

/**
 * Interface representing a Tetromino piece.
 * Matches backend Tetromino model.
 */
export interface Tetromino {
  /** The tetromino type (I, O, T, S, Z, J, L) */
  type: TetrominoType;
  /** Current rotation state (0-3) */
  rotation: number;
  /** Row position of the tetromino center */
  row: number;
  /** Column position of the tetromino center */
  col: number;
  /** Color code (1-7) corresponding to the tetromino type */
  color: number;
  /** Absolute positions of all blocks in this tetromino */
  blocks: [number, number][];
}

/**
 * Interface representing the complete game state.
 * Matches backend GameState model.
 */
export interface GameState {
  /** 20x10 grid where 0 = empty, 1-7 = locked tetromino blocks with color codes */
  board: number[][];
  /** The currently falling tetromino that the player controls */
  active_piece: Tetromino | null;
  /** The next tetromino that will spawn after the active piece locks */
  next_piece: Tetromino | null;
  /** Current score accumulated from line clears */
  score: number;
  /** Current difficulty level (affects descent speed) */
  level: number;
  /** Total number of lines cleared in this game session */
  lines_cleared: number;
  /** Flag indicating if the game has ended */
  game_over: boolean;
  /** Flag indicating if the game is currently paused */
  paused: boolean;
}

/**
 * Player action types that can be sent to the backend.
 * These actions are processed by the GameController.
 */
export type GameAction =
  | "MOVE_LEFT"
  | "MOVE_RIGHT"
  | "MOVE_DOWN"
  | "ROTATE_CLOCKWISE"
  | "HARD_DROP"
  | "TOGGLE_PAUSE"
  | "NEW_GAME";

/**
 * WebSocket connection status values.
 * Used by the WebSocket client hook to track connection state.
 */
export type ConnectionStatus =
  | "CONNECTING"
  | "CONNECTED"
  | "DISCONNECTED"
  | "ERROR";
