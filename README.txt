# Bloom Atelier 🌸

**Created by Haya Alammar**

A custom-built 3D botanical visualization project developed with Python and OpenGL.

Bloom Atelier is an interactive 3D flower studio featuring a hand-crafted bouquet of 21 peonies, designed and rendered programmatically from scratch.

The project explores 3D geometry, procedural modeling, rendering, lighting, and interactive controls using Python.

![Bloom Atelier Preview](bloom-atelier-preview.png)

## Features

- **Procedural Flower Modeling:** Flowers and petals are constructed programmatically.
- **3D Bouquet:** A bouquet featuring 21 individually positioned peonies.
- **Custom Petal Geometry:** Petals are generated using mathematical geometry.
- **Interactive Rotation:** Rotate the bouquet using your mouse.
- **Zoom Controls:** Get closer to or further away from the arrangement.
- **Multiple Color Palettes:** Switch between different flower color combinations.
- **Dark Studio Environment:** A minimal dark background to highlight the flowers.
- **Screenshot Support:** Capture your flower arrangement.

## Technologies Used

- Python 3.13
- Pygame-CE
- PyOpenGL
- NumPy

## Project Structure

```text
Bloom-Atelier/
│
├── main.py
├── flowers.py
├── petals.py
├── garden.py
├── settings.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
└── bloom-atelier-preview.png
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/oneandonly-h/Bloom-Atelier.git
```

### 2. Navigate to the project folder

```bash
cd Bloom-Atelier
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Bloom Atelier

```bash
python main.py
```

## Controls

| Action | Control |
|---|---|
| Rotate bouquet | Hold left mouse button and drag |
| Zoom in/out | Mouse wheel |
| Pause/resume rotation | Space |
| Regenerate bouquet | R |
| Change flower palette | 1, 2, 3 |
| Take screenshot | S |
| Exit application | Esc |

## How It Was Built

Bloom Atelier was developed from scratch using Python.

Rather than importing pre-made flower models or bouquet assets, the project generates its flowers through custom geometry and mathematical calculations.

The application uses OpenGL to render the 3D objects and Pygame to manage the application window and user interaction.

NumPy is used for numerical and geometry-related calculations.

## Project Goals

This project was created to explore:

- Procedural 3D modeling.
- Mathematical geometry.
- Python graphics programming.
- OpenGL rendering.
- Interactive application development.

## Author

**Haya Alammar**

GitHub: [@oneandonly-h](https://github.com/oneandonly-h)

## Copyright and License

Copyright (c) 2026 Haya Alammar.  
All rights reserved.

The original source code and documentation in this repository are proprietary.

No permission is granted to copy, modify, distribute, sublicense, or use these materials without prior written permission from the copyright holder, except where applicable law provides otherwise.

Third-party components and assets are excluded from this notice and remain subject to their own licenses.

For permission requests:

- Email: hayaa399@gmail.com
- GitHub: https://github.com/oneandonly-h

See the [LICENSE](LICENSE) file for the complete terms.

---

**Bloom Atelier — A little digital flower studio.**
