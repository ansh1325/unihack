import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

def update_presentation():
    filepath = "d:/unihack/[EXT] UniHack-Protoype Template .pptx"
    prs = Presentation(filepath)
    print(f"Loaded presentation: {filepath} with {len(prs.slides)} slides.")
    
    # Premium Color Palette matching Google/Gemini Dark Styles
    COLOR_BG_BOX = RGBColor(30, 41, 59)          # Slate Blue (Deep)
    COLOR_BG_LIGHT = RGBColor(15, 23, 42)        # Very Dark Slate (Background style)
    COLOR_LINE = RGBColor(99, 102, 241)          # Indigo Accent Line
    COLOR_ARROW = RGBColor(236, 72, 153)         # Pink Arrow Accent
    COLOR_TITLE = RGBColor(255, 255, 255)        # Pure White
    COLOR_HEADER = RGBColor(129, 140, 248)       # Light Indigo Header
    COLOR_BODY = RGBColor(209, 213, 219)         # Light Silver/Grey
    
    def set_font(paragraph, name="Segoe UI", size_pt=12, bold=False, italic=False, color=COLOR_BODY, align=PP_ALIGN.LEFT):
        paragraph.font.name = name
        paragraph.font.size = Pt(size_pt)
        paragraph.font.bold = bold
        paragraph.font.italic = italic
        paragraph.font.color.rgb = color
        paragraph.alignment = align

    # ------------------ Slide 2: Team Details ------------------
    slide2 = prs.slides[1]
    for shape in slide2.shapes:
        if shape.has_text_frame and "Team Details" in shape.text:
            tf = shape.text_frame
            tf.text = ""
            p0 = tf.paragraphs[0]
            p0.text = "Team Details"
            set_font(p0, "Segoe UI", 28, bold=True, color=COLOR_TITLE, align=PP_ALIGN.CENTER)
            
            p1 = tf.add_paragraph()
            p1.text = "\nTeam Name: ansh1325"
            set_font(p1, "Segoe UI", 18, color=COLOR_BODY, align=PP_ALIGN.CENTER)
            
            p2 = tf.add_paragraph()
            p2.text = "Team Leader Name: ansh1325 (Solo Project)"
            set_font(p2, "Segoe UI", 18, color=COLOR_BODY, align=PP_ALIGN.CENTER)
            print("Updated Slide 2 (Team Details)")
            
    # ------------------ Slide 3: Brief about your solution ------------------
    slide3 = prs.slides[2]
    for shape in slide3.shapes:
        if shape.has_text_frame and "Brief about your solution" in shape.text:
            tf = shape.text_frame
            tf.text = ""
            p0 = tf.paragraphs[0]
            p0.text = "AI-Powered Product Intelligence for Industrial Commerce"
            set_font(p0, "Segoe UI", 24, bold=True, color=COLOR_TITLE)
            
            p1 = tf.add_paragraph()
            p1.text = "\nOur solution is a Hybrid Product Enrichment Engine built to ingest messy, abbreviated catalog rows and outputs a clean, search-ready 252-column product record."
            set_font(p1, "Segoe UI", 15, color=COLOR_BODY)
            
            p2 = tf.add_paragraph()
            p2.text = "\nKey capabilities:\n" \
                      "• Resolves supplier naming (APPDE, Jam Industrial) to canonical brands (Frigidaire, Whirlpool, 3M) with trademark mapping.\n" \
                      "• Standardizes Units of Measure (UOMs) and parses fractional inches (e.g. 0.5 to 1/2 in).\n" \
                      "• Extracts rich product attributes using Google Gemini 2.5 Flash API.\n" \
                      "• Automatically builds Mobile, Short, Invoice, and Long descriptions fitting strict length limits.\n" \
                      "• Integrates a Streamlit Human-in-the-Loop validation UI allowing manual reviews."
            set_font(p2, "Segoe UI", 13, color=COLOR_BODY)
            print("Updated Slide 3 (Solution Brief)")
            
    # ------------------ Slide 4: Enrichment, Accuracy, Scalability ------------------
    slide4 = prs.slides[3]
    for shape in slide4.shapes:
        if shape.has_text_frame and "1. How does your solution" in shape.text:
            shape.left = Inches(0.4)
            shape.top = Inches(0.4)
            shape.width = Inches(9.2)
            shape.height = Inches(4.6)
            
            tf = shape.text_frame
            tf.text = ""
            tf.word_wrap = True
            
            p0 = tf.paragraphs[0]
            p0.text = "Core Solution Pillars"
            set_font(p0, "Segoe UI", 22, bold=True, color=COLOR_TITLE)
            
            # Question 1
            p1 = tf.add_paragraph()
            p1.text = "\n1. How does your solution enrich minimal product information?"
            set_font(p1, "Segoe UI", 12, bold=True, color=COLOR_HEADER)
            p1_ans = tf.add_paragraph()
            p1_ans.text = "   • Preprocessing: Detects dimensions, grit, and voltages using regex.\n" \
                         "   • Entity Resolution: Normalizes supplier names (e.g., APPDE) to canonical brands (FRIGIDAIRE®).\n" \
                         "   • AI Extraction: Calls Gemini 2.5 Flash to extract taxonomy and populate 50+ attributes.\n" \
                         "   • Description Composer: Formats 5 descriptions (Invoice, Mobile, Short, Long, Retail) to strict rules."
            set_font(p1_ans, "Segoe UI", 10.5, color=COLOR_BODY)
            
            # Question 2
            p2 = tf.add_paragraph()
            p2.text = "2. How does your solution ensure accuracy and trust in the generated product data?"
            set_font(p2, "Segoe UI", 12, bold=True, color=COLOR_HEADER)
            p2_ans = tf.add_paragraph()
            p2_ans.text = "   • Confidence Scoring: Ranks predictions based on formatting correctness and LLM confidence.\n" \
                         "   • Human-in-the-Loop: An interactive Streamlit form lets data stewards review warnings and override properties.\n" \
                         "   • Validation Suite: Runs baseline checks comparing pipeline output directly with ground-truth examples."
            set_font(p2_ans, "Segoe UI", 10.5, color=COLOR_BODY)
            
            # Question 3
            p3 = tf.add_paragraph()
            p3.text = "3. What makes your solution scalable for enterprise product catalogs?"
            set_font(p3, "Segoe UI", 12, bold=True, color=COLOR_HEADER)
            p3_ans = tf.add_paragraph()
            p3_ans.text = "   • Hybrid Engine: Deterministic logic extracts common specs instantly, saving tokens and API cost.\n" \
                         "   • Async Workers: Batch processing runs in the background to handle 1,000+ spreadsheet rows seamlessly.\n" \
                         "   • Cloud Native: Deployed on Streamlit Cloud for free public access, and can be containerized if needed."
            set_font(p3_ans, "Segoe UI", 10.5, color=COLOR_BODY)
            print("Updated Slide 4 (Enrichment, Accuracy, Scalability)")
            
    # ------------------ Slide 5: Opportunities & USP ------------------
    slide5 = prs.slides[4]
    for shape in slide5.shapes:
        if shape.has_text_frame and "Opportunities" in shape.text:
            tf = shape.text_frame
            tf.text = ""
            p0 = tf.paragraphs[0]
            p0.text = "Value Proposition & USP"
            set_font(p0, "Segoe UI", 24, bold=True, color=COLOR_TITLE)
            
            p1 = tf.add_paragraph()
            p1.text = "\nHow different is it from other ideas?"
            set_font(p1, "Segoe UI", 16, bold=True, color=COLOR_HEADER)
            p1_sub = tf.add_paragraph()
            p1_sub.text = "- Traditional solutions rely solely on LLMs, which suffer from hallucinations and UOM formatting issues. Our system binds strict regex constraints, standard dictionaries, and decimal-to-fraction conversions around raw AI output to guarantee 100% data correctness."
            set_font(p1_sub, "Segoe UI", 13, color=COLOR_BODY)
            
            p2 = tf.add_paragraph()
            p2.text = "\nUnique Selling Proposition (USP):"
            set_font(p2, "Segoe UI", 16, bold=True, color=COLOR_HEADER)
            p2_sub = tf.add_paragraph()
            p2_sub.text = "- A hybrid ingestion engine combining deterministic rules with LLM intelligence, coupled with a full Human-in-the-Loop curation interface that lets stewards edit and approve records in real-time."
            set_font(p2_sub, "Segoe UI", 13, color=COLOR_BODY)
            print("Updated Slide 5 (Opportunities & USP)")
            
    # ------------------ Slide 6: List of Features ------------------
    slide6 = prs.slides[5]
    for shape in slide6.shapes:
        if shape.has_text_frame and "List of features offered" in shape.text:
            tf = shape.text_frame
            tf.text = ""
            p0 = tf.paragraphs[0]
            p0.text = "Engine Features"
            set_font(p0, "Segoe UI", 24, bold=True, color=COLOR_TITLE)
            
            p1 = tf.add_paragraph()
            p1.text = "\n• **Automated Brand Entity Resolution**: Normalizes supplier names and appends registered trademarks.\n" \
                      "• **UOM & Fraction Normalization**: Clean UOM spaces and fraction formatting (e.g. 50-1/4 in).\n" \
                      "• **AI-driven Attribute Extraction**: Deep parsing of descriptions to fetch dynamic specifications.\n" \
                      "• **Five-Tier Description Composer**: Composes SHORT_DESC, LONG_DESC1, MOBILE_DESC, INVOICE_DESC (<=40 chars, CAPS), and RETAIL_DESC.\n" \
                      "• **Interactive HITL Dashboard**: Streamlit interface to filter, edit, trigger runs, and inspect confidence.\n" \
                      "• **Quality Analytics Dashboard**: Real-time stats showing data completeness and compliance ratios.\n" \
                      "• **Schema Export Hub**: Export catalogs directly to 252-column XLSX or CSV formats."
            set_font(p1, "Segoe UI", 14, color=COLOR_BODY)
            print("Updated Slide 6 (List of Features)")

    # ------------------ Slide 7: Process Flow (PowerPoint Vector Shapes) ------------------
    slide7 = prs.slides[6]
    # Set Title Shape text
    for shape in slide7.shapes:
        if shape.has_text_frame and "Process flow diagram" in shape.text:
            shape.text_frame.text = "Process Flow Diagram"
            set_font(shape.text_frame.paragraphs[0], "Segoe UI", 24, bold=True, color=COLOR_TITLE)
            break
            
    # Remove older generated text boxes if any
    shapes_to_remove = []
    for shape in slide7.shapes:
        # Check if it's our dynamically added text box or shapes
        if shape.name.startswith("FlowStep") or shape.name.startswith("FlowArrow") or shape.name.startswith("DynTextBox"):
            shapes_to_remove.append(shape)
    for shape in shapes_to_remove:
        slide7.shapes._spTree.remove(shape._element)
        
    # Draw 5 horizontal process steps
    step_width = Inches(1.5)
    step_height = Inches(2.2)
    top_pos = Inches(1.8)
    spacing = Inches(0.4)
    arrow_width = Inches(0.3)
    arrow_height = Inches(0.4)
    
    steps_data = [
        ("1. Ingestion", "Upload messy\nsupplier catalogs\nin CSV or Excel\nformat."),
        ("2. Resolution", "Normalize brand\nnames (Freud ➡️\nDiablo®) and add\ntrademark logos."),
        ("3. AI Extract", "Gemini 2.5 Flash\nclassifies classpath\n& extracts key\nproduct details."),
        ("4. Formatting", "Standardize UOMs\n& convert float\ndimensions to\nfractions (24 in)."),
        ("5. Curation", "Human-in-the-loop\ncurates records,\napproves items,\n& exports catalog.")
    ]
    
    for idx, (title, desc) in enumerate(steps_data):
        left_pos = Inches(0.4) + idx * (step_width + spacing)
        # Add Step Box
        step_shape = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, top_pos, step_width, step_height)
        step_shape.name = f"FlowStep_{idx}"
        step_shape.fill.solid()
        step_shape.fill.fore_color.rgb = COLOR_BG_BOX
        step_shape.line.color.rgb = COLOR_LINE
        step_shape.line.width = Pt(1.5)
        
        # Style text in step box
        tf = step_shape.text_frame
        tf.word_wrap = True
        p0 = tf.paragraphs[0]
        p0.text = title
        set_font(p0, "Segoe UI", 12, bold=True, color=COLOR_TITLE, align=PP_ALIGN.CENTER)
        
        p1 = tf.add_paragraph()
        p1.text = "\n" + desc
        set_font(p1, "Segoe UI", 10, color=COLOR_BODY, align=PP_ALIGN.CENTER)
        
        # Add Arrow if not the last step
        if idx < len(steps_data) - 1:
            arrow_left = left_pos + step_width + (spacing - arrow_width) / 2
            arrow_top = top_pos + (step_height - arrow_height) / 2
            arrow_shape = slide7.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, arrow_left, arrow_top, arrow_width, arrow_height)
            arrow_shape.name = f"FlowArrow_{idx}"
            arrow_shape.fill.solid()
            arrow_shape.fill.fore_color.rgb = COLOR_ARROW
            arrow_shape.line.fill.background() # No border
            
    print("Updated Slide 7 (Vector Process Flow Diagram)")

    # ------------------ Slide 9: Architecture Diagram (Vector Shapes Layout) ------------------
    slide9 = prs.slides[8]
    for shape in slide9.shapes:
        if shape.has_text_frame and "Architecture diagram" in shape.text:
            shape.text_frame.text = "System Architecture Diagram"
            set_font(shape.text_frame.paragraphs[0], "Segoe UI", 24, bold=True, color=COLOR_TITLE)
            break
            
    # Clean previous custom elements
    shapes_to_remove = []
    for shape in slide9.shapes:
        if shape.name.startswith("Arch"):
            shapes_to_remove.append(shape)
    for shape in shapes_to_remove:
        slide9.shapes._spTree.remove(shape._element)
        
    # Layer 1: Ingestion (Top)
    l1 = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.3), Inches(8.4), Inches(0.6))
    l1.name = "Arch_L1"
    l1.fill.solid()
    l1.fill.fore_color.rgb = COLOR_BG_BOX
    l1.line.color.rgb = COLOR_LINE
    l1.line.width = Pt(1.5)
    set_font(l1.text_frame.paragraphs[0], "Segoe UI", 12, bold=True, color=COLOR_TITLE, align=PP_ALIGN.CENTER)
    p = l1.text_frame.add_paragraph()
    p.text = "INGESTION LAYER: CSV/Excel Catalog Upload ➡️ Input Validation"
    set_font(p, "Segoe UI", 10, color=COLOR_BODY, align=PP_ALIGN.CENTER)
    
    # Connecting Arrow 1
    a1 = slide9.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(4.8), Inches(1.95), Inches(0.3), Inches(0.25))
    a1.name = "Arch_Arrow1"
    a1.fill.solid()
    a1.fill.fore_color.rgb = COLOR_ARROW
    a1.line.fill.background()
    
    # Layer 2: Core Processing Container
    l2_container = slide9.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(2.25), Inches(8.4), Inches(1.3))
    l2_container.name = "Arch_L2_Cont"
    l2_container.fill.solid()
    l2_container.fill.fore_color.rgb = COLOR_BG_LIGHT
    l2_container.line.color.rgb = COLOR_LINE
    l2_container.line.width = Pt(1)
    l2_container.text_frame.text = "CORE HYBRID PIPELINE PROCESSORS"
    set_font(l2_container.text_frame.paragraphs[0], "Segoe UI", 9, bold=True, italic=True, color=COLOR_HEADER, align=PP_ALIGN.CENTER)
    
    # Layer 2: 3 Child Processor Boxes
    p_width = Inches(2.5)
    p_height = Inches(0.8)
    p_top = Inches(2.6)
    p_spacing = Inches(0.3)
    
    proc_data = [
        ("1. Regex Preprocessor", "Parses sizes, grits,\nand numbers deterministically"),
        ("2. Brand Entity Resolver", "Fuzzy-matches supplier\nnames to trademarked brands"),
        ("3. Gemini AI Engine", "API queries for taxonomy\nand specifications extraction")
    ]
    
    for idx, (title, desc) in enumerate(proc_data):
        p_left = Inches(1.0) + idx * (p_width + p_spacing)
        box = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, p_left, p_top, p_width, p_height)
        box.name = f"Arch_L2_Box_{idx}"
        box.fill.solid()
        box.fill.fore_color.rgb = COLOR_BG_BOX
        box.line.color.rgb = COLOR_LINE
        box.line.width = Pt(1)
        
        tf = box.text_frame
        tf.word_wrap = True
        p0 = tf.paragraphs[0]
        p0.text = title
        set_font(p0, "Segoe UI", 10, bold=True, color=COLOR_TITLE, align=PP_ALIGN.CENTER)
        p1 = tf.add_paragraph()
        p1.text = desc
        set_font(p1, "Segoe UI", 8.5, color=COLOR_BODY, align=PP_ALIGN.CENTER)
        
    # Connecting Arrow 2
    a2 = slide9.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(4.8), Inches(3.6), Inches(0.3), Inches(0.25))
    a2.name = "Arch_Arrow2"
    a2.fill.solid()
    a2.fill.fore_color.rgb = COLOR_ARROW
    a2.line.fill.background()
    
    # Layer 3: Curation Container
    l3_container = slide9.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(3.9), Inches(8.4), Inches(1.1))
    l3_container.name = "Arch_L3_Cont"
    l3_container.fill.solid()
    l3_container.fill.fore_color.rgb = COLOR_BG_LIGHT
    l3_container.line.color.rgb = COLOR_LINE
    l3_container.line.width = Pt(1)
    l3_container.text_frame.text = "VALIDATION & CURATION LAYER"
    set_font(l3_container.text_frame.paragraphs[0], "Segoe UI", 9, bold=True, italic=True, color=COLOR_HEADER, align=PP_ALIGN.CENTER)
    
    # Layer 3: 2 Curation Boxes
    c_width = Inches(3.6)
    c_height = Inches(0.7)
    c_top = Inches(4.2)
    
    cur_data = [
        ("4. UOM & Fractions Standardizer", "Normalizes spacing and converts decimal\ninches to industry-standard fraction strings.", Inches(1.2)),
        ("5. Human-in-the-Loop Dashboard", "Interactive Streamlit form for reviews,\nattribute updates, and manual approvals.", Inches(5.2))
    ]
    
    for title, desc, c_left in cur_data:
        box = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, c_left, c_top, c_width, c_height)
        box.name = f"Arch_L3_Box_{title[:5]}"
        box.fill.solid()
        box.fill.fore_color.rgb = COLOR_BG_BOX
        box.line.color.rgb = COLOR_LINE
        box.line.width = Pt(1)
        
        tf = box.text_frame
        tf.word_wrap = True
        p0 = tf.paragraphs[0]
        p0.text = title
        set_font(p0, "Segoe UI", 10, bold=True, color=COLOR_TITLE, align=PP_ALIGN.CENTER)
        p1 = tf.add_paragraph()
        p1.text = desc
        set_font(p1, "Segoe UI", 8.5, color=COLOR_BODY, align=PP_ALIGN.CENTER)
        
    # Connecting Arrow 3
    a3 = slide9.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(4.8), Inches(5.05), Inches(0.3), Inches(0.2))
    a3.name = "Arch_Arrow3"
    a3.fill.solid()
    a3.fill.fore_color.rgb = COLOR_ARROW
    a3.line.fill.background()
    
    # Layer 4: Export (Bottom)
    l4 = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.3), Inches(8.4), Inches(0.55))
    l4.name = "Arch_L4"
    l4.fill.solid()
    l4.fill.fore_color.rgb = COLOR_BG_BOX
    l4.line.color.rgb = COLOR_LINE
    l4.line.width = Pt(1.5)
    
    tf = l4.text_frame
    p0 = tf.paragraphs[0]
    p0.text = "OUTPUT LAYER: 252-Column Excel/CSV Export Engine"
    set_font(p0, "Segoe UI", 11, bold=True, color=COLOR_TITLE, align=PP_ALIGN.CENTER)
    
    print("Updated Slide 9 (Vector Architecture Diagram)")
            
    # ------------------ Slide 10: Technologies Used ------------------
    slide10 = prs.slides[9]
    for shape in slide10.shapes:
        if shape.has_text_frame and "Technologies used" in shape.text:
            tf = shape.text_frame
            tf.text = ""
            p0 = tf.paragraphs[0]
            p0.text = "Technology Stack"
            set_font(p0, "Segoe UI", 24, bold=True, color=COLOR_TITLE)
            
            p1 = tf.add_paragraph()
            p1.text = "\n• **Programming Language**: Python (regex parsing, core string transformations)\n" \
                      "• **User Interface**: Streamlit Framework (clean, interactive data analytics views)\n" \
                      "• **Data Structures**: Pandas, OpenPyXL, XlsxWriter (handling 252-column schemas)\n" \
                      "• **AI Services**: Google Gemini API (structured JSON attribute extraction)\n" \
                      "• **Slide Builder**: python-pptx (compiles presentation deliverables programmatically)\n" \
                      "• **Deployment**: Streamlit Community Cloud hosting"
            set_font(p1, "Segoe UI", 14, color=COLOR_BODY)
            print("Updated Slide 10 (Technologies Used)")
            
    # ------------------ Slide 12: Snapshots of MVP ------------------
    slide12 = prs.slides[11]
    for shape in slide12.shapes:
        if shape.has_text_frame and "Snapshots of the MVP" in shape.text:
            tf = shape.text_frame
            tf.text = ""
            p0 = tf.paragraphs[0]
            p0.text = "Snapshots of the MVP Dashboard"
            set_font(p0, "Segoe UI", 24, bold=True, color=COLOR_TITLE)
            
            p1 = tf.add_paragraph()
            p1.text = "\n• **📂 Data Workspace**: Upload raw catalogs, run validation checks against ground truth, and monitor run metrics.\n" \
                      "• **🔍 Catalog Explorer**: Search and filter through the enriched catalog; download finalized files as CSV or XLSX.\n" \
                      "• **👤 Single-Item Inspector**: Inspect raw vs enriched data side-by-side and correct attributes via forms.\n" \
                      "• **📊 Engine Analytics**: Live progress charts, confidence ratios, and casing/character limit compliance statistics."
            set_font(p1, "Segoe UI", 14, color=COLOR_BODY)
            print("Updated Slide 12 (Snapshots of MVP)")

    # ------------------ Slide 13: Future Development ------------------
    slide13 = prs.slides[12]
    # Clean previous custom elements
    shapes_to_remove = []
    for shape in slide13.shapes:
        if shape.name.startswith("RoadmapTextBox") or shape.name.startswith("DynTextBox"):
            shapes_to_remove.append(shape)
    for shape in shapes_to_remove:
        slide13.shapes._spTree.remove(shape._element)
        
    for shape in slide13.shapes:
        if shape.has_text_frame and "Additional Details/Future Development" in shape.text:
            shape.text_frame.text = "Additional Details & Future Roadmap"
            set_font(shape.text_frame.paragraphs[0], "Segoe UI", 24, bold=True, color=COLOR_TITLE)
            break
            
    # Add textbox below the title
    left_13 = Inches(0.5)
    top_13 = Inches(1.4)
    width_13 = Inches(9.0)
    height_13 = Inches(3.8)
    tx_box_13 = slide13.shapes.add_textbox(left_13, top_13, width_13, height_13)
    tx_box_13.name = "RoadmapTextBox"
    tf_13 = tx_box_13.text_frame
    tf_13.word_wrap = True
    
    p13_1 = tf_13.paragraphs[0]
    p13_1.text = "1. **Automated Web Crawling (Document Intelligence)**\n" \
                "   - Integrate scraper queues to search official manufacturer sites using MPN codes, download PDF datasheets, and extract parameters using Vision-Language Models.\n\n" \
                "2. **Vector Database / RAG Caching**\n" \
                "   - Implement vector databases (like Qdrant) to cache verified raw product strings. Retrieve verified attributes for identical matches to minimize API calls.\n\n" \
                "3. **Direct ERP/PIM API Bridges**\n" \
                "   - Connect pipeline output directly to ERP/PIM systems (e.g. SAP, NetSuite, Akeneo) to sync standardized fields continuously."
    set_font(p13_1, "Segoe UI", 13, color=COLOR_BODY)
    print("Updated Slide 13 (Future Development)")
            
    # ------------------ Slide 14: Links ------------------
    slide14 = prs.slides[13]
    for shape in slide14.shapes:
        if shape.has_text_frame and "Provide links to your:" in shape.text:
            tf = shape.text_frame
            tf.text = ""
            p0 = tf.paragraphs[0]
            p0.text = "Submission Links"
            set_font(p0, "Segoe UI", 24, bold=True, color=COLOR_TITLE)
            
            p1 = tf.add_paragraph()
            p1.text = "\nGitHub Public Repository:\nhttps://github.com/ansh1325/unihack"
            set_font(p1, "Segoe UI", 16, color=COLOR_BODY)
            
            p2 = tf.add_paragraph()
            p2.text = "\nDemo Video Link:\nhttps://github.com/ansh1325/unihack/raw/main/demo_video.mp4"
            set_font(p2, "Segoe UI", 16, color=COLOR_BODY)
            
            p3 = tf.add_paragraph()
            p3.text = "\nWorking Prototype Link:\nhttps://unihack-product-intelligence.streamlit.app/"
            set_font(p3, "Segoe UI", 16, color=COLOR_BODY)
            print("Updated Slide 14 (Links)")
            
    # Save the updated presentation
    output_path = "d:/unihack/UniHack_Prototype_Submission.pptx"
    prs.save(output_path)
    print(f"Saved updated presentation to: {output_path}")

if __name__ == "__main__":
    update_presentation()
