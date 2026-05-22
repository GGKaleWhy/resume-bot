import sys
import os
import platform
import subprocess
from datetime import datetime

_win = platform.system() == 'Windows'
_bin = 'Scripts' if _win else 'bin'
_venv = os.path.join(os.path.dirname(__file__), '..', '..', '..', '.venv', _bin)
VENV_PYTHON = os.path.join(_venv, 'python.exe' if _win else 'python3')
VENV_PIP = os.path.join(_venv, 'pip.exe' if _win else 'pip')

def ensure_deps():
    try:
        from fpdf import FPDF  # noqa: F401
    except ImportError:
        print("Installing fpdf2...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'fpdf2'], stdout=subprocess.DEVNULL)

def parse_markdown_to_lines(md_text):
    lines = []
    for line in md_text.splitlines():
        stripped = line.strip()
        if not stripped:
            lines.append(('empty', ''))
        elif stripped.startswith('# '):
            lines.append(('h1', stripped[2:]))
        elif stripped.startswith('## '):
            lines.append(('h2', stripped[3:]))
        elif stripped.startswith('### '):
            lines.append(('h3', stripped[4:]))
        elif stripped.startswith('- ') or stripped.startswith('* '):
            lines.append(('bullet', stripped[2:]))
        elif stripped == '---':
            lines.append(('rule', ''))
        else:
            lines.append(('text', stripped))
    return lines

def render_text_with_bold(pdf, text, line_height, max_width):
    """Render a line that may contain **bold** segments."""
    parts = text.split('**')
    x_start = pdf.get_x()
    # Measure total width to decide if we need multi_cell fallback
    bold = False
    segments = []
    for part in parts:
        if part:
            segments.append((part, bold))
        bold = not bold

    # If only one segment and no bold, use multi_cell directly
    if len(segments) == 1 and not segments[0][1]:
        pdf.multi_cell(max_width, line_height, segments[0][0], new_x='LMARGIN', new_y='NEXT')
        return

    # Render inline bold/normal segments on one line
    for i, (part, is_bold) in enumerate(segments):
        style = 'B' if is_bold else ''
        pdf.set_font('Helvetica', style, 10)
        is_last = (i == len(segments) - 1)
        if is_last:
            pdf.multi_cell(max_width - (pdf.get_x() - pdf.l_margin), line_height, part, new_x='LMARGIN', new_y='NEXT')
        else:
            pdf.cell(pdf.get_string_width(part), line_height, part, new_x='RIGHT', new_y='TOP')

def generate_pdf(md_path, output_path):
    from fpdf import FPDF, XPos, YPos

    with open(md_path, encoding='utf-8') as f:
        md_text = f.read()

    lines = parse_markdown_to_lines(md_text)

    pdf = FPDF()
    pdf.set_margins(20, 20, 20)
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=20)
    epw = pdf.epw  # effective page width

    for kind, text in lines:
        if kind == 'h1':
            pdf.set_font('Helvetica', 'B', 18)
            pdf.cell(0, 10, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align='C')
            pdf.ln(1)
        elif kind == 'h2':
            pdf.set_font('Helvetica', 'B', 13)
            pdf.set_fill_color(230, 230, 230)
            pdf.cell(0, 8, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT, fill=True)
            pdf.ln(1)
        elif kind == 'h3':
            pdf.set_font('Helvetica', 'BI', 11)
            pdf.cell(0, 7, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        elif kind == 'bullet':
            pdf.set_font('Helvetica', '', 10)
            pdf.set_x(pdf.l_margin + 3)
            pdf.cell(5, 6, '-', new_x=XPos.RIGHT, new_y=YPos.TOP)
            indent = pdf.get_x() - pdf.l_margin
            pdf.set_font('Helvetica', '', 10)
            pdf.multi_cell(epw - indent, 6, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        elif kind == 'text':
            pdf.set_font('Helvetica', '', 10)
            render_text_with_bold(pdf, text, 6, epw)
        elif kind == 'rule':
            pdf.ln(2)
            pdf.set_draw_color(180, 180, 180)
            pdf.line(pdf.l_margin, pdf.get_y(), pdf.w - pdf.r_margin, pdf.get_y())
            pdf.ln(3)
        elif kind == 'empty':
            pdf.ln(3)

    pdf.output(output_path)
    print(f"PDF saved: {output_path}")

if __name__ == '__main__':
    ensure_deps()

    project_root = os.path.join(os.path.dirname(__file__), '..', '..', '..')
    project_root = os.path.abspath(project_root)

    md_path = os.path.join(project_root, 'tailored_resumes', 'temp_resume.md')
    if not os.path.exists(md_path):
        print(f"Error: {md_path} not found")
        sys.exit(1)

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    out_path = os.path.join(project_root, 'tailored_resumes', f'resume_{timestamp}.pdf')

    generate_pdf(md_path, out_path)
