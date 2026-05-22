---
description: Delete generated resume PDFs from tailored_resumes/ — all, old ones, or by pattern
---

## Your task

Delete generated resume PDFs from the `tailored_resumes/` folder based on what the user specified.

## Step 1 — List current PDFs

List all `.pdf` files in `tailored_resumes/` sorted by modification time (newest first). Show them to the user with index, filename, and modification date.

If the folder is empty or doesn't exist, tell the user and stop.

## Step 2 — Determine what to delete

Parse `$ARGUMENTS` to decide the deletion scope:

| Arguments | Action |
|---|---|
| empty / `all` | Delete ALL PDFs in `tailored_resumes/` |
| `--keep N` (e.g. `--keep 2`) | Delete all except the N most recent files |
| `--last` | Delete only the single most recent PDF |
| A filename or partial name (e.g. `165911`) | Delete files whose name contains that string |

If `$ARGUMENTS` doesn't match any of the above patterns, treat it as a filename/pattern match.

## Step 3 — Delete

Delete the resolved files using PowerShell `Remove-Item`.

Do this without asking for confirmation — just proceed.

## Step 4 — Report

List exactly which files were deleted and how many remain in `tailored_resumes/`.
Format:
```
Deleted (N files):
  - resume_20260521_165911.pdf
  - resume_20260521_170608.pdf

Remaining: 0 files
```
