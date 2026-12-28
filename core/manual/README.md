# Rebuild the illustrated guide

Run from the root with Python 3.12 in a clean virtual environment.

    python -m pip install -r requirements.txt
    python core/manual/mesh.py
    python core/manual/render.py
    python core/manual/manual.py

The pipeline tessellates core/RATRACK.step and six guide files with Open CASCADE, renders the component groups off screen in VTK, then writes core/RATRACK.pdf using ReportLab. Run all three steps together. The mesh cache uses pickle. Never load a third-party cache. The component indices, cameras and annotations belong to the supplied STEP revision. Check the images again if the assembly order changes. The guide is in German and all dimensions are in mm.

Door views are supplied as static F04.2 renders in door/. Export pages 2, 3, 6, 7, 8 and 21 of the combined manual for Werkstatt.pdf.
