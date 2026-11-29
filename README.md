# Tic Tac Toe

A graphical Tic Tac Toe game built with Python and Pygame, featuring two game modes, a simple computer opponent, and animated win detection.

## Preview

### Main Menu
![Main Menu](images/menu.png)

### Winning Screen
![Win Screen](images/win.png)

### Draw
![Draw Screen](images/draw.png)

## Features

- **Two game modes:** Play against another player or against the computer.
- **Computer opponent:** The AI can detect immediate winning moves and block the player's winning opportunities.
- **Win detection:** Automatically detects winning rows, columns, and diagonals.
- **Draw detection:** Recognizes when the board is full without a winner.
- **Animated winning line:** Highlights the winning combination with a drawing animation.
- **Interactive main menu:** Choose a game mode using buttons or keyboard shortcuts.
- **Custom interface:** A pink color palette with custom X and O symbols.

## Requirements

- Python 3.10+
- Pygame

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/pintomia06/tic-tac-toe.git
   ```

2. Navigate to the project folder:

   ```bash
   cd tic-tac-toe
   ```

3. Install Pygame:

   ```bash
   pip install pygame
   ```

## How to Play

1. Run the game:

   ```bash
   python tic_tac_toe.py
   ```

2. Select a game mode from the main menu:
   - **PvP:** Play against another person.
   - **Computer:** Play against the computer.
3. Click on an empty cell to place your symbol.
4. Get three symbols in a row, column, or diagonal to win.
5. Press `R` to return to the main menu and start a new game.

## Controls

| Input | Action |
|---|---|
| Mouse click | Select a game mode or place a symbol |
| `1` | Select Player vs Player |
| `2` | Select Player vs Computer |
| `R` | Return to the main menu |

## Game Rules

- The game is played on a 3×3 grid.
- Player X always starts.
- In PvP mode, players alternate turns.
- In Computer mode, the computer plays as O.
- The first player to get three symbols in a row, column, or diagonal wins.
- If all cells are filled without a winner, the game ends in a draw.

## Project Structure

```text
tic-tac-toe/
├── tic_tac_toe.py
├── README.md
├── .gitignore
└── images/
    ├── menu.png
    ├── win.png
    └── draw.png
```

## Customization

The game's appearance and behavior can be adjusted through:

- Window dimensions
- Board size and grid layout
- Background and symbol colors
- Button colors and hover effects
- Computer response delay
- Winning line animation speed

## Future Improvements

- Implement a more advanced AI using the Minimax algorithm.
- Add a score system across multiple rounds.
- Add a restart button.
- Include sound effects.
- Add more visual themes.

## Technologies

- Python
- Pygame
