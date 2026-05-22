import subprocess
import sys
import os
import shutil
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
RESUMES_DIR = PROJECT_ROOT / "tailored_resumes"
GENERATE_PDF = PROJECT_ROOT / ".claude/skills/tailor-resume/generate_pdf.py"

CLAUDE_MD = (PROJECT_ROOT / "CLAUDE.md").read_text(encoding="utf-8")
SKILL_MD = (PROJECT_ROOT / ".claude/skills/tailor-resume/SKILL.md").read_text(encoding="utf-8")

PROMPT_TEMPLATE = """Tailor the resume for this job description. Follow all instructions below exactly.

=== CANDIDATE PROFILE AND RULES ===
{claude_md}

=== TAILORING INSTRUCTIONS ===
{skill_md}

OUTPUT RULES (mandatory):
- Output ONLY the resume markdown. No preamble, no explanation, no commentary.
- Start with the # TITLE line. End with the last skills line.
- Only ASCII characters are allowed except the middle dot · in the contact line.

=== JOB DESCRIPTION ===
{jd_text}"""


def _find_claude() -> str:
    c = shutil.which("claude")
    if c:
        return c
    nvm_bin = Path.home() / ".nvm" / "versions" / "node"
    if nvm_bin.exists():
        for ver in sorted(nvm_bin.iterdir(), reverse=True):
            candidate = ver / "bin" / "claude"
            if candidate.exists():
                return str(candidate)
    raise RuntimeError("claude binary not found. Install: npm install -g @anthropic-ai/claude-code")


def _build_env() -> dict:
    env = os.environ.copy()
    nvm_bin = Path.home() / ".nvm" / "versions" / "node"
    if nvm_bin.exists():
        versions = sorted(nvm_bin.iterdir(), reverse=True)
        if versions:
            env["PATH"] = str(versions[0] / "bin") + ":" + env.get("PATH", "")
    return env


def tailor_resume(jd_text: str) -> Path:
    claude_bin = _find_claude()
    prompt = PROMPT_TEMPLATE.format(
        claude_md=CLAUDE_MD,
        skill_md=SKILL_MD,
        jd_text=jd_text,
    )

    result = subprocess.run(
        [claude_bin, "-p", prompt, "--output-format", "text"],
        capture_output=True,
        text=True,
        cwd=PROJECT_ROOT,
        env=_build_env(),
        timeout=180,
    )

    if result.returncode != 0:
        raise RuntimeError(f"claude -p failed:\n{result.stderr}")

    md_content = result.stdout.strip()
    if not md_content:
        raise RuntimeError("claude -p returned empty output")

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
