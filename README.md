# Block Combo Game

## Project Description

Block Combo Game is a desktop puzzle game created with Python and Pygame.  
The game is inspired by block puzzle mechanics where the player places different block figures on an 8x8 board.  
When a full horizontal or vertical line is completed, it disappears and the player receives points.

This project was created as a final assignment for the course **Python Fundamentals and Applied Development**.  
The project matches the Pygame project type from the assessment criteria: game idea, gameplay mechanics, menu, restart, graphics, Python logic, performance, local demonstration, presentation, and code quality. :contentReference[oaicite:0]{index=0}

---

## Main Features

- 8x8 game board
- 3 random block figures appear at the bottom
- The player must place all 3 figures before receiving new ones
- Completed rows and columns disappear
- Score system based on the player's current score
- Combo system
- Game Over screen
- Restart option
- Menu with different game modes
- Fullscreen mode with F11
- Local desktop gameplay using Pygame

---

## Game Modes

### 1. Classic Mode

The player places blocks on the board and tries to get the highest score.  
The game continues until no available moves are left.

### 2. Combo Survival

The player must clear at least one line within 3 moves.  
If the player does not clear a line in 3 moves, the game ends.

### 3. Limited Moves

The player has only 50 moves.  
The goal is to score as many points as possible before the moves run out.

---

## Scoring Rules

The number of points for clearing one line depends on the current score:

| Current Score | Points per Line |
|---|---:|
| 0 - 999 | 5 |
| 1,000 - 9,999 | 15 |
| 10,000 - 99,999 | 25 |
| 100,000+ | Increases by 10 for every 100,000 points |

Combo bonus:

```text
combo bonus = combo number × 50

If the player clears a line several times in a row, the combo increases.
If the player makes 3 moves without clearing a line, the combo resets.

Technologies Used
Python
Pygame
Object-Oriented Programming
Functions and classes
Event handling
Game loop
Basic UI drawing with Pygame
Project Structure
block_combo_game/
│
├── main.py        # Main file that starts the game
├── settings.py    # Game settings and constants
├── figures.py     # Block figures and colors
├── board.py       # Board logic and line clearing
├── game.py        # Main game logic, menu, modes, scoring
└── README.md      # Project documentation
```

## How to Install

First, install Python on your computer.

Then install Pygame or pygame-ce:

```text
pip install pygame
```

If Pygame does not install correctly on macOS, use:

```text
pip install pygame-ce
```

## How to Run the Game

Open the project folder in terminal:

```text
cd block_combo_game
```

Run the game:

```text
python main.py
```

On macOS, you may need to use:

```text
python3 main.py
```

## Controls

| Key / Action | Function |
|---|---:|
| Mouse click | Select and place blocks |
| 1	| Start Classic Mode |
| 2	| Start Combo Survival Mode |
| 3	| Start Limited Moves Mode |
| Enter	| Start Classic Mode |
| R	| Restart current mode |
| ESC | Return to menu |
| N	| Toggle fullscreen mode |

### Game Rules
The player selects one of the three available figures.
The player places the selected figure on the 8x8 board.
A figure can only be placed if all its cells fit inside empty board cells.
If a full row or column is completed, it disappears.
The player earns points for every cleared line.
After all three figures are placed, the game generates three new figures.
The game ends when no available moves are left.
In Combo Survival mode, the player loses if they do not clear a line within 3 moves.
In Limited Moves mode, the game ends after 50 moves.
Challenges Faced

During development, the main challenges were:

Creating correct block placement logic
Checking whether a figure fits on the board
Detecting full rows and columns
Creating a fair scoring system
Implementing combo mechanics
Adding several game modes
Organizing the code into separate files
Future Improvements

Possible future improvements:

Add animations when lines disappear
Add sound effects
Add background music
Add more unique game modes
Add a high score system
Add difficulty levels
Add better graphics and custom sprites
Create an executable file for easier launch
Upload the project to GitHub or Itch.io