# AI-Powered Product Intelligence Engine for Industrial Commerce

This repository contains the source code for the **AI-Powered Product Intelligence Engine**, developed for the UniHack competition. The solution is designed to ingest fragmented, abbreviated, and messy supplier catalog data and enrich it into complete, structured, search-ready product records complying with Unilog's internal content guidelines and a 252-column delivery format schema.

---

## ⚡ Key Features

1. **Deterministic Preprocessing**: Parses dimensions, grit sizes, voltage, amperage, and other technical patterns using regex.
2. **Supplier Entity & Brand Resolution**: Maps supplier names (e.g. `Freud Inc`) to canonical, trademark-protected manufacturer and brand names (e.g. `Diablo®`).
3. **AI-Driven Attribute Extraction**: Uses the Google Gemini API to classify products into standard taxonomy classpaths (e.g., `Appliances > Large Appliances > Dishwashers`) and extract structured product attributes.
4. **Unit of Measure (UOM) Normalization**: Normalizes UOM strings (e.g., `inches`, `in.`, `"` to `in`) and automatically converts decimals to fractions (e.g. `0.25` -> `1/4`) with correct spacing (e.g. `24 in`).
5. **Multi-tier Description Composer**: Composes five distinct descriptions:
   - `INVOICE_DESC` (ALL CAPS, ≤ 40 chars, abbreviated)
   - `MOBILE_DESC` (60–80 chars, comma-separated)
   - `SHORT_DESC` (Product Title, Brand + Series + MPN + Name + Key Attributes)
   - `LONG_DESC1` (Detailed product page description)
   - `RETAIL_DESC` (Retail layout title)
6. **Digital Asset Naming**: Generates standardized image and specification document filenames (e.g. `FRIGIDAIRE_PDSH4816AF.jpg`).
7. **Human-in-the-Loop (HITL) Dashboard**: A Streamlit interface to search/filter the catalog, inspect confidence scores, trigger real-time AI enrichment, edit attributes manually, and download finalized CSV/XLSX spreadsheets.

---

## 📁 Repository Structure

- `app.py`: Main Streamlit web dashboard.
- `enrichment_pipeline.py`: Core processing pipeline containing brand resolution, UOM normalizations, fraction lookups, and description composing.
- `pptx_generator.py`: Script to update the UniHack submission PPTX template programmatically.
- `requirements.txt`: Python package requirements.
- `Dockerfile`: Multi-stage packaging file for cloud container deployment.
- `Unihack_ Sample Dataset - Input.csv`: Raw 1,000-row catalog used for testing.
- `Unihack_ Expected Output - Delivery Format.csv`: Expected 252-column template with ground-truth rows.
- `UniHack_Prototype_Submission.pptx`: The updated slides template with solution details.

---

## ⚙️ Running Locally

1. **Clone the repository**:
   ```bash
   git clone https://github.com/ansh1325/unihack.git
   cd unihack
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On Unix/macOS:
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the Streamlit app**:
   ```bash
   streamlit run app.py
   ```
   Open your browser and navigate to `http://localhost:8501`.

---

## 🐳 Running with Docker

1. **Build the Docker Image**:
   ```bash
   docker build -t unihack-product-intelligence .
   ```

2. **Run the Container**:
   ```bash
   docker run -p 8501:8501 unihack-product-intelligence
   ```
   Navigate to `http://localhost:8501` to use the application.

---

## 📦 Prototype Packaging & Submission Assets

- **Streamlit UI (`app.py`)** + **Deterministic/Gemini Enrichment Pipeline (`enrichment_pipeline.py`)** + **`Dockerfile`** + **Unified `252`-column export template (`Unihack_ Expected Output - Delivery Format.csv`)**.
*(Note: Originally submitted to Streamlit Community Cloud during the UniHack competition; run locally or via `docker build` above.)*
