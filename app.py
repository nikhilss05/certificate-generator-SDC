import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import pandas as pd
import os

# Paths
CERT_TEMPLATE = "certificate_template.png"   # Your Canva certificate image
OUTPUT_FOLDER = "certificates"
CSV_FILE = "names.csv"

# Make output folder if not exists
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Font settings
FONT_SIZE = 60
try:
    font = ImageFont.truetype("arial.ttf", FONT_SIZE)  # use system Arial
except:
    font = ImageFont.load_default()

def generate_certificate(name):
    # Open template
    cert = Image.open(CERT_TEMPLATE).convert("RGBA")
    draw = ImageDraw.Draw(cert)

    # Get certificate dimensions
    W, H = cert.size

    # Get text size
    bbox = draw.textbbox((0, 0), name, font=font)  # (left, top, right, bottom)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    # Position: center
    x = (W - text_width) / 2
    y = H / 2  # Adjust this if name needs to be higher/lower

    # Add text
    draw.text((x, y), name, fill="black", font=font)

    # Save certificate
    output_path = os.path.join(OUTPUT_FOLDER, f"{name}.png")
    cert.save(output_path)
    return output_path

# --- STREAMLIT UI ---
st.title("Certificate Generator 🎓")

# Upload CSV
uploaded_file = st.file_uploader("Upload CSV with names", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("Preview of uploaded names:", df)

    if "Name" not in df.columns:
        st.error("CSV must have a column named 'Name'")
    else:
        if st.button("Generate Certificates"):
            for name in df["Name"]:
                path = generate_certificate(name)
                st.success(f"Certificate generated for {name} ✅")
                st.image(path, caption=f"Preview for {name}", width=500)
