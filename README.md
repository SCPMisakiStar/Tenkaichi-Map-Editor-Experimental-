# Tenkaichi Map Editor

A desktop editor for stage/map assets of **Dragon Ball Z: Tenkaichi Tag Team** (TTT, PSP) and **Budokai Tenkaichi 3** (BT3, PS2/Wii).

Built by **Los ijue30s**.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![PyQt5](https://img.shields.io/badge/GUI-PyQt5-41cd52)
![OpenGL](https://img.shields.io/badge/Render-OpenGL%203.3-5586a4)
![Platform](https://img.shields.io/badge/OS-Windows-lightgrey)

## Overview

Tenkaichi Map Editor loads a stage container, shows it in a real-time 3D viewport, and lets you edit almost every layer of the map from a single interface. It is aimed at modders working on TTT and BT3 stages, two games that share a very similar architecture.

The interface is available in **English** and **Spanish**, switchable at any time.

## Features

- **3D viewport** with OpenGL 3.3 (core profile, anti-aliasing), orbit/pan/zoom navigation and object picking.
- **Map** structure editing and a document bar for working with the main map and extra documents.
- **Textures** and **UVs** editing.
- **Vertex paint** for per-vertex color.
- **Particles**, **Water/Lava**, **Clouds** and other visual effects.
- **Cameras** editing.
- **Collisions** editing.
- **Destructibles** setup.
- **Animated objects** and **Animations**.
- **SFX** management.
- **Zones** editing.
- **Port** tools to move content between supported targets.
- **Credits** tab.
- **Undo/redo** history and a built-in light baking step.
- **Drag and drop**: drop a map file onto the window (or the executable) to open it directly.

## Requirements

- **Windows**
- **Python 3.13**
- Dependencies listed in `requirements.txt`:
  - PyQt5
  - PyOpenGL
  - numpy
  - Pillow
- A GPU/driver supporting **OpenGL 3.3** or newer.

## Installation

```bash
git clone https://github.com/<your-user>/<your-repo>.git
cd <your-repo>
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

Run the editor:

```bash
python main.pyw
```

You can also drop a supported map file directly onto the window or onto the executable to open it on start.

If the editor hits an unexpected error, it is written to `error.log` next to the program, which helps when reporting an issue.

### Supported files

The editor reads and writes the game container formats (`PAK`, `PCK1`, `PCK2`, `mobj`) and works with common texture formats (`png`, `jpg`, `tga`, `bmp`) and audio formats (`wav`, `vag`).

## Screenshots

<!-- Add your screenshots here, for example:
![Viewport](docs/screenshot-viewport.png)
![Textures tab](docs/screenshot-textures.png)
-->

_Screenshots coming soon._

## Credits

Research and development by **Los ijue30s**, with help from:

- [L.D.R_MODS](https://www.youtube.com/@LDR_MODS) - maps used for format research.
- [migeru_ao](https://www.youtube.com/@migeru_ao) - suggestions and information.
- [Zero Devs](https://www.youtube.com/@Zero-Devs) - author of GU, a great help for understanding the format.

## Links

- YouTube: https://www.youtube.com/@los-ijue30s
- Web: https://los-ijue30s-web.kkmarquito.workers.dev/
- Support the project: https://paypal.me/marquitok

## License

**Copyright (c) 2026 Los ijue30s. All rights reserved.**

Free to download and use for personal, non-commercial purposes. Copying, modifying, redistributing, reverse engineering or commercial use of the code is not allowed without written permission from the author. See the [LICENSE](LICENSE) file for details.
