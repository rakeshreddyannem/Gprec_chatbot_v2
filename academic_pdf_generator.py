"""
GPREC Academic Subject Notes & Formula Sheet PDF Generator.
Generates comprehensive, publication-quality academic notes and revision guides for GPREC courses.
"""

import io
import re
from typing import Optional, List, Dict, Any
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable,
    KeepTogether
)
from reportlab.pdfgen import canvas

# -----------------------------------------------------------------------------
# Numbered Canvas for "Page X of Y" and Clean Footer
# -----------------------------------------------------------------------------
class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count: int):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748B"))

        # Footer rule
        self.setStrokeColor(colors.HexColor("#E2E8F0"))
        self.setLineWidth(0.75)
        self.line(40, 36, 572, 36)

        # Footer text
        footer_left = "GPREC AI Academic Assistant — G. Pulla Reddy Engineering College (Autonomous)"
        footer_right = f"Page {self._pageNumber} of {page_count}"
        self.drawString(40, 24, footer_left)
        self.drawRightString(572, 24, footer_right)

        # Top decorative rule (pages 2+)
        if self._pageNumber > 1:
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(40, 755, 572, 755)
            self.drawString(40, 760, "GPREC Subject Notes & Course Reference Guide")

        self.restoreState()


def generate_subject_notes_pdf(
    course_title: str,
    course_code: str = "",
    branch: str = "Engineering",
    semester: Optional[int] = None,
    regulation: str = "R23",
    units: Optional[List[Dict[str, Any]]] = None,
    formula_notes: Optional[str] = None
) -> bytes:
    """
    Builds a multi-page, richly-styled PDF document for a GPREC course or unit.
    Returns bytes of the compiled PDF.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        leftMargin=40,
        rightMargin=40,
        topMargin=45,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    # Custom typography
    navy = colors.HexColor("#0F172A")
    amber = colors.HexColor("#D97706")
    slate = colors.HexColor("#334155")
    card_bg = colors.HexColor("#F8FAFC")
    border_col = colors.HexColor("#E2E8F0")

    college_title_style = ParagraphStyle(
        'CollegeTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=colors.white,
        alignment=1
    )

    college_subtitle_style = ParagraphStyle(
        'CollegeSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#FEF3C7"),
        alignment=1
    )

    course_header_style = ParagraphStyle(
        'CourseHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=18,
        textColor=navy
    )

    h2_style = ParagraphStyle(
        'SectionH2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=15,
        textColor=navy,
        spaceBefore=8,
        spaceAfter=4
    )

    unit_title_style = ParagraphStyle(
        'UnitTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        textColor=amber
    )

    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=slate
    )

    bullet_style = ParagraphStyle(
        'BulletText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=slate,
        leftIndent=12
    )

    formula_title_style = ParagraphStyle(
        'FormulaTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=12,
        textColor=navy
    )

    formula_code_style = ParagraphStyle(
        'FormulaCode',
        parent=styles['Normal'],
        fontName='Courier-Bold',
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#1E3A8A")
    )

    story = []

    # -------------------------------------------------------------------------
    # 1. Header Banner
    # -------------------------------------------------------------------------
    header_content = [
        [Paragraph("G. PULLA REDDY ENGINEERING COLLEGE (Autonomous)", college_title_style)],
        [Paragraph("KURNOOL - 518007, ANDHRA PRADESH | ACCREDITED BY NBA & NAAC WITH 'A+' GRADE | AFFILIATED TO JNTUA", college_subtitle_style)],
        [Paragraph(f"DEPARTMENT OF {branch.upper()} | ACADEMIC CURRICULUM REGULATION {regulation.upper()}", college_subtitle_style)]
    ]
    header_table = Table(header_content, colWidths=[532])
    header_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), navy),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('TOPPADDING', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, -1), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 12),
        ('RIGHTPADDING', (0, 0), (-1, -1), 12),
    ]))
    story.append(header_table)
    story.append(Spacer(1, 14))

    # -------------------------------------------------------------------------
    # 2. Course Meta Information Box
    # -------------------------------------------------------------------------
    sem_str = f"Semester {semester}" if semester else "All Semesters"
    code_str = f"Course Code: {course_code}" if course_code else "Course Guide"

    meta_left = f"<b>Course:</b> {course_title}<br/><b>Branch:</b> {branch} &nbsp;|&nbsp; <b>{sem_str}</b>"
    meta_right = f"<b>{code_str}</b><br/><b>Regulation:</b> {regulation} &nbsp;|&nbsp; <b>Status:</b> Approved"

    meta_table = Table([
        [Paragraph(meta_left, body_style), Paragraph(meta_right, body_style)]
    ], colWidths=[340, 192])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), card_bg),
        ('BOX', (0, 0), (-1, -1), 1, border_col),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 12))

    # -------------------------------------------------------------------------
    # 3. Units / Modules Breakdown
    # -------------------------------------------------------------------------
    if units:
        story.append(Paragraph(f"Syllabus Units & Topics Breakdown ({len(units)} Units)", h2_style))
        story.append(HRFlowable(width="100%", thickness=1, color=border_col, spaceBefore=2, spaceAfter=8))

        for u in units:
            u_num = u.get("unit_number", "")
            u_title = u.get("unit_title") or u.get("title") or f"Unit {u_num}"
            raw_topics = u.get("topics") or ""
            textbooks = u.get("textbooks") or ""
            outcomes = u.get("outcomes") or ""

            unit_header_text = f"UNIT {u_num}: {u_title.upper()}"
            story.append(Paragraph(unit_header_text, unit_title_style))
            story.append(Spacer(1, 3))

            # Topics clean up
            if raw_topics:
                # Split topics by comma or semicolon
                topic_items = [t.strip() for t in re.split(r'[,;•\n]+', raw_topics) if len(t.strip()) > 3]
                if topic_items:
                    story.append(Paragraph("<b>Detailed Topics Covered:</b>", body_style))
                    for t in topic_items[:12]:
                        story.append(Paragraph(f"• {t}", bullet_style))
                else:
                    story.append(Paragraph(raw_topics, body_style))
            else:
                story.append(Paragraph("Core theoretical principles, mathematical formulations, and engineering applications as prescribed by GPREC syllabus.", body_style))

            if textbooks:
                story.append(Spacer(1, 4))
                story.append(Paragraph(f"<b>Prescribed Reference:</b> {textbooks}", body_style))

            story.append(Spacer(1, 10))

    # -------------------------------------------------------------------------
    # 4. Verified Formula Sheet & Core Equations
    # -------------------------------------------------------------------------
    if formula_notes and formula_notes.strip():
        story.append(Spacer(1, 6))
        story.append(Paragraph("Core Mathematical Formulas & Principles", h2_style))
        story.append(HRFlowable(width="100%", thickness=1, color=border_col, spaceBefore=2, spaceAfter=8))

        formula_lines = formula_notes.strip().split("\n")
        table_rows = [
            [Paragraph("<b>Topic / Equation</b>", formula_title_style), Paragraph("<b>Mathematical Formulation</b>", formula_title_style)]
        ]

        current_concept = ""
        current_eq = ""
        for line in formula_lines:
            line_s = line.strip()
            if not line_s:
                continue
            if line_s.startswith("###") or line_s.startswith("**"):
                if current_concept and current_eq:
                    table_rows.append([Paragraph(current_concept, formula_title_style), Paragraph(current_eq, formula_code_style)])
                current_concept = line_s.replace("#", "").replace("*", "").strip()
                current_eq = ""
            elif "=" in line_s or "∇" in line_s or "\\" in line_s or "∫" in line_s or "∑" in line_s:
                current_eq += (" " + line_s)
            elif not current_concept:
                current_concept = line_s
            else:
                if len(current_eq) < 150:
                    current_eq += (" " + line_s)

        if current_concept and current_eq:
            table_rows.append([Paragraph(current_concept, formula_title_style), Paragraph(current_eq, formula_code_style)])

        if len(table_rows) > 1:
            formula_table = Table(table_rows, colWidths=[200, 332])
            formula_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#F1F5F9")),
                ('BOX', (0, 0), (-1, -1), 1, border_col),
                ('INNERGRID', (0, 0), (-1, -1), 0.5, border_col),
                ('TOPPADDING', (0, 0), (-1, -1), 6),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                ('LEFTPADDING', (0, 0), (-1, -1), 8),
                ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ]))
            story.append(formula_table)
            story.append(Spacer(1, 12))

    # -------------------------------------------------------------------------
    # 5. University Exam Strategy & Guidelines
    # -------------------------------------------------------------------------
    exam_box = [
        [Paragraph("<b>GPREC Autonomous Examination Focus & Key Guidelines</b>", h2_style)],
        [Paragraph("• Focus on derivation proofs: write statement, assumptions, step-by-step mathematical derivation, and state all SI units.", bullet_style)],
        [Paragraph("• For numerical problems: state given values, list governing formula, substitute with units, and double-underline final answers.", bullet_style)],
        [Paragraph("• Draw neat schematic diagrams with labeled axes and components to ensure maximum score.", bullet_style)],
        [Paragraph("• Questions in End-Semester examinations are strictly mapped to Course Outcomes (COs) and Bloom's Taxonomy levels.", bullet_style)]
    ]
    exam_table = Table(exam_box, colWidths=[532])
    exam_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#FEF9C3")),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor("#FDE047")),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),
    ]))
    story.append(Spacer(1, 8))
    story.append(exam_table)

    # Build PDF with NumberedCanvas
    doc.build(story, canvasmaker=NumberedCanvas)
    return buffer.getvalue()
