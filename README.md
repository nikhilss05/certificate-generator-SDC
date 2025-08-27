# certificate-generator-SDC
Time save panalam !!

# Certificate Generator

A simple Streamlit app that overlays participant names onto a Canva-exported certificate image (PNG/JPG) and produces individual certificate images (PNG) or a ZIP of PDFs. Good for one-off events or small workshops.

Features:
- Upload Canva certificate image (leave name area blank)
- Upload CSV of names (column header must be `Name`)
- Live preview for one name
- Bulk generation (creates `certificates/` folder and a downloadable ZIP)
- Uses Pillow for image drawing; will fall back to default font if no `.ttf` provided

---

## Quick Start (Windows / macOS / Linux)

1. Clone the repo (or create a new folder and copy files):
   ```bash
   git clone <your-repo-url> certificate-generator
   cd certificate-generator
(Optional but recommended) Create a virtual environment:

bash
Copy code
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Put your Canva certificate PNG/JPG somewhere convenient (or upload through the app). Ensure the area where the name should appear is blank.

Run the app:

bash
Copy code
streamlit run app.py
Browser will open at http://localhost:8501 — follow the UI:

Upload certificate image (PNG / JPG)

Optionally upload a .ttf font to get exact typography

Upload a CSV file with a column named Name (see sample_names.csv)

Adjust font size, alignment, and vertical offset using sliders

Preview and then click Generate bulk ZIP or Download single for manual testing

Files
app.py — Streamlit app code

requirements.txt — Python packages needed

sample_names.csv — example of the required CSV format
