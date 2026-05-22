import subprocess
import sys
from pathlib import Path

import anthropic

PROJECT_ROOT = Path(__file__).parent
RESUMES_DIR = PROJECT_ROOT / "tailored_resumes"
GENERATE_PDF = PROJECT_ROOT / ".claude/skills/tailor-resume/generate_pdf.py"

CLAUDE_MD = (PROJECT_ROOT / "CLAUDE.md").read_text(encoding="utf-8")
SKILL_MD = (PROJECT_ROOT / ".claude/skills/tailor-resume/SKILL.md").read_text(encoding="utf-8")

SYSTEM_PROMPT = f"""You are a world-class resume strategist tasked with tailoring a candidate's resume to a job description.

=== CANDIDATE PROFILE AND PROJECT RULES ===
{CLAUDE_MD}

=== TAILORING INSTRUCTIONS ===
{SKILL_MD}

OUTPUT RULES (mandatory):
- Output ONLY the resume markdown. No preamble, no explanation, no commentary.
- Start with the # TITLE line. End with the last skills line.
- Follow every formatting rule from the project instructions above.
- Only ASCII characters are allowed except the middle dot · in the contact line.
"""


def tailor_resume(jd_text: str) -> Path:
    client = anthropic.Anthropic()

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        messages=[{
            "role": "user",
            "content": f"Tailor the resume for this job description:\n\n{jd_text}",
        }],
    )

    md_content = response.content[0].text.strip()

    RESUMES_DIR.mkdir(exist_ok=True)
    temp_md = RESUMES_DIR / "temp_resume.md"
    temp_md.write_text(md_content, encoding="utf-8")

    subprocess.run(
        [sys.executable, str(GENERATE_PDF)],
        check=True,
        cwd=PROJECT_ROOT,
    )

    if temp_md.exists():
        temp_md.unlink()

    pdfs = sorted(RESUMES_DIR.glob("*.pdf"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not pdfs:
        raise RuntimeError("PDF was not generated")

    return pdfs[0]
