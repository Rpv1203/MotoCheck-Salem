# MotoCheck Salem

## Project Overview

MotoCheck Salem is a proof-of-concept application designed to support informed purchasing decisions for pre-owned two-wheelers through structured vehicle inspections and rule-based condition assessment.

## Key Features

- Vehicle information collection
- Mechanical inspection checklist
- Manual document verification checklist
- Weighted vehicle condition scoring
- Critical defect warnings
- Incomplete inspection handling
- Estimated repair cost recording
- SQLite database storage
- Downloadable PDF inspection reports

## Technology Stack

- Python
- Streamlit
- SQLite
- ReportLab

## How to Run

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Install the required dependencies:

   `pip install -r requirements.txt`

4. Run the application:

   `streamlit run app.py`

5. Open the local URL displayed in the terminal.

## Project Files

- `app.py` — Main Streamlit application
- `engine.py` — Scoring algorithm and decision rules
- `requirements.txt` — Required dependencies
- `README.txt` — Execution instructions
- `inspection_4.pdf` — Sample inspection report
- PNG files — Application screenshots and testing evidence

## Limitations

This application is a rule-based prototype, not an automated vehicle diagnostic or safety certification system. Inspection findings are manually entered, and scoring weights require professional validation. Official vehicle document verification is not integrated.

## Author

Priyavarshini

Developed as part of the AI Solutions Associate Online Round Assessment.
