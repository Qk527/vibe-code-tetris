import asyncio
import json
from fastapi import WebSocket, WebSocketDisconnect
from websocket.connection_manager import ConnectionManager
from game.game_controller import GameController


class WebSocketHandler:
    """
    Handles WebSocket communication for the Tetris game.
    
    Manages the WebSocket endpoint, processes incoming actions, routes them to
    the GameController, and broadcasts state updates at regular intervals.
    
    **Validates: Requirements 13.1, 13.2, 13.3, 13.4, 13.5**
    """
    
    def __init__(self):
        """Initialize the WebSocketHandler with ConnectionManager and GameController."""
        self.manager = ConnectionManager()
        self.game_controller = GameController()
        self.broadcast_task = None
    
    async def handle_websocket(self, websocket: WebSocket):
        """
        Handle a WebSocket connection for the game.
        
        This method:
        1. Accepts the connection
        2. Listens for incoming action messages
        3. Routes actions to the GameController
        4. Handles disconnections gracefully
        
        Args:
            websocket: The WebSocket connection to handle
        
        **Validates: Requirements 13.1, 13.2, 13.3, 13.5**
        """
        # Connect the client
        await self.manager.connect(websocket)
        
        # Start broadcast task if not already running
        if self.broadcast_task is None or self.broadcast_task.done():
            self.broadcast_task = asyncio.create_task(self._broadcast_loop())
        
        try:
            # Send initial state if game is active
            if self.game_controller.game_state:
                await self.manager.send_personal(
                    self.game_controller.get_state(),
                    websocket
                )
            
            # Listen for incoming messages
            while True:
                # Receive message from client
                data = await websocket.receive_text()
                
                try:
                    # Parse the action message
                    message = json.loads(data)
                    action = message.get("action")
                    
                    if not action:
                        await self.manager.send_personal(
                            {"type": "error", "message": "No action specified"},
                            websocket
                        )
                        continue
                    
                    # Handle NEW_GAME action
                    if action == "NEW_GAME":
                        # Start a new game
                        self.game_controller.start_new_game()
                        
                        # Start the game loop
                        if self.game_controller.game_loop_task is None or self.game_controller.game_loop_task.done():
                            self.game_controller.game_loop_task = asyncio.create_task(
                                self.game_controller.game_loop()
                            )
                        
                        # Send immediate state update
                        await self.manager.broadcast(
                            self.game_controller.get_state()
                        )
                    
                    # Handle game actions (movement, rotation, etc.)
                    elif action in ["MOVE_LEFT", "MOVE_RIGHT", "MOVE_DOWN", "ROTATE", "HARD_DROP", "TOGGLE_PAUSE"]:
                        # Process the action through the game controller
                        self.game_controller.process_action(action)
                        
                        # State will be broadcast in the next broadcast cycle
                        # No need to send immediately for better performance
                    
                    else:
                        # Unknown action
                        await self.manager.send_personal(
                            {"type": "error", "message": f"Unknown action: {action}"},
                            websocket
                        )
                
                except json.JSONDecodeError:
                    await self.manager.send_personal(
                        {"type": "error", "message": "Invalid JSON"},
                        websocket
                    )
                except Exception as e:
                    await self.manager.send_personal(
                        {"type": "error", "message": f"Error processing action: {str(e)}"},
                        websocket
                    )
        
        except WebSocketDisconnect:
            # Handle client disconnection gracefully
            self.manager.disconnect(websocket)
        
        except Exception as e:
            # Handle any other errors and disconnect
            print(f"WebSocket error: {e}")
            self.manager.disconnect(websocket)
    
    async def _broadcast_loop(self):
        """
        Continuously broadcast game state updates at 50ms intervals.
        
        This loop runs independently and sends the current game state to all
        connected clients every 50 milliseconds during active gameplay.
        
        **Validates: Requirement 13.4**
        """
        while True:
            try:
                # Wait for 50ms
                await asyncio.sleep(0.05)  # 50ms = 0.05 seconds
                
                # Broadcast current state if game is active
                if self.game_controller.game_state:
                    await self.manager.broadcast(
                        self.game_controller.get_state()
                    )
            
            except asyncio.CancelledError:
                # Task was cancelled, exit gracefully
                break
            
            except Exception as e:
                # Log error but continue broadcasting
                print(f"Broadcast error: {e}")
                await asyncio.sleep(0.05)
