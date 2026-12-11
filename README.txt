BLOOM ATELIER
==============

A small procedural 3D flower studio built with Python, pygame-ce, PyOpenGL,
and NumPy. This is a fresh project, separate from the earlier Bloom Studio.

INSTALL
-------
Open a terminal in this folder and run:

    py -m pip install -r requirements.txt

RUN
---
    py main.py

CONTROLS
--------
Left mouse drag   Rotate the flower
Mouse wheel       Zoom in / out
Space             Pause / resume automatic rotation
R                 Generate a new flower variation
1                 Blush pink palette
2                 Ivory palette
3                 Berry palette
S                 Save a PNG screenshot
Esc               Quit

FILES
-----
main.py       Window, controls, camera, and rendering loop
flowers.py    Peony construction and palette variations
petals.py     Procedural petal, leaf, and stem geometry
garden.py     Studio floor and decorative details
settings.py   Shared colors and application settings
