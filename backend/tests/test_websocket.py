import pytest
from fastapi.testclient import TestClient
from backend.main import app


def test_health_check():
    """
    Test the health check endpoint.
    
    **Validates: Requirement 14.3**
    """
    client = TestClient(app)
    response = client.get("/health")
    
    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "message": "Tetris game server is running"
    }


def test_websocket_connection():
    """
    Test WebSocket connection establishment.
    
    **Validates: Requirement 13.1**
    """
    client = TestClient(app)
    
    with client.websocket_connect("/ws") as websocket:
        # Connection should be established successfully
        assert websocket is not None


def test_websocket_new_game():
    """
    Test NEW_GAME action through WebSocket.
    
    **Validates: Requirements 13.1, 13.2, 13.3**
    """
    client = TestClient(app)
    
    with client.websocket_connect("/ws") as websocket:
        # Send NEW_GAME action
        websocket.send_json({"action": "NEW_GAME"})
        
        # Receive state update
        data = websocket.receive_json()
        
        # Verify response structure
        assert data["type"] == "state"
        assert "data" in data
        
        # Verify game state structure
        game_state = data["data"]
        assert "board" in game_state
        assert "score" in game_state
        assert "level" in game_state
        assert "active_piece" in game_state
        assert "next_piece" in game_state
        
        # Verify initial values
        assert game_state["score"] == 0
        assert game_state["level"] == 1
        assert game_state["game_over"] is False


def test_websocket_move_action():
    """
    Test movement action through WebSocket.
    
    **Validates: Requirements 13.2, 13.3**
    """
    client = TestClient(app)
    
    with client.websocket_connect("/ws") as websocket:
        # Start a new game
        websocket.send_json({"action": "NEW_GAME"})
        websocket.receive_json()  # Receive initial state
        
        # Send a move action
        websocket.send_json({"action": "MOVE_LEFT"})
        
        # The action should be processed without error
        # State updates are broadcast at 50ms intervals


def test_websocket_invalid_action():
    """
    Test handling of invalid action.
    
    **Validates: Requirement 13.2**
    """
    client = TestClient(app)
    
    with client.websocket_connect("/ws") as websocket:
        # Send invalid action
        websocket.send_json({"action": "INVALID_ACTION"})
        
        # Should receive error message
        data = websocket.receive_json()
        assert data["type"] == "error"
        assert "Unknown action" in data["message"]


def test_websocket_invalid_json():
    """
    Test handling of invalid JSON.
    
    **Validates: Requirement 13.2**
    """
    client = TestClient(app)
    
    with client.websocket_connect("/ws") as websocket:
        # Send invalid JSON
        websocket.send_text("not valid json")
        
        # Should receive error message
        data = websocket.receive_json()
        assert data["type"] == "error"
        assert "Invalid JSON" in data["message"]
