---
description: Critically review the last tailored resume against a job description and produce an improved version
---

## Your task

You are a brutally honest senior tech recruiter AND an ATS systems expert. Your job is to audit the most recently tailored resume against the job description with zero tolerance for vagueness, missed keywords, or weak framing — then produce a measurably better version.

## Step 1 — Collect all inputs in parallel

Do all of these simultaneously:

1. **Find the most recent PDF** in `tailored_resumes/` (sort by modification time, pick the newest)
2. **Read the PDF** — extract all text content from it
3. **Get the job description** from arguments: $ARGUMENTS
   - If $ARGUMENTS is a URL, fetch the page and extract the full JD
   - If $ARGUMENTS is pasted text, use it directly
   - If $ARGUMENTS is empty, ask the user to paste the JD or provide a URL
4. **Read the source resumes** from `resume/` — these are the ground truth facts you can draw from

## Step 2 — Build a JD requirements map

Extract and categorize every requirement from the job description into a structured list:

**REQUIRED (must-have):**
- List each required skill, tool, experience, or responsibility verbatim from JD

**NICE-TO-HAVE:**
- List each preferred/bonus qualification verbatim from JD

**IMPLICIT (inferred from context):**
- Industry/domain knowledge implied by the role but not stated explicitly
- Soft skills or work style signals (e.g. "investigative mindset", "cross-team collaboration")

## Step 3 — Audit the current resume against the requirements map

Go line by line through the resume. For each JD requirement, determine:

- ✅ **Fully covered** — exact keyword present, in the right context, with evidence
- ⚠️ **Partially covered** — concept is there but uses different words (ATS risk), or is buried/weak
- ❌ **Missing** — no mention anywhere, but could be addressed from the source resume facts

Then audit quality issues:

**Keyword gaps (ATS killers):**
- JD keywords that appear nowhere in the resume — list each one

**Weak bullets:**
- Bullets that describe duties without impact ("Performed testing of X") — flag each one
- Bullets where the JD language is available but not used — flag each one

**Summary misalignment:**
- Does the summary open with the exact role framing from the JD?
- Does it hit the top 3 must-have themes from the JD?

**Skills section gaps:**
- Required tools/skills from JD that are absent from the skills section
- Skills section categories that don't map to JD priority areas

**Over-emphasis of irrelevant content:**
- Bullets or sections that take up space but don't map to any JD requirement

## Step 4 — Write the full audit report

Output the audit in this exact format:

---
### RESUME AUDIT REPORT

**JD Requirements Coverage:**
| Requirement | Status | Notes |
|---|---|---|
| [requirement] | ✅/⚠️/❌ | [specific note] |

**Critical fixes (will hurt ATS / recruiter):**
- [specific issue + exact fix]

**Improvements (will strengthen matching):**
- [specific issue + exact fix]

**Bullets to rewrite:**
For each weak bullet, show:
> CURRENT: [current text]
> IMPROVED: [rewritten version using JD language]

**Skills section changes:**
- [what to add, remove, or reorder]
---

## Step 5 — Generate the improved resume

**Base:** start from the current tailored resume (read in Step 1) as your working draft. Apply fixes on top of it. Only go back to the source resumes (from Step 1.4) when you need facts that are missing from the tailored version — do not rewrite from scratch.

Apply EVERY fix from the audit:
- Never invent facts — only reframe what's in the source resumes
- Mirror JD language exactly where the skill/experience exists
- Every ❌ missing requirement that CAN be addressed from source resume facts MUST be addressed
- Every ⚠️ partial must be upgraded to ✅ full coverage
- Weak bullets must become impact-driven with JD-aligned language
- Skills section must lead with JD priority areas

Follow the exact format from CLAUDE.md:
- `# TITLE` — all caps, bold, adjusted to match role framing
- Contact line — one line, always: `Serbia · +7 916 090-54-36 · kamnevvasilii@gmail.com · @kamnevvasilii`
- Summary — 3-4 sentences, leading with JD's primary theme
- "Key experience:" — 4-5 bullets, ordered by JD requirement priority
- `---` separator
- `## PROFESSIONAL EXPERIENCE` — all jobs, bullets rewritten to use JD language
- `---` separator between jobs
- `## SKILLS` — categories ordered by JD priority, exact JD keywords present

### Markdown formatting rules

- Use `-` for bullet points (NOT `*`)
- Use only ASCII hyphens `-` in date ranges (NOT en-dash `–`)
- Use `---` on its own line for horizontal rules between sections
- Use `**bold text:**` inline for tech stack labels
- The `·` middle dot in the contact line is fine

## Step 6 — Save as PDF

1. Write the improved resume to `tailored_resumes\temp_resume.md`
2. Run via PowerShell: `.\.venv\Scripts\python.exe .\.claude\skills\tailor-resume\generate_pdf.py`
3. Delete `tailored_resumes\temp_resume.md` after PDF is created

## Step 7 — Report

Output:
1. The full audit report (Step 4)
2. The path to the improved PDF
3. A short summary: how many issues were found and what the most impactful fixes were

**Important:** this is a terminal skill. Do NOT invoke tailor-resume or any other skill after completing. The workflow ends here.
