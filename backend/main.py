from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from websocket import WebSocketHandler


# Create FastAPI application
app = FastAPI(
    title="Tetris Game API",
    description="WebSocket-based Tetris game backend",
    version="1.0.0"
)

# Configure CORS middleware to allow frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize WebSocket handler
ws_handler = WebSocketHandler()


@app.get("/health")
async def health_check():
    """
    Health check endpoint.
    
    Returns a simple status message to verify the server is running.
    
    Returns:
        dict: Status message
    
    **Validates: Requirement 14.3**
    """
    return {"status": "ok", "message": "Tetris game server is running"}


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """
    WebSocket endpoint for game communication.
    
    Handles WebSocket connections for real-time game state synchronization.
    Clients connect to this endpoint to send actions and receive state updates.
    
    Args:
        websocket: The WebSocket connection
    
    **Validates: Requirements 13.1, 13.2, 13.3, 13.4, 13.5**
    """
    await ws_handler.handle_websocket(websocket)


if __name__ == "__main__":
    import uvicorn
    
    # Run the server with uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Enable auto-reload during development
        log_level="info"
    )

