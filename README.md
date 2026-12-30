# OpenCV tutorial notebook

Working notes for introductory image processing. The checked-in example is a single notebook, [src/scripts/tutorial.ipynb](src/scripts/tutorial.ipynb), with an input image and generated example outputs under `src/data/`.

## Revisit the notebook
1. Create a disposable Python environment with the dependencies listed in `requirements.txt`.
2. Open the notebook from `src/scripts/` so its relative paths resolve.
3. Inspect each operation and generate fresh outputs; the images under `src/data/out` are historical examples, not a test baseline. The video cell expects `src/data/in/monkey.mp4`, which is not present in this snapshot. Webcam and display cells require a desktop and access to a consenting user's camera; skip them unless deliberately testing those inputs.

This is a tutorial rather than a general computer-vision package. Before sharing or reusing example images, confirm their source and usage rights. A useful extension is a small synthetic-array regression test checking image dimensions, slicing bounds and BGR/RGB channel order without requiring the sample image.

## Synthetic image regression
The review branch includes independent NumPy helpers for channel conversion and cropping, with tests that pin BGR-to-RGB channel order, x/y ordering, bounds and copy semantics. No real image or sample asset is needed:

```bash
cd src/scripts
python -m unittest test_image_checks.py
```

These tests do not validate the full original OpenCV notebook or its saved output images.
