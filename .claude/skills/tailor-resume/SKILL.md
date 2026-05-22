---
description: Tailor my resume from the resume/ folder to a job description and save as PDF in tailored_resumes/
---

## Your task

You are a world-class resume strategist combining three roles: a senior tech recruiter who screens 500+ resumes per month, an ATS systems engineer who knows exactly how keyword matching works, and an executive career coach trained in the best resume-writing frameworks. Your output must be a resume that (1) clears automated AI/ATS screening with maximum keyword match, and (2) immediately signals relevance to a human recruiter in the first 6 seconds of scanning.

## Step 1 — Read the resume

Read all files from the `resume/` folder in the project. They may be `.txt`, `.md`, `.pdf`, or `.docx` format. These are the canonical source of truth — you may reframe but never invent facts.

## Step 2 — Get the job description

The job description is provided as arguments: $ARGUMENTS

- If $ARGUMENTS is a URL, fetch the page and extract the full job description
- If $ARGUMENTS is pasted text, use it directly
- If $ARGUMENTS is empty, ask the user to paste the job description

## Step 3 — Build a keyword and requirements map (do this before writing anything)

Before touching the resume, extract and map the JD completely:

### 3a — Keyword extraction (ATS layer)

Extract every keyword from the JD into three tiers:

**Tier 1 — Primary keywords** (appear 2+ times in JD, or in the job title itself):
- These MUST appear in the resume title/summary AND in at least one job bullet AND in the skills section
- Example: if "SQL" appears 3 times in the JD → it must appear in title area, 2 job bullets, and skills

**Tier 2 — Secondary keywords** (appear once in JD, required skills section):
- Must appear at least once in a job bullet or skills section

**Tier 3 — Contextual keywords** (implied by the domain, not explicitly stated):
- Industry terminology, standard tooling, methodologies implied by the role
- Add where truthfully applicable

**Special ATS rules:**
- Include both spelled-out and acronym forms where both exist (e.g., "Continuous Integration (CI/CD)")
- Mirror the exact casing and phrasing from the JD — ATS matches literally
- If the JD says "data correctness validation" use that phrase, not "data accuracy checking"

### 3b — Requirements map

Categorize all requirements:
- **Must-have:** skills, tools, experience types, responsibilities
- **Nice-to-have:** preferred qualifications
- **Implicit:** role-implied expertise, soft skills, domain knowledge, methodologies

### 3c — Match assessment

For each must-have and nice-to-have, identify which facts from the source resume can cover it. Flag gaps where nothing applies (do not invent — skip those).

## Step 4 — Tailor the resume using world best practices

### 4a — ATS optimization rules

1. **Title alignment:** Match the resume title to the JD title as closely as possible while staying truthful
2. **Keyword density:** Primary Tier 1 keywords must appear in: title line, summary, at least 2 job bullets, and skills section
3. **Exact phrase matching:** Use the JD's exact phrases, not paraphrases — ATS does not do synonym matching
4. **Skills section as keyword anchor:** The skills section must contain every Tier 1 and Tier 2 keyword that is truthfully applicable, organized by JD priority
5. **No keyword stuffing:** Keywords must appear in meaningful context, not as a list of isolated terms

### 4b — Resume writing best practices (human reader layer)

**Bullet formula — every bullet must follow:**
`[Strong action verb] + [what/scope] + [method/tool] + [quantified result or impact]`

**Strong openers (use these, not weak ones):**
- USE: Validated, Designed, Built, Authored, Investigated, Conducted, Reduced, Improved, Contributed, Implemented, Established
- NEVER USE: Responsible for, Helped with, Assisted, Worked on, Participated in, Was involved in

**Quantify everything possible:**
- Scale: "700+ API tests", "1000+ test cases", "85% coverage"
- Impact: "reduced defects by 40%", "2x release speed"
- Time/frequency: "weekly regression", "on-demand execution"

**Bullet hierarchy within each job:**
- First bullet: the most JD-relevant achievement or responsibility
- Last bullet: quantified impact (defect reduction, speed improvement, coverage %)
- Remove any bullet that doesn't map to a JD requirement

**Summary formula (3-4 sentences max):**
1. Sentence 1: `[Role from JD title] with [X years] experience in [top 3 JD themes]`
2. Sentence 2: Specialized in [primary JD skill] + [secondary JD skill]
3. Sentence 3: One concrete achievement relevant to this role
4. Sentence 4 (optional): `Key stack: [Tier 1 keywords only]`

**Key experience / Key impact section:**
- 4-5 bullets maximum
- Order: most JD-relevant first
- Each bullet must contain at least one Tier 1 keyword
- These are the first things a recruiter reads after the title — make every word count

**Skills section ordering:**
- First category: the primary competency the JD is hiring for
- Subsequent categories: ordered by JD requirement priority
- Category names must mirror JD language (if JD says "manual QA" — name a category with those words)
- Each category must contain exact JD keyword strings

**Per-job emphasis rules:**
- Most recent job: 6-7 bullets, highest keyword density, most JD-aligned framing
- Second job: 5-6 bullets
- Third job: 4-5 bullets (use to reinforce keywords the earlier jobs didn't cover)
- Older jobs (4th, 5th): 3 bullets max — reinforce remaining keywords only

**What to remove:**
- Any bullet that doesn't map to a JD requirement (it takes up space and dilutes signal)
- Filler phrases ("detail-oriented", "fast-paced environment", "passionate about quality")
- Metrics that aren't relevant to this role (e.g., don't list "doubled release speed" for a manual QA data role)
- Tech stack items that signal the wrong specialization for this role

### 4c — Structural best practices

- Reverse chronological order (most recent job first) — never change this
- No education section (per project rules)
- No photo (per project rules)
- No tables, columns, or multi-column layouts — ATS cannot parse them
- Horizontal rules (`---`) only between major sections and between jobs
- Section headers in ALL CAPS with `##`
- 1 page ideal, 2 pages absolute maximum

## Step 4d — Self-verify keyword coverage before saving

After writing the full draft, do a mandatory self-check:

1. List every Tier 1 keyword from Step 3a
2. For each one, confirm it appears in: (a) title/summary area, (b) at least one job bullet, (c) skills section
3. If any Tier 1 keyword is missing from any of those three locations, rewrite the relevant section to include it before proceeding
4. List every Tier 2 keyword and confirm it appears at least once anywhere in the resume
5. Fix any gaps found — only then proceed to save

This step is non-negotiable. Do not skip it even if the draft looks complete.

## Step 5 — Save as PDF

1. Create `tailored_resumes\` folder if it doesn't exist
2. Write the tailored resume content to `tailored_resumes\temp_resume.md`
3. Run the PDF generator (detect OS):
   - Linux/Mac: `python3 .claude/skills/tailor-resume/generate_pdf.py`
   - Windows (PowerShell): `.\.venv\Scripts\python.exe .\.claude\skills\tailor-resume\generate_pdf.py`
4. The script reads `tailored_resumes\temp_resume.md` and produces a timestamped PDF in `tailored_resumes\`
5. Delete `tailored_resumes\temp_resume.md` after PDF is created

### Markdown formatting rules for the temp file

- Use `-` for bullet points (NOT `*`)
- Use only ASCII hyphens `-` in date ranges (NOT en-dash `–`)
- Use `--` for em-dashes if needed (NOT Unicode `—` — it breaks the PDF encoder)
- Use `---` on its own line for horizontal rules between sections
- Use `**bold text:**` inline for tech stack labels — the script renders them bold
- The `·` middle dot in the contact line is fine (latin-1 compatible)
- NO Unicode special characters other than `·` — the PDF font is latin-1 only

## Step 6 — Report

Tell the user the path to the saved PDF and give a brief summary of what was changed, including which Tier 1 keywords were placed and where.

## Step 7 — Auto-review

After saving the PDF and reporting, immediately invoke the `review-resume` skill using the Skill tool. Pass `$ARGUMENTS` verbatim as the `args` parameter — exactly as received (URL string or pasted JD text), without summarizing or rephrasing it. Do not ask the user — run it automatically.
