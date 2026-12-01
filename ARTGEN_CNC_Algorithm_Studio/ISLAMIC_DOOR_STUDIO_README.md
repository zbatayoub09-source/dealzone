# ARTGEN CNC - Islamic Door Studio

Standalone companion tool inside ARTGEN_CNC_Algorithm_Studio. It does not modify Blogger, project-blogger, or other DealZone tools.

## Launch
Double-click ISLAMIC_DOOR_STUDIO.bat or run: python islamic_door_studio.py

No pip packages are required (Python 3 with Tkinter).

## Door families
- Moroccan 8-Fold Door
- Andalusian Interlace Door
- Persian Girih Arch Door
- Ottoman Floral Door
- Muqarnas Crown Door
- Zellige Tile Door
- Three-Panel Carved Door
- Double-Leaf Door

## Features
- Parametric width and height in millimetres
- Column/row density, rotation, complexity and frame rail controls
- Standard and wide door presets
- Live 2D preview
- DXF R12 export with closed classic POLYLINE entities and FRAME/ORNAMENT layers
- SVG preview export
- Duplicate-path filtering

## CNC notes
This tool exports vector geometry only, not G-code or toolpaths. Import the DXF into Vectric Aspire 12, verify units and dimensions, inspect for intersections and unwanted overlaps, create and simulate toolpaths, and test on scrap material before machining. Designs are algorithmic interpretations inspired by broad Islamic geometric traditions, not certified historical reproductions.
