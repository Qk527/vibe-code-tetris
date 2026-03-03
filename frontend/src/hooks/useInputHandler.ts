import { useEffect } from "react";
import type { GameAction } from "../types/game";

/**
 * Custom hook for handling keyboard input and mapping to game actions.
 * 
 * @param sendAction - Callback function to send game actions to the backend
 * @param enabled - Flag to enable/disable input handling (disabled when paused or game over)
 */
export const useInputHandler = (
  sendAction: (action: GameAction) => void,
  enabled: boolean
) => {
  useEffect(() => {
    // Don't attach event listener if input is disabled
    if (!enabled) {
      return;
    }

    const handleKeyDown = (event: KeyboardEvent) => {
      // Map keyboard events to game actions
      const keyActionMap: Record<string, GameAction> = {
        ArrowLeft: "MOVE_LEFT",
        ArrowRight: "MOVE_RIGHT",
        ArrowDown: "MOVE_DOWN",
        ArrowUp: "ROTATE_CLOCKWISE",
        " ": "HARD_DROP", // Space key
        p: "TOGGLE_PAUSE",
        P: "TOGGLE_PAUSE",
      };

      const action = keyActionMap[event.key];

      if (action) {
        // Prevent default browser behavior for arrow keys and space
        event.preventDefault();
        sendAction(action);
      }
    };

    // Attach event listener
    window.addEventListener("keydown", handleKeyDown);

    // Cleanup: remove event listener when component unmounts or dependencies change
    return () => {
      window.removeEventListener("keydown", handleKeyDown);
    };
  }, [sendAction, enabled]);
};
