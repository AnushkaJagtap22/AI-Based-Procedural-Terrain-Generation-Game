# World Architect – Procedural Terrain Generator (Python + OpenGL)

Engine-free procedural terrain generation using pure Python Perlin Noise
and OpenGL rendering.

## Why Pure Python Noise?

To ensure compatibility with Python 3.13 and avoid native build
dependencies, a pure Python Perlin Noise implementation is used.

## Features

- Seed-based deterministic terrain
- Pure Python Perlin noise
- Biome classification
- 2.5D OpenGL rendering
- WASD camera + zoom
- Runtime terrain regeneration

## Controls

W / A / S / D – Move camera  
Q / E – Zoom in / out  
R – Regenerate terrain  
ESC – Exit

## Run

```bash
python main.py

```
