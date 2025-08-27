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

