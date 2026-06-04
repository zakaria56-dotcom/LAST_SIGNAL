<<<<<<< HEAD
# Last Signal

Prototype 2D survival horror game inspired by the GDD.

## Installation

1. Install Python 3.10+.
2. Create a virtual environment:
   ````bash
   python -m venv venv
   ````
3. Activate it:
   - Windows: `venv\\Scripts\\activate`
4. Install dependencies:
   ````bash
   pip install -r requirements.txt
   ````

## Run

````bash
python main.py
````

## Project structure

The code is now organized according to the guide:
- `main.py` → entry point
- `src/game/` → game source modules
- `assets/sprites/characters/` → character sprite sheets
- `assets/sprites/environment/` → terrain and level art
- `assets/audio/music/` → ambient music
- `assets/audio/sfx/` → sound effects
- `docs/` → game design documentation
- `data/` → configuration files

## Assets and media

The project includes a visual and audio asset library in `assets/`:
- `assets/background.png`
- `assets/sprites/environment/ground.png`
- `assets/sprites/characters/player_sheet.png`
- `assets/sprites/characters/shade_sheet.png`
- `assets/sprites/ui/battery_icon.png`
- `assets/sprites/ui/oxygen_icon.png`
- `assets/audio/sfx/flashlight.wav`
- `assets/audio/sfx/jump.wav`
- `assets/audio/sfx/hurt.wav`
- `assets/audio/music/ambient.ogg`

Assets were generated using Pygame for image creation and NumPy + SoundFile for audio generation. The generation script is available at `tools/generate_assets.py`.

## Controls

- A / Q: move left
- D: move right
- Space: jump
- F: toggle flashlight
- Shift: run
- Ctrl: crouch (slow movement)
- E: interact / reset at checkpoint

## Notes

This prototype includes:
- battery and oxygen management
- flashlight and dark/light zones
- simple Shade enemy behavior
- sector-style level with exit objective

## Asset generation sources

All visual assets were created in a consistent dark sci-fi palette, using purple and blue neon highlights to match the game atmosphere. Audio assets were synthesized as simple electronic textures and exported in Pygame-compatible formats.
- menu, victory, and game over states
=======
# LAST_SIGNAL
**LAST SIGNAL** est un jeu 2D de survie et d'horreur psychologique se déroulant dans une station spatiale abandonnée. Le joueur doit restaurer l'électricité, gérer son oxygène et sa batterie, résoudre des puzzles et éviter les créatures appelées *Shades*, qui ne vivent que dans l'obscurité, afin d'atteindre la capsule d'évacuation.
>>>>>>> c9c23b33f1cb7327fff6b9d90711d45e1fafc162
