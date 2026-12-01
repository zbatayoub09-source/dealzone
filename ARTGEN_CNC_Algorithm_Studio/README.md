# ARTGEN CNC - Algorithm Studio

Standalone Windows tool in its own DealZone folder. It does not modify Blogger, project-blogger, or Facebook tools.

## Start
Install Python 3 for Windows, then double-click START.bat. No pip packages are needed.

## Use
1. Select Suleimaniya 6-point Star, Islamic 8-point Star, Rose, Spirograph, Guilloche, or Hypotrochoid.
2. Set width and height in millimeters (default 1000 x 1000).
3. Paste/edit a Python algorithm. It must define generate(width, height) and return a list of (x, y) points.
4. Click Generate Preview, then Export DXF or Export SVG.
5. Open the vector file in Aspire.

## Algorithm limits
The editor accepts a restricted subset: math functions sin, cos, tan, sqrt, exp, log, atan2, pi; range, min, max, abs, len; assignments, loops and arithmetic. No imports, file access, network or system commands. Maximum 10,000 generated points.

## CNC safety
DXF/SVG are vector geometry, not G-code. Closed curves export as closed DXF polylines; open curves remain open. In Aspire verify units, dimensions, vectors and toolpaths, simulate the job, and test on scrap material before cutting.


## Islamic Door Studio (new companion)

For parametric door panels and larger decorative entrances, double-click ISLAMIC_DOOR_STUDIO.bat.

This opens a separate tool with eight door families: Moroccan 8-Fold, Andalusian Interlace, Persian Girih Arch, Ottoman Floral, Muqarnas Crown, Zellige Tile, Three-Panel Carved, and Double-Leaf. Set width/height in millimetres, rows, columns, rotation, complexity, and frame rail width. Use the live preview, then export DXF or SVG.

See ISLAMIC_DOOR_STUDIO_README.md for details. The original Algorithm Studio and its files remain available and unchanged.
