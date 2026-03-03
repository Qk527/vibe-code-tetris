# Tetris Game Backend

Python FastAPI backend for the Tetris game.

## Requirements

- Python 3.8 or higher

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
- Windows: `venv\Scripts\activate`
- Unix/MacOS: `source venv/bin/activate`

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Server

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The WebSocket server will be available at `ws://localhost:8000/ws`
