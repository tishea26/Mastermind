# Mastermind

A terminal-based implementation of the classic Mastermind code-breaking game, written in Python with a Linux terminal interface. Play against the computer or use an helper to guess the secret code

## Features

- **Two Difficulty Levels**: Easy (4 colors) and Hard (6 colors)
- **Helpers**: Get assistance solving the puzzle
- **Colorful Terminal UI**: Uses the Rich library for colored output
- **Linux Compatible**: Made for Linux terminal environments

## How to Play

1. The computer generates a secret code made up of colored pins (●)
2. After each guess, you receive feedback:
   - **Black pins** : Correct color in the correct position
   - **White pins** : Correct color in the wrong position
3. Use the feedback to narrow down the possibilities and crack the code
4. If helpers are enabled, your guesses are checked against the full history of previous attempts to detect logical contradictions
5. You can enable or disable the helpers at any time if you need assistance

### Difficulty Modes

- **Easy**: 6 colors, 4-pin code
- **Hard**: 10 colors, 6-pin code

### Color Codes

Use the following single letters to make your guesses:
- `b` - Blue
- `g` - Green
- `y` - Yellow
- `o` - Orange
- `r` - Red
- `p` - Pink
- `w` - White
- `n` - Black (Noir in french, I didn't have enough letters)
- `m` - Brown (Marron in french)
- `v` - Violet

## Installation

### Requirements

- Python 3.10+
- `rich` library (for terminal rendering)

### Setup

```bash
git clone https://github.com/yourusername/Mastermind.git
cd Mastermind
pip install rich
```

## Usage

Run the game with:

```bash
python main.py
```

Follow the on-screen menu to select your difficulty level and whether to use helpers.

## Project Structure

```
Mastermind/
├── main.py              # Main game loop and logic
├── engine/
│   ├── __init__.py
│   ├── enums.py         # Color definitions and mappings
│   ├── verif.py         # Game verification logic
│   ├── game.py          # Game structure
│   └── render_menu.py   # Terminal UI rendering
└── README.md            # This file
```

## Technical Details

- **Language**: Python 3
- **UI Library**: Rich (for terminal rendering)
- **Game Logic**: Pure Python with helper functions for color verification and code validation

## Why this project?

This project was built to practice:
- game logic and state management
- clean project structure
- terminal UI using the Rich library
