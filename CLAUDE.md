# Resume Agent — Kamnev Vasilii

A tool for tailoring Vasilii's resume to specific job descriptions and exporting as PDF.

## Project structure

- `resume/` — source resume PDFs (reference examples, see below)
- `tailored_resumes/` — output folder for generated PDFs
- `.claude/skills/tailor-resume/` — tailors the resume to a JD, then auto-chains to review-resume
- `.claude/skills/review-resume/` — audits a tailored resume against a JD and produces an improved version

## How to use

Run `/tailor-resume <job description or URL>` to tailor the resume to a job posting. It automatically runs `/review-resume` afterwards — producing two PDFs: a first-pass tailored version and an audited, improved version.

Run `/review-resume <job description or URL>` standalone to re-audit and improve the most recent PDF in `tailored_resumes/` without re-tailoring from scratch.

## About the candidate

**Vasilii Kamnev** — QA Automation Engineer, 4+ years experience.

Contact (always use exactly): `Serbia · +7 916 090-54-36 · kamnevvasilii@gmail.com · @kamnevvasilii`

**Work history (fixed, never change dates or company names):**
1. QA Automation Engineer | AI LegalTech Startup (NDA) — Mar 2025 – Present
2. Software Test Automation Engineer | TripleTen (USA) — Oct 2023 – Feb 2025
3. QA Engineer | Technoserv — Oct 2022 – Oct 2023
4. QA Automation Engineer | SDAM — Dec 2021 – Oct 2022
5. QA Automation Engineer | SDAM — Feb 2021 – Nov 2021

**Key achievements to use as anchors:**
- 600+ UI automated tests (Playwright/Selenium)
- 700–800+ API automated tests (Python, Requests)
- Reduced production defects by 40%
- Improved release speed by 2x
- CI/CD regression system (GitLab CI, Docker, GitHub Actions)
- LLM evaluation pipeline using DeepEval (200+ test cases)
- AI agent behavior and prompt robustness testing
- 1000+ test cases maintained across backend and integration workflows (Technoserv)
- SQL-based data validation across PostgreSQL, Redis, MongoDB
- ETL-like data pipeline testing (Kafka, multi-service data flows at TripleTen)
- Regression coverage increased from 0 to 85% (NDA startup)

## Resume format (strict — follow exactly)

**Structure:**
1. `# TITLE` — all caps, bold, changes per vacancy focus (e.g. "QA AUTOMATION ENGINEER (AI / LLM SYSTEMS, PYTHON)")
2. Contact line — one line, always the same
3. Summary paragraph — 3–4 sentences, tailored to the role
4. "Key experience:" / "Key impact:" — 4–5 bullet points, the most relevant highlights
5. `---` separator
6. `## PROFESSIONAL EXPERIENCE` — 5 jobs, each with bullet points + bold tech stack lines
7. `---` separator (between jobs)
8. `## SKILLS` — categorized, bold category names, 4–5 categories

**Formatting rules:**
- Section headers: `##` with ALL CAPS
- Job titles: `**Role | Company**` (plain bold, no `#` heading) followed by date on the next line
- Bullets: standard `-` (rendered as ●)
- Tech stack at end of each job: `**Tech stack:** ...` (bold label, inline list)
- Skills section: `**Category:**` on its own line, skills on the next line
- Horizontal rules (`---`) between major sections and between jobs
- NO education section
- NO photo

**PDF encoding constraint (critical):**
- The PDF generator uses latin-1 encoding — only ASCII + basic latin characters are safe
- NEVER use Unicode em-dash `—` (U+2014) — use `--` instead
- NEVER use smart/curly quotes `"` `"` `'` `'` — use straight `"` and `'`
- NEVER use ellipsis `…` — use `...`
- The `·` middle dot in the contact line is the one safe exception (latin-1 compatible)
- Any other non-ASCII character will crash the PDF generator with a UnicodeEncodeError

## Adaptation logic (from example resumes)

The two reference resumes show how to adapt the same background:

**AI/LLM focus** (`...AI.pdf`):
- Title includes "(AI / LLM SYSTEMS, PYTHON)"
- Summary and key bullets lead with DeepEval, LLM evaluation, AI agent testing
- At NDA startup: emphasize LLM pipeline, prompt robustness, DeepEval
- At TripleTen: emphasize RAG bot testing, OpenAI Evals, AI evaluation scenarios
- Skills section includes "AI / LLM Testing" category with DeepEval, OpenAI Evals, LangChain, LangSmith
- Each job lists "AI stack:" separately in addition to "Tech stack:"

**CI/CD / SDET focus** (`...CI.pdf`):
- Title includes "/ SDET (PYTHON, PLAYWRIGHT)"
- Summary emphasizes scalable automation, CI/CD pipelines, regression systems, release quality ownership
- At NDA startup: emphasize CI/CD regression system, release gate, deployment validation, on-demand execution
- At TripleTen: emphasize GitLab CI pipelines, regression execution, stability
- Skills section leads with "Core:" and has prominent "CI/CD & Infrastructure:" category
- Project stack (React, TypeScript, Node.js, ArgoCD, Kubernetes) mentioned where relevant

**General rule:** the title, summary, key bullets, and skills section order/content change per focus. The job descriptions reuse the same facts but emphasize different bullet points. Never invent new facts.

## Python environment

Use `.venv\Scripts\python.exe` for all Python execution.
