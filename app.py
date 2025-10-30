import streamlit as st
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw, ImageFont, ImageStat
import io
import zipfile
from datetime import datetime
import piexif
from rembg import remove
import numpy as np

# Check if we should show landing page
query_params = st.query_params
show_landing = query_params.get("page") != "app"

if show_landing:
    # Landing Page
    st.set_page_config(
        page_title="Advanced Image Converter",
        page_icon="🖼️",
        layout="wide"
    )

    st.markdown("""
    <style>
    .hero {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 4rem 2rem;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 3rem;
    }
    .hero h1 {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    .feature-card {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.08);
        text-align: center;
        margin-bottom: 1rem;
    }
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="hero">
        <h1>🎨 Advanced Image Converter</h1>
        <p style="font-size: 1.3rem;">Professional Image Processing & Conversion Tool</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🚀 Start Converting Now", type="primary", use_container_width=True):
        st.query_params["page"] = "app"
        st.rerun()


    st.markdown("### Powerful Features")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🔄</div>
            <h3>Format Conversion</h3>
            <p>Convert between JPEG, PNG, BMP, GIF, TIFF, WebP, ICO, and PDF</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🎨</div>
            <h3>Advanced Editing</h3>
            <p>Adjust brightness, contrast, saturation, and filters</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📦</div>
            <h3>Batch Processing</h3>
            <p>Process multiple images at once</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">✂️</div>
            <h3>AI Background Removal</h3>
            <p>Remove backgrounds automatically with AI</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🏷️</div>
            <h3>Watermark Tool</h3>
            <p>Protect images with custom watermarks</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📋</div>
            <h3>EXIF Metadata</h3>
            <p>View and edit image metadata</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">✨</div>
            <h3>Auto Enhancement</h3>
            <p>One-click auto-correction</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🔒</div>
            <h3>Privacy First</h3>
            <p>All processing happens locally</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">⚡</div>
            <h3>Fast & Efficient</h3>
            <p>Optimized processing engine</p>
        </div>
        """, unsafe_allow_html=True)

    st.stop() # Stop execution here if landing page is shown

# Main App (executed only if show_landing is False)
st.set_page_config(
    page_title="Advanced Image Converter",
    page_icon="🖼️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding: 1rem 0;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        font-weight: 600;
        padding: 0.5rem 1rem;
    }
    .success-box {
        padding: 1rem;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 8px;
        color: #155724;
        margin: 1rem 0;
    }
    .info-box {
        padding: 1rem;
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        border-radius: 8px;
        color: #0c5460;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">🎨 Advanced Image Converter</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Professional Image Processing & Conversion Tool</p>', unsafe_allow_html=True)

if 'processed_images' not in st.session_state:
    st.session_state.processed_images = []
if 'conversion_count' not in st.session_state:
    st.session_state.conversion_count = 0

with st.sidebar:
    st.markdown("### 📊 Dashboard")
    st.metric("Total Conversions", st.session_state.conversion_count)
    st.metric("Images in Queue", len(st.session_state.processed_images))

    st.markdown("---")
    st.markdown("### ℹ️ Supported Formats")
    st.markdown("""
    **Input:** JPEG, PNG, BMP, GIF, TIFF, WebP

    **Output:** JPEG, PNG, BMP, GIF, TIFF, WebP, ICO, PDF
    """)

    st.markdown("---")
    st.markdown("### 🛠️ Features")
    st.markdown("""
    ✅ Format Conversion

    ✅ Resize & Scale

    ✅ Rotate & Flip

    ✅ Apply Filters

    ✅ Adjust Brightness/Contrast

    ✅ Batch Processing

    ✅ Watermark Insertion

    ✅ Background Removal

    ✅ EXIF Metadata Editor

    ✅ Auto Enhancement
    """)

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["📤 Upload & Convert", "🎨 Advanced Editing", "📦 Batch Processing", "🏷️ Watermark", "✂️ Background Removal", "📋 EXIF & Enhancement"])

with tab1:
    st.markdown("### Upload Your Images")

    uploaded_files = st.file_uploader(
        "Choose image files",
        type=['png', 'jpg', 'jpeg', 'bmp', 'gif', 'tiff', 'webp'],
        accept_multiple_files=True,
        help="Drag and drop images here or click to browse"
    )

    if uploaded_files:
        for idx, uploaded_file in enumerate(uploaded_files):
            st.markdown(f"---")
            st.markdown(f"#### Image {idx + 1}: {uploaded_file.name}")

            col1, col2 = st.columns([1, 1])

            with col1:
                st.markdown("**Original Image**")
                image = Image.open(uploaded_file)
                st.image(image, use_container_width=True)

                st.markdown(f"**Size:** {image.size[0]} x {image.size[1]} pixels")
                st.markdown(f"**Format:** {image.format}")
                st.markdown(f"**Mode:** {image.mode}")

            with col2:
                st.markdown("**Conversion Settings**")

                output_format = st.selectbox(
                    "Output Format",
                    ["JPEG", "PNG", "BMP", "GIF", "TIFF", "WebP", "ICO", "PDF"],
                    key=f"format_{idx}"
                )

                if output_format in ["JPEG", "WebP"]:
                    quality = st.slider(
                        f"Quality ({output_format})",
                        1, 100, 95,
                        help="Higher quality = larger file size",
                        key=f"quality_{idx}"
                    )

                if output_format == "WebP":
                    webp_preset = st.selectbox(
                        "WebP Optimization Preset",
                        ["default", "photo", "picture", "drawing", "icon", "text"],
                        help="Preset for WebP compression optimization",
                        key=f"webp_preset_{idx}"
                    )

                if output_format == "PNG":
                    png_compress = st.slider(
                        "PNG Compression Level",
                        0, 9, 6,
                        help="0=no compression, 9=maximum compression",
                        key=f"png_compress_{idx}"
                    )

                resize_option = st.checkbox("Resize Image", key=f"resize_{idx}")

                if resize_option:
                    col_w, col_h = st.columns(2)
                    with col_w:
                        new_width = st.number_input(
                            "Width (px)",
                            min_value=1,
                            value=image.size[0],
                            key=f"width_{idx}"
                        )
                    with col_h:
                        new_height = st.number_input(
                            "Height (px)",
                            min_value=1,
                            value=image.size[1],
                            key=f"height_{idx}"
                        )

                    maintain_aspect = st.checkbox(
                        "Maintain aspect ratio",
                        value=True,
                        key=f"aspect_{idx}"
                    )

                rotate_option = st.selectbox(
                    "Rotate",
                    ["None", "90° CW", "90° CCW", "180°"],
                    key=f"rotate_{idx}"
                )

                flip_option = st.selectbox(
                    "Flip",
                    ["None", "Horizontal", "Vertical"],
                    key=f"flip_{idx}"
                )

                if st.button(f"🔄 Convert Image {idx + 1}", key=f"convert_{idx}"):
                    try:
                        processed_img = image.copy()

                        if image.mode == 'RGBA' and output_format in ['JPEG', 'BMP']:
                            background = Image.new('RGB', image.size, (255, 255, 255))
                            background.paste(processed_img, mask=processed_img.split()[3])
                            processed_img = background
                        elif image.mode != 'RGB' and output_format in ['JPEG']:
                            processed_img = processed_img.convert('RGB')

                        if resize_option:
                            if maintain_aspect:
                                processed_img.thumbnail((new_width, new_height), Image.Resampling.LANCZOS)
                            else:
                                processed_img = processed_img.resize((new_width, new_height), Image.Resampling.LANCZOS)

                        if rotate_option == "90° CW":
                            processed_img = processed_img.rotate(-90, expand=True)
                        elif rotate_option == "90° CCW":
                            processed_img = processed_img.rotate(90, expand=True)
                        elif rotate_option == "180°":
                            processed_img = processed_img.rotate(180, expand=True)

                        if flip_option == "Horizontal":
                            processed_img = processed_img.transpose(Image.FLIP_LEFT_RIGHT)
                        elif flip_option == "Vertical":
                            processed_img = processed_img.transpose(Image.FLIP_TOP_BOTTOM)

                        st.markdown("**Preview**")
                        st.image(processed_img, use_container_width=True)

                        buf = io.BytesIO()

                        if output_format == "JPEG":
                            q = quality if 'quality' in locals() else 95
                            processed_img.save(buf, format="JPEG", quality=q, optimize=True)
                        elif output_format == "PNG":
                            compress_level = png_compress if 'png_compress' in locals() else 6
                            processed_img.save(buf, format="PNG", optimize=True, compress_level=compress_level)
                        elif output_format == "WebP":
                            q = quality if 'quality' in locals() else 95
                            preset = webp_preset if 'webp_preset' in locals() else "default"
                            webp_params = {"quality": q}
                            if preset == "photo":
                                webp_params["method"] = 4
                            elif preset == "picture":
                                webp_params["method"] = 5
                            elif preset == "drawing":
                                webp_params["method"] = 6
                            elif preset == "icon":
                                webp_params["method"] = 6
                                webp_params["lossless"] = True
                            elif preset == "text":
                                webp_params["method"] = 6
                                webp_params["lossless"] = True
                            else:
                                webp_params["method"] = 6
                            processed_img.save(buf, format="WebP", **webp_params)
                        elif output_format == "PDF":
                            if processed_img.mode != 'RGB':
                                processed_img = processed_img.convert('RGB')
                            processed_img.save(buf, format="PDF", resolution=100.0)
                        elif output_format == "ICO":
                            if processed_img.mode != 'RGBA':
                                processed_img = processed_img.convert('RGBA')
                            processed_img.save(buf, format="ICO")
                        else:
                            processed_img.save(buf, format=output_format)

                        file_data = buf.getvalue()

                        original_name = uploaded_file.name.rsplit('.', 1)[0]
                        file_extension = output_format.lower()
                        download_name = f"{original_name}_converted.{file_extension}"

                        mime_map = {
                            "jpeg": "image/jpeg",
                            "jpg": "image/jpeg",
                            "png": "image/png",
                            "webp": "image/webp",
                            "gif": "image/gif",
                            "bmp": "image/bmp",
                            "tiff": "image/tiff",
                            "ico": "image/x-icon",
                            "pdf": "application/pdf"
                        }
                        mime_type = mime_map.get(file_extension, "application/octet-stream")

                        st.download_button(
                            label=f"⬇️ Download {output_format}",
                            data=file_data,
                            file_name=download_name,
                            mime=mime_type,
                            key=f"dl_{idx}_{hash(uploaded_file.name)}_{output_format}",
                            use_container_width=True
                        )

                        st.session_state.processed_images.append({
                            'name': download_name,
                            'data': buf.getvalue(),
                            'format': output_format
                        })
                        st.session_state.conversion_count += 1

                        st.markdown('<div class="success-box">✅ Conversion successful!</div>', unsafe_allow_html=True)

                    except Exception as e:
                        st.error(f"Error during conversion: {str(e)}")

with tab2:
    st.markdown("### Advanced Image Editing")

    uploaded_edit = st.file_uploader(
        "Upload image for advanced editing",
        type=['png', 'jpg', 'jpeg', 'bmp', 'gif', 'tiff', 'webp'],
        key="edit_uploader"
    )

    if uploaded_edit:
        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("**Original**")
            edit_image = Image.open(uploaded_edit)
            st.image(edit_image, use_container_width=True)

        with col2:
            st.markdown("**Adjustments**")

            brightness = st.slider("Brightness", 0.0, 2.0, 1.0, 0.1, key="brightness")
            contrast = st.slider("Contrast", 0.0, 2.0, 1.0, 0.1, key="contrast")
            saturation = st.slider("Saturation", 0.0, 2.0, 1.0, 0.1, key="saturation")
            sharpness = st.slider("Sharpness", 0.0, 2.0, 1.0, 0.1, key="sharpness")

            st.markdown("**Filters**")
            filter_type = st.selectbox(
                "Apply Filter",
                ["None", "Blur", "Sharpen", "Smooth", "Edge Enhance", "Emboss", "Contour", "Detail"]
            )

            if st.button("Apply Adjustments", key="apply_edit"):
                try:
                    edited_img = edit_image.copy()

                    if brightness != 1.0:
                        enhancer = ImageEnhance.Brightness(edited_img)
                        edited_img = enhancer.enhance(brightness)

                    if contrast != 1.0:
                        enhancer = ImageEnhance.Contrast(edited_img)
                        edited_img = enhancer.enhance(contrast)

                    if saturation != 1.0:
                        enhancer = ImageEnhance.Color(edited_img)
                        edited_img = enhancer.enhance(saturation)

                    if sharpness != 1.0:
                        enhancer = ImageEnhance.Sharpness(edited_img)
                        edited_img = enhancer.enhance(sharpness)

                    if filter_type == "Blur":
                        edited_img = edited_img.filter(ImageFilter.BLUR)
                    elif filter_type == "Sharpen":
                        edited_img = edited_img.filter(ImageFilter.SHARPEN)
                    elif filter_type == "Smooth":
                        edited_img = edited_img.filter(ImageFilter.SMOOTH)
                    elif filter_type == "Edge Enhance":
                        edited_img = edited_img.filter(ImageFilter.EDGE_ENHANCE)
                    elif filter_type == "Emboss":
                        edited_img = edited_img.filter(ImageFilter.EMBOSS)
                    elif filter_type == "Contour":
                        edited_img = edited_img.filter(ImageFilter.CONTOUR)
                    elif filter_type == "Detail":
                        edited_img = edited_img.filter(ImageFilter.DETAIL)

                    st.markdown("**Preview**")
                    st.image(edited_img, use_container_width=True)

                    output_fmt = st.selectbox(
                        "Save as",
                        ["JPEG", "PNG", "WebP"],
                        key="edit_format"
                    )

                    buf = io.BytesIO()
                    if output_fmt == "JPEG":
                        if edited_img.mode != 'RGB':
                            edited_img = edited_img.convert('RGB')
                        edited_img.save(buf, format="JPEG", quality=95, optimize=True)
                    elif output_fmt == "PNG":
                        edited_img.save(buf, format="PNG", optimize=True)
                    else:
                        edited_img.save(buf, format="WebP", quality=95)

                    buf.seek(0)

                    st.download_button(
                        label=f"⬇️ Download Edited Image",
                        data=buf,
                        file_name=f"edited_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{output_fmt.lower()}",
                        mime=f"image/{output_fmt.lower()}",
                        key="download_edit"
                    )

                    st.markdown('<div class="success-box">✅ Editing complete!</div>', unsafe_allow_html=True)

                except Exception as e:
                    st.error(f"Error during editing: {str(e)}")

with tab3:
    st.markdown("### Batch Processing")
    st.markdown('<div class="info-box">Upload multiple images and convert them all at once with the same settings.</div>', unsafe_allow_html=True)

    batch_files = st.file_uploader(
        "Upload multiple images for batch processing",
        type=['png', 'jpg', 'jpeg', 'bmp', 'gif', 'tiff', 'webp'],
        accept_multiple_files=True,
        key="batch_uploader"
    )

    if batch_files:
        st.markdown(f"**{len(batch_files)} images uploaded**")

        col1, col2 = st.columns(2)

        with col1:
            batch_format = st.selectbox(
                "Convert all to",
                ["JPEG", "PNG", "WebP", "BMP", "TIFF"],
                key="batch_format"
            )

            batch_quality = st.slider(
                "Quality",
                1, 100, 90,
                key="batch_quality"
            )

        with col2:
            batch_resize = st.checkbox("Resize all images", key="batch_resize")

            if batch_resize:
                batch_width = st.number_input("Max Width", min_value=1, value=1920, key="batch_width")
                batch_height = st.number_input("Max Height", min_value=1, value=1080, key="batch_height")

        if st.button("🚀 Process All Images", key="batch_process"):
            progress_bar = st.progress(0)
            status_text = st.empty()

            batch_results = []

            for idx, batch_file in enumerate(batch_files):
                try:
                    status_text.text(f"Processing {batch_file.name}...")

                    img = Image.open(batch_file)
                    processed = img.copy()

                    if img.mode == 'RGBA' and batch_format in ['JPEG', 'BMP']:
                        background = Image.new('RGB', img.size, (255, 255, 255))
                        background.paste(processed, mask=processed.split()[3])
                        processed = background
                    elif img.mode != 'RGB' and batch_format == 'JPEG':
                        processed = processed.convert('RGB')

                    if batch_resize:
                        processed.thumbnail((batch_width, batch_height), Image.Resampling.LANCZOS)

                    buf = io.BytesIO()
                    if batch_format == "JPEG":
                        processed.save(buf, format=batch_format, quality=batch_quality, optimize=True)
                    elif batch_format == "WebP":
                        processed.save(buf, format=batch_format, quality=batch_quality)
                    elif batch_format == "PNG":
                        processed.save(buf, format=batch_format, optimize=True)
                    else:
                        processed.save(buf, format=batch_format)

                    buf.seek(0)

                    original_name = batch_file.name.rsplit('.', 1)[0]
                    new_name = f"{original_name}.{batch_format.lower()}"

                    batch_results.append({
                        'name': new_name,
                        'data': buf.getvalue()
                    })

                    progress_bar.progress((idx + 1) / len(batch_files))

                except Exception as e:
                    st.error(f"Error processing {batch_file.name}: {str(e)}")

            status_text.text("Processing complete!")

            if batch_results:
                st.markdown('<div class="success-box">✅ All images processed successfully!</div>', unsafe_allow_html=True)

                zip_buffer = io.BytesIO()
                with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
                    for result in batch_results:
                        zip_file.writestr(result['name'], result['data'])

                zip_buffer.seek(0)

                st.download_button(
                    label=f"📦 Download All ({len(batch_results)} images as ZIP)",
                    data=zip_buffer,
                    file_name=f"converted_images_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip",
                    mime="application/zip",
                    key="download_batch"
                )

                st.session_state.conversion_count += len(batch_results)

with tab4:
    st.markdown("### Watermark Your Images")
    st.markdown('<div class="info-box">Add custom text or logo watermarks to protect your images.</div>', unsafe_allow_html=True)

    watermark_file = st.file_uploader(
        "Upload image for watermarking",
        type=['png', 'jpg', 'jpeg', 'bmp', 'gif', 'tiff', 'webp'],
        key="watermark_uploader"
    )

    if watermark_file:
        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("**Original Image**")
            wm_image = Image.open(watermark_file)
            st.image(wm_image, use_container_width=True)

        with col2:
            st.markdown("**Watermark Settings**")

            watermark_text = st.text_input("Watermark Text", value="© 2025", key="wm_text")

            col_pos1, col_pos2 = st.columns(2)
            with col_pos1:
                wm_position = st.selectbox(
                    "Position",
                    ["Bottom Right", "Bottom Left", "Top Right", "Top Left", "Center"],
                    key="wm_position"
                )
            with col_pos2:
                wm_opacity = st.slider("Opacity", 0, 255, 128, key="wm_opacity")

            wm_font_size = st.slider("Font Size", 10, 200, 40, key="wm_font_size")
            wm_color = st.color_picker("Text Color", "#FFFFFF", key="wm_color")

            wm_font_style = st.selectbox(
                "Font Style",
                ["DejaVu Sans Bold", "DejaVu Sans", "DejaVu Serif", "Liberation Sans", "Liberation Serif", "FreeSans", "FreeMono"],
                key="wm_font_style"
            )

            if st.button("Apply Watermark", key="apply_watermark"):
                try:
                    watermarked = wm_image.copy()
                    if watermarked.mode != 'RGBA':
                        watermarked = watermarked.convert('RGBA')

                    txt_layer = Image.new('RGBA', watermarked.size, (255, 255, 255, 0))
                    draw = ImageDraw.Draw(txt_layer)

                    font_map = {
                        "DejaVu Sans Bold": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                        "DejaVu Sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                        "DejaVu Serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
                        "Liberation Sans": "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
                        "Liberation Serif": "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
                        "FreeSans": "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
                        "FreeMono": "/usr/share/fonts/truetype/freefont/FreeMono.ttf"
                    }

                    try:
                        font_path = font_map.get(wm_font_style, font_map["DejaVu Sans Bold"])
                        font = ImageFont.truetype(font_path, wm_font_size)
                    except IOError: # Handle case where font file might not be found
                        st.warning(f"Font '{wm_font_style}' not found. Using default font.")
                        font = ImageFont.load_default()
                    except Exception as e: # Catch other potential font loading errors
                        st.warning(f"Error loading font '{wm_font_style}': {e}. Using default font.")
                        font = ImageFont.load_default()


                    # Use textbbox for accurate text dimensions
                    # left, top, right, bottom = draw.textbbox((0,0), watermark_text, font=font) # Deprecated
                    bbox = draw.textbbox((0, 0), watermark_text, font=font)
                    text_width = bbox[2] - bbox[0]
                    text_height = bbox[3] - bbox[1]


                    margin = 20
                    if wm_position == "Bottom Right":
                        position = (watermarked.size[0] - text_width - margin, watermarked.size[1] - text_height - margin)
                    elif wm_position == "Bottom Left":
                        position = (margin, watermarked.size[1] - text_height - margin)
                    elif wm_position == "Top Right":
                        position = (watermarked.size[0] - text_width - margin, margin)
                    elif wm_position == "Top Left":
                        position = (margin, margin)
                    else: # Center
                        position = ((watermarked.size[0] - text_width) // 2, (watermarked.size[1] - text_height) // 2)

                    rgb = tuple(int(wm_color[i:i+2], 16) for i in (1, 3, 5))
                    draw.text(position, watermark_text, font=font, fill=rgb + (wm_opacity,))

                    watermarked = Image.alpha_composite(watermarked, txt_layer)

                    st.markdown("**Preview**")
                    st.image(watermarked, use_container_width=True)

                    output_format = st.selectbox("Save as", ["PNG", "JPEG", "WebP"], key="wm_format")

                    buf = io.BytesIO()
                    if output_format == "JPEG":
                        watermarked = watermarked.convert('RGB')
                        watermarked.save(buf, format="JPEG", quality=95, optimize=True)
                    elif output_format == "PNG":
                        watermarked.save(buf, format="PNG", optimize=True)
                    else:
                        watermarked.save(buf, format="WebP", quality=95)

                    buf.seek(0)

                    st.download_button(
                        label=f"⬇️ Download Watermarked Image",
                        data=buf,
                        file_name=f"watermarked_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{output_format.lower()}",
                        mime=f"image/{output_format.lower()}",
                        key="download_watermark"
                    )

                    st.markdown('<div class="success-box">✅ Watermark applied!</div>', unsafe_allow_html=True)

                except Exception as e:
                    st.error(f"Error applying watermark: {str(e)}")

with tab5:
    st.markdown("### Remove Background with AI")
    st.markdown('<div class="info-box">AI-powered background removal for perfect cutouts.</div>', unsafe_allow_html=True)

    bg_remove_file = st.file_uploader(
        "Upload image for background removal",
        type=['png', 'jpg', 'jpeg', 'bmp', 'webp'],
        key="bg_remove_uploader"
    )

    if bg_remove_file:
        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("**Original Image**")
            bg_image = Image.open(bg_remove_file)
            st.image(bg_image, use_container_width=True)

        with col2:
            st.markdown("**Background Removal**")

            if st.button("🔄 Remove Background", key="remove_bg_btn"):
                with st.spinner("Processing with AI... This may take a moment."):
                    try:
                        # rembg library expects a numpy array
                        input_image_np = np.array(bg_image)
                        output_np = remove(input_image_np)
                        output = Image.fromarray(output_np)

                        st.markdown("**Result**")
                        st.image(output, use_container_width=True)

                        buf = io.BytesIO()
                        output.save(buf, format="PNG")
                        buf.seek(0)

                        st.download_button(
                            label="⬇️ Download Transparent PNG",
                            data=buf,
                            file_name=f"no_background_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png",
                            mime="image/png",
                            key="download_bg_removed"
                        )

                        st.markdown('<div class="success-box">✅ Background removed successfully!</div>', unsafe_allow_html=True)

                    except Exception as e:
                        st.error(f"Error removing background: {str(e)}")

with tab6:
    st.markdown("### EXIF Metadata & Auto Enhancement")

    exif_file = st.file_uploader(
        "Upload image",
        type=['png', 'jpg', 'jpeg', 'tiff'],
        key="exif_uploader"
    )

    if exif_file:
        exif_image = Image.open(exif_file)

        col1, col2 = st.columns([1, 1])

        with col1:
            st.markdown("**Image Preview**")
            st.image(exif_image, use_container_width=True)

            st.markdown("**📋 EXIF Metadata Viewer & Editor**")

            exif_dict = {}
            has_exif = False

            try:
                # piexif expects bytes, so getvalue() is needed
                exif_data = piexif.load(exif_file.getvalue())
                exif_dict = exif_data # Assign the loaded exif data
                has_exif = True

                if exif_dict.get('0th'):
                    st.markdown("**Camera Information:**")
                    for tag, value in exif_dict['0th'].items():
                        try:
                            tag_name = piexif.TAGS['0th'].get(tag, {}).get('name', f'Tag {tag}')
                            if isinstance(value, bytes):
                                try:
                                    value = value.decode('utf-8', errors='ignore') # Use ignore for decoding errors
                                except:
                                    value = str(value)
                            st.text(f"{tag_name}: {value}")
                        except Exception as e:
                            st.text(f"Error decoding tag {tag}: {e}") # Log decoding errors

                if exif_dict.get('Exif'):
                    st.markdown("**Exposure Information:**")
                    for tag, value in exif_dict['Exif'].items():
                        try:
                            tag_name = piexif.TAGS['Exif'].get(tag, {}).get('name', f'Tag {tag}')
                            if isinstance(value, bytes):
                                try:
                                    value = value.decode('utf-8', errors='ignore')
                                except:
                                    value = str(value)
                            st.text(f"{tag_name}: {value}")
                        except Exception as e:
                            st.text(f"Error decoding tag {tag}: {e}")

                if exif_dict.get('GPS'):
                    st.markdown("**GPS Information:**")
                    for tag, value in exif_dict['GPS'].items():
                        try:
                            tag_name = piexif.TAGS['GPS'].get(tag, {}).get('name', f'Tag {tag}')
                            # GPS values can be tuples, handle them appropriately
                            if isinstance(value, tuple):
                                value = ', '.join(map(str, value))
                            st.text(f"{tag_name}: {value}")
                        except Exception as e:
                            st.text(f"Error decoding tag {tag}: {e}")

                if not any([exif_dict.get('0th'), exif_dict.get('Exif'), exif_dict.get('GPS')]):
                    st.info("No EXIF metadata found in this image.")

            except Exception as e:
                st.info("No EXIF metadata available or error reading metadata.")
                # Log the error for debugging if needed
                # st.error(f"EXIF Error: {e}")


            st.markdown("---")
            st.markdown("**✏️ Edit EXIF Metadata**")
            st.info("Note: EXIF metadata editing is best supported for JPEG format. Images will be saved as JPEG when EXIF data is added.")

            artist = st.text_input("Artist/Author", value="", key="exif_artist")
            copyright_text = st.text_input("Copyright", value="", key="exif_copyright")
            description = st.text_area("Image Description", value="", key="exif_description", height=80)
            software = st.text_input("Software", value="Advanced Image Converter", key="exif_software")

            if st.button("💾 Save Image with Updated EXIF (as JPEG)", key="save_exif"):
                try:
                    if not has_exif: # If no exif was loaded, initialize a new dict
                        exif_dict = {"0th": {}, "Exif": {}, "GPS": {}, "1st": {}, "thumbnail": None}

                    # Update metadata only if input is provided
                    if artist:
                        exif_dict["0th"][piexif.ImageIFD.Artist] = artist.encode('utf-8', errors='ignore')
                    if copyright_text:
                        exif_dict["0th"][piexif.ImageIFD.Copyright] = copyright_text.encode('utf-8', errors='ignore')
                    if description:
                        exif_dict["0th"][piexif.ImageIFD.ImageDescription] = description.encode('utf-8', errors='ignore')
                    if software:
                        exif_dict["0th"][piexif.ImageIFD.Software] = software.encode('utf-8', errors='ignore')

                    exif_bytes = piexif.dump(exif_dict)

                    buf = io.BytesIO()
                    # Ensure image is RGB for JPEG saving, then save with EXIF
                    if exif_image.mode != 'RGB':
                        exif_image_rgb = exif_image.convert('RGB')
                        exif_image_rgb.save(buf, format="JPEG", quality=95, exif=exif_bytes)
                    else:
                        exif_image.save(buf, format="JPEG", quality=95, exif=exif_bytes)
                    file_ext = "jpg"

                    buf.seek(0)

                    st.download_button(
                        label="⬇️ Download Image with Updated EXIF",
                        data=buf,
                        file_name=f"exif_updated_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{file_ext}",
                        mime=f"image/{file_ext}",
                        key="download_exif_updated"
                    )

                    st.markdown('<div class="success-box">✅ EXIF metadata updated successfully!</div>', unsafe_allow_html=True)

                except Exception as e:
                    st.error(f"Error saving EXIF metadata: {str(e)}")

        with col2:
            st.markdown("**🎨 Auto Enhancement Tools**")

            enhance_type = st.selectbox(
                "Enhancement Type",
                ["Auto Color Correction", "Auto Contrast", "Auto Brightness", "Denoise", "Sharpen"],
                key="enhance_type"
            )

            if st.button("✨ Apply Enhancement", key="apply_enhancement"):
                try:
                    enhanced = exif_image.copy()

                    if enhance_type == "Auto Color Correction":
                        stat = ImageStat.Stat(enhanced.convert('RGB')) # Ensure conversion for stat
                        if stat.mean: # Check if stat.mean is not empty
                            avg_r = stat.mean[0] if len(stat.mean) > 0 else 128
                            avg_g = stat.mean[1] if len(stat.mean) > 1 else 128
                            avg_b = stat.mean[2] if len(stat.mean) > 2 else 128
                            avg_gray = (avg_r + avg_g + avg_b) / 3

                            if enhanced.mode == 'RGB' or enhanced.mode == 'RGBA':
                                r, g, b = enhanced.split()[:3]
                                # Apply correction only if avg_r, avg_g, avg_b are not zero to avoid division by zero
                                r_corrected = r.point(lambda i: i * (avg_gray / avg_r) if avg_r > 0 else i)
                                g_corrected = g.point(lambda i: i * (avg_gray / avg_g) if avg_g > 0 else i)
                                b_corrected = b.point(lambda i: i * (avg_gray / avg_b) if avg_b > 0 else i)

                                if enhanced.mode == 'RGBA':
                                    enhanced = Image.merge('RGBA', (r_corrected, g_corrected, b_corrected, enhanced.split()[3]))
                                else:
                                    enhanced = Image.merge('RGB', (r_corrected, g_corrected, b_corrected))
                        else:
                            st.warning("Could not calculate image statistics for color correction.")


                    elif enhance_type == "Auto Contrast":
                        enhancer = ImageEnhance.Contrast(enhanced.convert('RGB')) # Convert to RGB for consistent contrast enhancement
                        stat = ImageStat.Stat(enhanced.convert('L')) # Convert to L for grayscale statistics
                        if stat.stddev and stat.stddev[0] < 50: # Check if stddev exists and is below threshold
                            enhanced = enhancer.enhance(1.5)
                        else:
                            enhanced = enhancer.enhance(1.2)

                    elif enhance_type == "Auto Brightness":
                        enhancer = ImageEnhance.Brightness(enhanced.convert('RGB')) # Convert to RGB for consistent brightness enhancement
                        stat = ImageStat.Stat(enhanced.convert('L')) # Convert to L for grayscale statistics
                        if stat.mean and stat.mean[0] < 100: # Check if mean exists and is below threshold
                            enhanced = enhancer.enhance(1.3)
                        elif stat.mean and stat.mean[0] > 180: # Check if mean exists and is above threshold
                            enhanced = enhancer.enhance(0.8)
                        else:
                            enhanced = enhancer.enhance(1.1)

                    elif enhance_type == "Denoise":
                        enhanced = enhanced.filter(ImageFilter.SMOOTH_MORE)
                        enhanced = enhanced.filter(ImageFilter.SMOOTH)

                    elif enhance_type == "Sharpen":
                        enhanced = enhanced.filter(ImageFilter.SHARPEN)
                        enhanced = enhanced.filter(ImageFilter.UnsharpMask(radius=2, percent=150, threshold=3))

                    st.markdown("**Enhanced Result**")
                    st.image(enhanced, use_container_width=True)

                    save_format = st.selectbox("Save as", ["JPEG", "PNG", "WebP"], key="enhance_save_format")

                    buf = io.BytesIO()
                    if save_format == "JPEG":
                        if enhanced.mode != 'RGB':
                            enhanced = enhanced.convert('RGB')
                        enhanced.save(buf, format="JPEG", quality=95, optimize=True)
                    elif save_format == "PNG":
                        enhanced.save(buf, format="PNG", optimize=True)
                    else:
                        enhanced.save(buf, format="WebP", quality=95)

                    buf.seek(0)

                    st.download_button(
                        label=f"⬇️ Download Enhanced Image",
                        data=buf,
                        file_name=f"enhanced_{enhance_type.lower().replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{save_format.lower()}",
                        mime=f"image/{save_format.lower()}",
                        key="download_enhanced"
                    )

                    st.markdown('<div class="success-box">✅ Enhancement applied!</div>', unsafe_allow_html=True)

                except Exception as e:
                    st.error(f"Error applying enhancement: {str(e)}")

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem 0;'>
    <p><strong>Advanced Image Converter</strong> - Professional Image Processing Tool</p>
    <p>Built with Python & Streamlit | Support for all major formats</p>
</div>
""", unsafe_allow_html=True)