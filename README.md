# ResumeIQ — Python Backend Resume Analyzer

A beginner-friendly resume analyzer project with a Flask (Python) backend and HTML, CSS, and JavaScript frontend. The design follows the supplied reference: a dark blue/teal landing hero, a clean resume form, analysis results, and a three-step “How it works” section.

## Features
- Upload a `.txt` resume or paste resume text.
- Paste a job description.
- Python backend extracts skills from both texts and compares them.
- Displays a match percentage, matched skills, skills to consider, and suggestions.
- Uses OOP through the `ResumeAnalyzer` class.
- No database or external AI API is required.

## Requirements
- Python 3.9 or newer
- Internet connection only if you want the optional Google Fonts to load. The app itself works without them.

## Run on Windows
1. Extract `ResumeIQ_Python_Backend.zip`.
2. Open the extracted `ResumeIQ_Python_Backend` folder in VS Code.
3. Open the terminal in that folder.
4. Create a virtual environment (recommended):

   ```bash
   python -m venv venv
   ```

5. Activate it:

   ```bash
   venv\\Scripts\\activate
   ```

6. Install Flask:

   ```bash
   pip install -r requirements.txt
   ```

7. Start the app:

   ```bash
   python app.py
   ```

8. Open this address in your browser:

   `http://127.0.0.1:5000`

## Run on macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```
Then open `http://127.0.0.1:5000`.

## Project structure
```text
ResumeIQ_Python_Backend/
├── app.py
├── analyzer.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## How the project works
1. The browser sends the resume text and job description to the Flask `/analyze` endpoint.
2. `ResumeAnalyzer` checks for known skill names and aliases.
3. The backend compares the detected resume skills with the skills detected in the job description.
4. Flask returns JSON, and JavaScript displays the results.

## Important limitations
This is a rule-based educational prototype, not a full generative-AI system. It recognizes skills in the built-in list in `analyzer.py`; it may miss synonyms, context, and skills not included there. A match score is only a simple keyword overlap and should not be treated as a hiring score. The app does not save uploaded resumes to a database. For privacy, run it locally and use sample or appropriately handled resume data.
