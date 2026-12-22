# Verity — Assignment Similarity Checker

**Course:** Artificial Intelligence  
**Student:** Ahsan Raza  
**SAP ID:** 70176254  
**Project type:** Individual

## Overview
Verity is a locally hosted Flask web application for comparing student assignment text. It calculates pairwise cosine similarity over term-frequency vectors and flags pairs at a configurable threshold to support teacher review.

## Architecture
- `app.py`: Flask routes, request validation, tokenization and cosine similarity implementation.
- `templates/index.html`: responsive light-theme interface, upload controls, demo data, results, and CSV export.
- Browser sends assignment text and selected threshold to `POST /api/scan`; Flask returns sorted pairwise scores as JSON.

## Technologies
Python 3, Flask, HTML5, CSS3, JavaScript, JSON, CSV, cosine similarity and Python standard library (`collections`, `math`, `re`).

## Features
- Multiple `.txt` submissions with drag and drop or file picker.
- Pairwise comparison and configurable review threshold.
- Similarity overview, statuses and visual score bars.
- Demo assignments and CSV report download.
- Input checks, upload size limit, and bounded scan count.
- Runs locally; no external plagiarism database is queried.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in the project folder.
3. Create and activate a virtual environment: `python -m venv .venv` then `.\.venv\Scripts\Activate.ps1` (Windows).
4. Install dependencies: `pip install -r requirements.txt`.
5. Start the app: `python app.py`.
6. Visit `http://127.0.0.1:5000`.

## Algorithm and limitations
Each document is tokenized into lowercase words. Term counts form vectors; cosine similarity is calculated for every unique pair and rounded to a percentage. The score finds textual overlap patterns but is not a plagiarism verdict. This version accepts plain `.txt` files only and compares submissions only with each other; it does not search the internet or external academic databases. A teacher should inspect flagged work and consider citations, assignment prompts and context.

## GitHub repository
Add the repository URL here after the project is pushed:(https://github.com/Arsela257/Assignment-Integrity-Studio.....Verity)

## Video demonstration
The student will add the screen recording to the submission ZIP after recording.
