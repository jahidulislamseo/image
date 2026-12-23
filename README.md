# Advanced Image Converter (Streamlit Web App)

> Python & Streamlit web application for multi-format image conversion, batch processing, watermarking, AI background removal (`rembg`), EXIF metadata editing, and format-specific compression.

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Pillow](https://img.shields.io/badge/Pillow-PIL-1E293B?style=for-the-badge)](https://python-pillow.org/)

---

## Features

The interface is organized into six tabs:

1. **Upload & Convert** — Convert between JPEG, PNG, BMP, GIF, TIFF, WebP, ICO, and PDF with resize, rotation, flip, and quality/compression controls.
2. **Advanced Editing** — Adjust brightness, contrast, saturation, and sharpness, plus apply blur, sharpen, smooth, edge enhance, emboss, contour, and detail filters.
3. **Batch Processing** — Process multiple images at once and download all results in a single in-memory ZIP archive.
4. **Watermark** — Add text watermarks with customizable fonts, colors, positions, and opacity.
5. **Background Removal** — Remove image backgrounds using `rembg` (U²-Net model via ONNX Runtime).
6. **EXIF & Enhancement** — View and edit EXIF metadata (`piexif`, JPEG output) and run auto-color, auto-contrast, auto-brightness, denoise, and sharpen enhancements.

All processing runs locally in memory with no external cloud storage or third-party APIs.

## Tech Stack

- **UI Framework:** Streamlit
- **Image Processing:** Pillow (PIL), NumPy
- **AI Background Removal:** `rembg`, `onnxruntime`
- **Metadata:** `piexif`
- **Server / Packaging:** Flask, `pyproject.toml`, `uv.lock`

## Project Structure

```text
image/
├── app.py           # Main Streamlit application
├── main.py          # Entry point
├── server.py        # Server wrapper
├── index.html       # Web landing/wrapper page
├── pyproject.toml   # Project dependencies (Python >= 3.11)
└── replit.md        # Architecture notes
```

## Getting Started

```bash
git clone https://github.com/jahidulislamseo/image.git
cd image
pip install .
streamlit run app.py
```

By default, Streamlit runs on port `8501` (or pass `--server.port 5000`).

---

Maintained by [Jahidul Islam](https://jahidulislam.dev)
