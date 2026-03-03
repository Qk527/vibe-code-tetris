# Tetris Game

A full-stack Tetris game implementation with a React TypeScript frontend and Python FastAPI backend. The system uses WebSocket communication for real-time state synchronization.

## System Requirements

- **Python**: 3.8 or higher
- **Node.js**: 16 or higher

## Project Structure

```
tetris-game/
├── backend/          # Python FastAPI backend
│   ├── game/         # Game logic modules
│   ├── models/       # Data models
│   ├── tests/        # Backend tests
│   ├── venv/         # Python virtual environment
│   ├── main.py       # FastAPI application entry point
│   └── requirements.txt
├── frontend/         # React TypeScript frontend
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── hooks/       # Custom React hooks
│   │   ├── types/       # TypeScript type definitions
│   │   └── utils/       # Utility functions
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create and activate a virtual environment:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Unix/MacOS:**
```bash
python -m venv venv
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Start the backend server:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The WebSocket server will be available at `ws://localhost:8000/ws`

## Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies (already done during project creation):
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:5173`

## Running the Complete Application

1. Start the backend server in one terminal:
```bash
cd backend
venv\Scripts\activate  # On Windows
# source venv/bin/activate  # On Unix/MacOS
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

2. Start the frontend development server in another terminal:
```bash
cd frontend
npm run dev
```

3. Open your browser and navigate to `http://localhost:5173`

## Game Controls

- **Arrow Left**: Move piece left
- **Arrow Right**: Move piece right
- **Arrow Down**: Move piece down (soft drop)
- **Arrow Up**: Rotate piece clockwise
- **Space**: Hard drop (instant drop to bottom)
- **P**: Pause/unpause game

## Architecture

The application follows a client-server architecture:

- **Frontend (UI_Client)**: React application that renders the game interface, captures user input, and displays game state
- **Backend (Game_Engine)**: Python server that manages game logic, state management, rule enforcement, and state broadcasting
- **Communication**: WebSocket-based bidirectional communication for real-time state synchronization

All game logic is authoritative on the backend to ensure consistency and prevent cheating.

## Development

### Backend Development

The backend uses:
- FastAPI for HTTP and WebSocket server
- Pydantic for data validation and serialization
- asyncio for asynchronous game loop management
- uvicorn as ASGI server

### Frontend Development

The frontend uses:
- React 18+ with functional components and hooks
- TypeScript for type safety
- WebSocket API for real-time communication
- CSS3 for styling
- Vite for development and build tooling

## Troubleshooting

### Backend Issues

- **Port already in use**: Change the port in the uvicorn command: `--port 8001`
- **Module not found**: Ensure virtual environment is activated and dependencies are installed

### Frontend Issues

- **Port already in use**: Vite will automatically try the next available port
- **WebSocket connection failed**: Ensure the backend server is running on port 8000

### Connection Issues

- **Cannot connect to backend**: Verify the backend is running and accessible at `http://localhost:8000`
- **CORS errors**: The backend should be configured with appropriate CORS middleware

## License

This project is for educational purposes.
