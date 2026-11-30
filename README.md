# Scratch: TapeLoop's silicon art on ihp-sg13cmos5l, drawn from the GDS CI built

A scratch repository for one TapeLoop test (2026-11-30), safe to delete: an 8-bit counter from TinyTapeout's ttihp-verilog-template with silicon art written by TapeLoop's shipped code at its default square for ihp-sg13cmos5l, legal after clean-up. Every picture below is drawn from the final GDS that this repository's own GitHub Actions built (the `tt_submission` artifact), not from a local harden. The art in that GDS is exactly the squares TapeLoop computes from the settings recorded in `.tapeloop/project.json`.

Two commits, each passed every workflow (gds, precheck, gl_test, viewer, test, docs): clustered dots over the whole free space (run [46351934873](https://github.com/starhopp3r/tapeloop-scratch-art-squares-ihp-2026-11-30/actions/runs/46351934873)), then TapeLoop's 64 × 40 pixel art at one square per pixel in the largest gap between power lines (run [46352663954](https://github.com/starhopp3r/tapeloop-scratch-art-squares-ihp-2026-11-30/actions/runs/46352663954)). The files in `macros/` now hold the pixel art.

**3D viewer**, Tiny Tapeout's viewer of the GDS CI built: https://gds-viewer.tinytapeout.com/?pdk=ihp-sg13cmos5l&model=https%3A%2F%2Fnikhilr.io%2Ftapeloop-scratch-art-squares-ihp-2026-11-30%2Ftinytapeout.oas (or the Pages site, https://nikhilr.io/tapeloop-scratch-art-squares-ihp-2026-11-30/, which redirects there). It shows the latest build, the pixel art. To see the art, open **Layers**, untick **ALL**, then tick **Metal4**: the art is on that layer, with the power stripes and the routing that share it.

## Clustered dots over the whole free space

TapeLoop's own fixture picture, `shaded` style with the clustered-dot screen.

**ihp-sg13cmos5l**, art on Metal4 (GDS 50/0): 149.04 × 149.04 µm, 621 × 621 squares of 0.24 µm, at (26.52, 0.87) µm in a 202.08 × 154.98 µm tile; shaded, clustered dots; 87828 metal squares in 11737 rectangles. 81% of the picture's dark parts survived, 16 of 16 strokes kept; the clean-up added 54 and removed 613 squares; the power lines cleared 14% of the picture.

**The whole tile, faithful** (KLayout, the PDK's own layer colours). At this scale the art layer's colour is lost under the layers below it.

![The whole tile](renders/clustered/1-tile.png)

**The art alone**, solid, on a plain background.

![The art alone](renders/clustered/2-art-alone.png)

**TapeLoop's art view**: the art in white over the layout dimmed to 20%, the power lines' corridors tinted, the free space outlined, as `/chip-art` shows it.

![The art view](renders/clustered/3-art-view.png)

**Close up**, 9.60 µm wide: one square is 0.24 µm, about 30 pixels here. Left: the art view. Right: the art layer alone in the PDK's colours (merged rectangles of squares).

<img src="renders/clustered/4-crop-art-view.png" width="49%"> <img src="renders/clustered/4-crop-faithful.png" width="49%">

**The picture and its squares**: the source picture beside the black-and-white result, 621 × 621 squares, 87828 of them metal; corridors where power lines run are tinted.

![The picture and its squares](renders/clustered/5-picture.png)

## Pixel art, one square per pixel

TapeLoop's own 64 × 40 pixel art, placed in the largest gap between power lines. It is small on the tile; the close-up shows it square by square.

**ihp-sg13cmos5l**, art on Metal4 (GDS 50/0): 15.36 × 9.60 µm, 64 × 40 squares of 0.24 µm, at (32.25, 70.59) µm in a 202.08 × 154.98 µm tile; pixel art, one square per pixel; 210 metal squares in 62 rectangles. 89% of the picture's dark parts survived, 10 of 32 strokes kept; the clean-up added 20 and removed 23 squares; the power lines cleared none of the picture.

**The whole tile, faithful** (KLayout, the PDK's own layer colours). At this scale the art layer's colour is lost under the layers below it.

![The whole tile](renders/pixelgap/1-tile.png)

**The art alone**, solid, on a plain background.

![The art alone](renders/pixelgap/2-art-alone.png)

**TapeLoop's art view**: the art in white over the layout dimmed to 20%, the power lines' corridors tinted, the free space outlined, as `/chip-art` shows it.

![The art view](renders/pixelgap/3-art-view.png)

**Close up**, 9.60 µm wide: one square is 0.24 µm, about 30 pixels here. Left: the art view. Right: the art layer alone in the PDK's colours (merged rectangles of squares).

<img src="renders/pixelgap/4-crop-art-view.png" width="49%"> <img src="renders/pixelgap/4-crop-faithful.png" width="49%">

**The picture and its squares**: the source picture beside the black-and-white result, 64 × 40 squares, 210 of them metal; corridors where power lines run are tinted, squares the clean-up added in orange and removed in red.

![The picture and its squares](renders/pixelgap/5-picture.png)

