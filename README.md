# Fox's Forest Adventure

Welcome to **Fox's Forest Adventure** – a cozy, text-based adventure game where you play as a young fox exploring a magical forest full of friendly (and sometimes grumpy) animal characters.

## Story
You are **Ren**, a curious fox who just moved to the Heartwood Forest. The forest is alive with stories: missing acorns, strange lights at night, and rumors of an ancient tree spirit watching over everyone. Your choices shape who Ren becomes: a brave protector, a clever trickster, or a soft-hearted friend.

## Features
- Play as Ren, a fox with customizable personality
- Make meaningful choices in branching dialogues
- Meet a small cast of furry/animal characters (squirrel, wolf, hare, crow)
- Light RPG-style stats: **Bravery**, **Charm**, **Wisdom**
- Multiple endings based on your decisions
- Single-file, beginner-friendly Python codebase

## Requirements
- Python 3.9 or newer

No external libraries are required. If you can run `python` in a terminal, you can play.

## How to Play

### 1. Clone the repository
```bash
git clone https://github.com/kevin-vasilescu/fox-forest-adventure.git
cd fox-forest-adventure
```

### 2. Run the game
```bash
python main.py
```
On some systems you may need:
```bash
python3 main.py
```

## Project Structure
- `main.py` – the entire game logic and story
- `README.md` – project documentation (you are reading it)

## Controls
- Type the number of your choice and press **Enter**.
- You can quit anytime by pressing **Ctrl + C** in the terminal.

## Implementation Notes
- The game uses a simple state machine with `Scene` objects.
- Player stats (`bravery`, `charm`, `wisdom`) are tracked and influence available choices and endings.
- The code is written to be **beginner-friendly**, with clear function boundaries and small, readable helpers.

## Future Ideas
If you want to extend this project, here are some ideas:
- Add ASCII art for characters and locations
- Add an inventory system (berries, trinkets, keys)
- Implement save/load using JSON files
- Expand the forest with more scenes and hidden paths
- Add a simple GUI using `tkinter` or `pygame`

## License
This project is released under the MIT License. Feel free to fork, modify, and build your own forest stories.