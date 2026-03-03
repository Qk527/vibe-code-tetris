from typing import List
from fastapi import WebSocket


class ConnectionManager:
    """
    Manages WebSocket connections for the Tetris game.
    
    Handles client connection registration, disconnection, and message broadcasting
    to all connected clients or individual clients.
    
    **Validates: Requirements 13.1, 13.3, 13.4**
    """
    
    def __init__(self):
        """Initialize the ConnectionManager with an empty list of active connections."""
        self.active_connections: List[WebSocket] = []
    
    async def connect(self, websocket: WebSocket):
        """
        Register a new WebSocket client connection.
        
        Accepts the WebSocket connection and adds it to the list of active connections.
        
        Args:
            websocket: The WebSocket connection to register
        
        **Validates: Requirement 13.1**
        """
        await websocket.accept()
        self.active_connections.append(websocket)
    
    def disconnect(self, websocket: WebSocket):
        """
        Remove a WebSocket client connection.
        
        Removes the WebSocket from the list of active connections when a client
        disconnects or encounters an error.
        
        Args:
            websocket: The WebSocket connection to remove
        
        **Validates: Requirement 13.3**
        """
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
    
    async def broadcast(self, message: dict):
        """
        Send a message to all connected clients.
        
        Broadcasts the game state or other messages to all active WebSocket connections.
        If a connection fails during broadcast, it is automatically removed from the
        active connections list.
        
        Args:
            message: Dictionary to send to all clients (will be JSON serialized)
        
        **Validates: Requirements 13.3, 13.4**
        """
        disconnected = []
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception:
                # Mark connection for removal if send fails
                disconnected.append(connection)
        
        # Remove failed connections
        for connection in disconnected:
            self.disconnect(connection)
    
    async def send_personal(self, message: dict, websocket: WebSocket):
        """
        Send a message to a specific client.
        
        Sends a message to an individual WebSocket connection, useful for
        client-specific responses or error messages.
        
        Args:
            message: Dictionary to send to the client (will be JSON serialized)
            websocket: The specific WebSocket connection to send to
        
        **Validates: Requirement 13.4**
        """
        try:
            await websocket.send_json(message)
        except Exception:
            # Remove connection if send fails
            self.disconnect(websocket)
