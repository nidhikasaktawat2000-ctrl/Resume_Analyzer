# Resume Analyzer (Flask + NLP)

A web app that analyzes a PDF resume against a job description using basic NLP.

## Features

- Upload resume in PDF format
- Extract text from PDF using `PyPDF2`
- Tokenize and match skills/keywords using `NLTK`
- Compare resume with a job description
- Show:
  - Match percentage
  - Missing skills
  - Missing keywords
  - Suggestions to improve resume
- Clean dashboard UI with Bootstrap

## Project Structure

```text
WebsiteProject/
|-- app.py
|-- nlp_utils.py
|-- requirements.txt
|-- .gitignore
|-- README.md
|-- templates/
|   |-- base.html
|   |-- index.html
|   `-- result.html
|-- static/
|   `-- css/
|       `-- styles.css
|-- data/
|   `-- job_description.txt
|-- sample_data/
|   `-- sample_resume.pdf
`-- uploads/
    `-- .gitkeep
```

## Setup

1. Create virtual environment:
   - Windows PowerShell:
     - `python -m venv .venv`
     - `.venv\Scripts\Activate.ps1`

2. Install dependencies:
   - `pip install -r requirements.txt`

3. Run app:
   - `python app.py`

4. Open in browser:
   - `http://127.0.0.1:5000/`

## Example Files Included

- Example resume PDF: `sample_data/sample_resume.pdf`
- Example job description: `data/job_description.txt`

You can edit `data/job_description.txt` to test with different roles.
