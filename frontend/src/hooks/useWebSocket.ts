import { useState, useEffect, useRef, useCallback } from "react";
import type { GameState, GameAction, ConnectionStatus } from "../types/game";

/**
 * WebSocket hook return type
 */
interface UseWebSocketReturn {
  /** Current game state received from the backend */
  gameState: GameState | null;
  /** Function to send player actions to the backend */
  sendAction: (action: GameAction) => void;
  /** Current WebSocket connection status */
  connectionStatus: ConnectionStatus;
  /** Error message if connection fails */
  error: string | null;
}

/**
 * Custom hook for managing WebSocket connection to the Tetris game backend.
 * 
 * Handles:
 * - Establishing and maintaining WebSocket connection
 * - Sending player actions to the backend
 * - Receiving and parsing game state updates
 * - Connection error handling and status tracking
 * - Automatic reconnection attempts
 * 
 * @param url - WebSocket server URL (e.g., "ws://localhost:8000/ws")
 * @returns Object containing gameState, sendAction function, connectionStatus, and error
 */
export function useWebSocket(url: string): UseWebSocketReturn {
  const [gameState, setGameState] = useState<GameState | null>(null);
  const [connectionStatus, setConnectionStatus] = useState<ConnectionStatus>("CONNECTING");
  const [error, setError] = useState<string | null>(null);
  
  const wsRef = useRef<WebSocket | null>(null);
  const reconnectTimeoutRef = useRef<number | null>(null);
  const reconnectAttemptsRef = useRef<number>(0);
  
  const MAX_RECONNECT_ATTEMPTS = 5;
  const RECONNECT_DELAY = 2000; // 2 seconds

  /**
   * Establishes WebSocket connection to the backend
   */
  const connectRef = useRef<(() => void) | undefined>(undefined);
  
  const connect = useCallback(() => {
    try {
      setConnectionStatus("CONNECTING");
      setError(null);
      
      const ws = new WebSocket(url);
      wsRef.current = ws;

      ws.onopen = () => {
        console.log("WebSocket connected");
        setConnectionStatus("CONNECTED");
        setError(null);
        reconnectAttemptsRef.current = 0;
      };

      ws.onmessage = (event) => {
        try {
          const data = JSON.parse(event.data);
          
          // Handle game state updates
          if (data.type === "state_update" || data.board) {
            setGameState(data);
          }
        } catch (err) {
          console.error("Failed to parse WebSocket message:", err);
          setError("Failed to parse server message");
        }
      };

      ws.onerror = (event) => {
        console.error("WebSocket error:", event);
        setConnectionStatus("ERROR");
        setError("Connection error occurred");
      };

      ws.onclose = (event) => {
        console.log("WebSocket closed:", event.code, event.reason);
        setConnectionStatus("DISCONNECTED");
        wsRef.current = null;

        // Attempt reconnection if not a normal closure and under max attempts
        if (event.code !== 1000 && reconnectAttemptsRef.current < MAX_RECONNECT_ATTEMPTS) {
          reconnectAttemptsRef.current += 1;
          setError(`Connection lost. Reconnecting... (Attempt ${reconnectAttemptsRef.current}/${MAX_RECONNECT_ATTEMPTS})`);
          
          reconnectTimeoutRef.current = window.setTimeout(() => {
            connectRef.current?.();
          }, RECONNECT_DELAY);
        } else if (reconnectAttemptsRef.current >= MAX_RECONNECT_ATTEMPTS) {
          setError("Failed to reconnect after multiple attempts. Please refresh the page.");
        }
      };
    } catch (err) {
      console.error("Failed to create WebSocket connection:", err);
      setConnectionStatus("ERROR");
      setError("Failed to establish connection");
    }
  }, [url]);
  
  // Update the ref whenever connect changes
  useEffect(() => {
    connectRef.current = connect;
  }, [connect]);

  /**
   * Sends a player action to the backend via WebSocket
   * 
   * @param action - The game action to send (e.g., "MOVE_LEFT", "ROTATE_CLOCKWISE")
   */
  const sendAction = useCallback((action: GameAction) => {
    if (wsRef.current && wsRef.current.readyState === WebSocket.OPEN) {
      try {
        const message = JSON.stringify({ action });
        wsRef.current.send(message);
      } catch (err) {
        console.error("Failed to send action:", err);
        setError("Failed to send action to server");
      }
    } else {
      console.warn("WebSocket is not connected. Cannot send action:", action);
      setError("Not connected to server");
    }
  }, []);

  // Establish connection on mount
  useEffect(() => {
    // eslint-disable-next-line react-hooks/set-state-in-effect
    connect();

    // Cleanup on unmount
    return () => {
      if (reconnectTimeoutRef.current) {
        clearTimeout(reconnectTimeoutRef.current);
      }
      if (wsRef.current) {
        wsRef.current.close(1000, "Component unmounting");
      }
    };
  }, [connect]);

  return {
    gameState,
    sendAction,
    connectionStatus,
    error,
  };
}
