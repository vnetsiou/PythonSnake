# Snake Lab

A visual pathfinding sandbox built with Python and pygame. Watch four different algorithms navigate a Snake game in real time, then benchmark them head-to-head.

![Snake Lab screenshot](screenshot.png)

## Algorithms

| Algorithm | Strategy | Path visualization |
|-----------|----------|--------------------|
| **Greedy** | Always moves toward the food (shortest Manhattan distance) | — |
| **BFS** | Finds the shortest path to food using Breadth-First Search | ✓ |
| **A\*** | Like BFS but prioritizes cells closer to the food (Manhattan heuristic) | ✓ |
| **Hamiltonian** | Follows a Hamiltonian cycle covering the entire grid — never dies, but slow | — |

## Features

- **Live path visualization** — see the BFS/A\* path drawn on the grid each frame
- **Benchmark mode** — runs all four algorithms on the same food sequence and compares score, moves, efficiency, and grid coverage
- **Adjustable grid** — resize columns and rows with sliders (30–120 × 20–90)
- **Speed control** — from slow-motion to maximum speed
- **Resizable window** — layout adapts to any window size

## Getting Started

```bash
# Clone the repo
git clone https://github.com/your-username/PythonSnake.git
cd PythonSnake

# Create a virtual environment and install dependencies
python -m venv .venv
.venv\Scripts\activate      # Windows
pip install pygame

# Run
python main.py
```

**Requirements:** Python 3.10+, pygame 2.x

## Project Structure

```
PythonSnake/
├── main.py           # Game loop, UI, event handling
├── settings.py       # Grid size, speed, and other constants
├── algo/
│   ├── greedy.py     # Greedy best-first
│   ├── bfs.py        # Breadth-First Search
│   ├── astar.py      # A* Search
│   └── hamiltonian.py# Hamiltonian cycle builder
├── game/
│   ├── snake.py      # Snake state and movement
│   └── food.py       # Deterministic food sequence
├── rendering/
│   ├── renders.py    # All drawing functions
│   └── colors.py     # Color palette
└── utils/
    └── helpers.py    # Grid math, pathfinding utilities
```

## Controls

| Action | How |
|--------|-----|
| Start / Resume | Click ▶ |
| Pause | Click ⏸ |
| Restart | Click ↺ |
| Change algorithm | Click algorithm button |
| Resize grid | Drag Columns / Rows slider (applies on release) |
| Adjust speed | Drag Speed slider |
| Run benchmark | Click "Run Benchmark" |
| Quit | `Esc` |
