# TRON Lightcycles

A pygame-based implementation of the classic TRON light cycle game. Control a motorcycle that leaves a light trail behind it, and try to make your opponent crash while avoiding obstacles and trails yourself.

## Features

- **Two Game Modes**: Play against another player or challenge the AI
- **Power-Ups**: Collect freeze and slow power-ups to gain an advantage
- **Dynamic Obstacles**: Random obstacles spawn each round to increase difficulty
- **TRON Aesthetic**: Glowing grid background with authentic TRON visual style
- **Dynamic Soundtrack**: Music changes based on game state (optional audio files)
- **Match System**: First player to 5 wins takes the match

## Requirements

- Python 3.13+
- pygame 2.6.1+
- uv (package manager)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd tron_lightcycles
```

2. Install dependencies using uv:
```bash
uv sync
```

## Running the Game

```bash
python3 main.py
```

## How to Play

### Game Modes

At the main menu:
- Press **1** for single-player mode (vs AI)
- Press **2** for two-player mode

### Controls

**Player 1 (Blue Cycle):**
- W - Move up
- A - Move left
- S - Move down
- D - Move right

**Player 2 (Orange Cycle):**
- Arrow Up - Move up
- Arrow Left - Move left
- Arrow Down - Move down
- Arrow Right - Move right

### Objective

- Avoid crashing into walls, light trails, and obstacles
- Force your opponent to crash by cutting them off
- Collect power-ups to gain tactical advantages
- First to score 5 points wins the match

### Power-Ups

Power-ups spawn randomly every 5 seconds:

- **Freeze (Cyan)**: Freezes your opponent for 3 seconds - they cannot turn or move
- **Slow (Green)**: Slows your opponent to half speed for 5 seconds

### Game Over Controls

- **SPACE**: Continue to next round
- **ESC**: Return to main menu

## Assets

The game includes optional asset files for enhanced experience:

- Bike sprites: `blue_cycle.png`, `orange_cycle.png`
- Background: `grid.jpg`
- Music files: Various `.mp3` files for menu, gameplay, and victory themes

The game will run without these assets but with reduced visuals and no music.

## Project Structure

The game is implemented in a single `main.py` file containing:
- Event loop and game state management
- Collision detection system
- AI opponent logic
- Power-up system
- Rendering and UI
- Music management

See `CLAUDE.md` for detailed technical documentation.

## Development

To update dependencies:
```bash
uv sync
```

The project uses a virtual environment (`.venv`) managed by uv.

## License

[Add your license here]